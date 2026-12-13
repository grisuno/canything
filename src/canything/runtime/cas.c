/*
 * cas.c - the C runtime of canything. See cas.h for the contract.
 */
#include "cas.h"

#include <math.h>
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ------------------------------------------------------------------ */
/* a growable byte buffer                                             */
/* ------------------------------------------------------------------ */

typedef struct {
    char *data;
    size_t len;
    size_t cap;
} Buf;

static void buf_init(Buf *b) {
    b->data = NULL;
    b->len = 0;
    b->cap = 0;
}

static void buf_free(Buf *b) {
    free(b->data);
    buf_init(b);
}

static int buf_grow(Buf *b, size_t extra) {
    size_t need = b->len + extra + 1;
    if (need <= b->cap) return 1;
    size_t cap = b->cap ? b->cap : 256;
    while (cap < need) cap *= 2;
    char *data = realloc(b->data, cap);
    if (!data) return 0;
    b->data = data;
    b->cap = cap;
    return 1;
}

static int buf_putn(Buf *b, const char *s, size_t n) {
    if (!buf_grow(b, n)) return 0;
    memcpy(b->data + b->len, s, n);
    b->len += n;
    b->data[b->len] = '\0';
    return 1;
}

static int buf_puts(Buf *b, const char *s) { return buf_putn(b, s, strlen(s)); }

static int buf_putc(Buf *b, char c) { return buf_putn(b, &c, 1); }

static int buf_printf(Buf *b, const char *fmt, ...) {
    va_list ap;
    va_start(ap, fmt);
    char tmp[128];
    int n = vsnprintf(tmp, sizeof tmp, fmt, ap);
    va_end(ap);
    if (n < 0) return 0;
    if ((size_t)n < sizeof tmp) return buf_putn(b, tmp, (size_t)n);
    char *big = malloc((size_t)n + 1);
    if (!big) return 0;
    va_start(ap, fmt);
    vsnprintf(big, (size_t)n + 1, fmt, ap);
    va_end(ap);
    int ok = buf_putn(b, big, (size_t)n);
    free(big);
    return ok;
}

/* ------------------------------------------------------------------ */
/* the arena of one call                                              */
/* ------------------------------------------------------------------ */

/* Each allocation ends with a guard of CAS_GUARD bytes. A port that writes
 * past the end of an allocation corrupts it, and the call answers with a
 * harness error instead of passing on luck. */
#define CAS_GUARD 16
#define CAS_GUARD_BYTE 0xA5

typedef struct ArenaEntry {
    void *ptr;
    size_t len;
    struct ArenaEntry *next;
} ArenaEntry;

struct CasCtx {
    void *user;
    CasValue *args;
    size_t argc;
    const char *fn;
    Buf answer; /* the JSON after "ok": or the error message */
    int has_answer;
    int failed;
    char error_type[64];
    ArenaEntry *arena;
    Buf line; /* the input line */
};

static void arena_free(CasCtx *ctx) {
    ArenaEntry *e = ctx->arena;
    while (e) {
        ArenaEntry *next = e->next;
        free(e->ptr);
        free(e);
        e = next;
    }
    ctx->arena = NULL;
}

/* Names the first allocation whose guard was overwritten, or NULL. */
static const char *arena_check(CasCtx *ctx) {
    for (ArenaEntry *e = ctx->arena; e; e = e->next) {
        const unsigned char *guard = (const unsigned char *)e->ptr + e->len;
        for (size_t i = 0; i < CAS_GUARD; i++)
            if (guard[i] != CAS_GUARD_BYTE)
                return "the port wrote past the end of an allocation "
                       "(heap-buffer-overflow)";
    }
    return NULL;
}

CasCtx *cas_ctx_new(void *user) {
    CasCtx *ctx = calloc(1, sizeof *ctx);
    if (!ctx) return NULL;
    ctx->user = user;
    buf_init(&ctx->answer);
    buf_init(&ctx->line);
    return ctx;
}

void *cas_ctx_user(CasCtx *ctx) { return ctx ? ctx->user : NULL; }

void *cas_alloc(CasCtx *ctx, size_t n) {
    unsigned char *p = calloc(1, n + CAS_GUARD + 1);
    if (!p) return NULL;
    memset(p + n, CAS_GUARD_BYTE, CAS_GUARD);
    ArenaEntry *e = malloc(sizeof *e);
    if (!e) {
        free(p);
        return NULL;
    }
    e->ptr = p;
    e->len = n;
    e->next = ctx->arena;
    ctx->arena = e;
    return p;
}

char *cas_dupn(CasCtx *ctx, const char *text, size_t len) {
    char *p = cas_alloc(ctx, len + 1);
    if (!p) return NULL;
    if (len) memcpy(p, text, len);
    p[len] = '\0';
    return p;
}

char *cas_dup(CasCtx *ctx, const char *text) {
    if (!text) return NULL;
    return cas_dupn(ctx, text, strlen(text));
}

const char *cas_take(CasCtx *ctx, const void *text, size_t len) {
    if (!text) return NULL;
    if (len == (size_t)-1) len = strlen((const char *)text);
    return cas_dupn(ctx, (const char *)text, len);
}

/* ------------------------------------------------------------------ */
/* JSON parsing                                                      */
/* ------------------------------------------------------------------ */

#define CAS_MAX_DEPTH 512

typedef struct {
    const char *p;
    const char *end;
    const char *err;
} Parser;

static void skip_ws(Parser *ps) {
    while (ps->p < ps->end &&
           (*ps->p == ' ' || *ps->p == '\t' || *ps->p == '\n' || *ps->p == '\r'))
        ps->p++;
}

static int hex4(Parser *ps, unsigned *out) {
    if (ps->end - ps->p < 4) return 0;
    unsigned v = 0;
    for (int i = 0; i < 4; i++) {
        char c = *ps->p++;
        v <<= 4;
        if (c >= '0' && c <= '9') v |= (unsigned)(c - '0');
        else if (c >= 'a' && c <= 'f') v |= (unsigned)(c - 'a' + 10);
        else if (c >= 'A' && c <= 'F') v |= (unsigned)(c - 'A' + 10);
        else return 0;
    }
    *out = v;
    return 1;
}

static size_t put_utf8(char *dst, unsigned cp) {
    if (cp < 0x80) {
        dst[0] = (char)cp;
        return 1;
    }
    if (cp < 0x800) {
        dst[0] = (char)(0xC0 | (cp >> 6));
        dst[1] = (char)(0x80 | (cp & 0x3F));
        return 2;
    }
    if (cp < 0x10000) {
        dst[0] = (char)(0xE0 | (cp >> 12));
        dst[1] = (char)(0x80 | ((cp >> 6) & 0x3F));
        dst[2] = (char)(0x80 | (cp & 0x3F));
        return 3;
    }
    dst[0] = (char)(0xF0 | (cp >> 18));
    dst[1] = (char)(0x80 | ((cp >> 12) & 0x3F));
    dst[2] = (char)(0x80 | ((cp >> 6) & 0x3F));
    dst[3] = (char)(0x80 | (cp & 0x3F));
    return 4;
}

static char *dup_n(const char *s, size_t n) {
    char *p = malloc(n + 1);
    if (!p) return NULL;
    memcpy(p, s, n);
    p[n] = '\0';
    return p;
}

static char *parse_string_raw(Parser *ps, size_t *len_out) {
    if (ps->p >= ps->end || *ps->p != '"') {
        ps->err = "expected a string";
        return NULL;
    }
    ps->p++;
    Buf b;
    buf_init(&b);
    while (ps->p < ps->end) {
        unsigned char c = (unsigned char)*ps->p++;
        if (c == '"') {
            if (!b.data && !buf_putn(&b, "", 0)) {
                ps->err = "out of memory";
                return NULL;
            }
            *len_out = b.len;
            return b.data;
        }
        if (c == '\\') {
            if (ps->p >= ps->end) break;
            char e = *ps->p++;
            char out[4];
            size_t n = 1;
            switch (e) {
            case '"': out[0] = '"'; break;
            case '\\': out[0] = '\\'; break;
            case '/': out[0] = '/'; break;
            case 'b': out[0] = '\b'; break;
            case 'f': out[0] = '\f'; break;
            case 'n': out[0] = '\n'; break;
            case 'r': out[0] = '\r'; break;
            case 't': out[0] = '\t'; break;
            case 'u': {
                unsigned cp;
                if (!hex4(ps, &cp)) {
                    ps->err = "bad \\u escape";
                    buf_free(&b);
                    return NULL;
                }
                if (cp >= 0xD800 && cp <= 0xDBFF && ps->end - ps->p >= 6 && ps->p[0] == '\\' &&
                    ps->p[1] == 'u') {
                    const char *save = ps->p;
                    ps->p += 2;
                    unsigned lo;
                    if (hex4(ps, &lo) && lo >= 0xDC00 && lo <= 0xDFFF) {
                        cp = 0x10000 + ((cp - 0xD800) << 10) + (lo - 0xDC00);
                    } else {
                        ps->p = save;
                    }
                }
                n = put_utf8(out, cp);
                break;
            }
            default:
                ps->err = "bad escape";
                buf_free(&b);
                return NULL;
            }
            if (!buf_putn(&b, out, n)) {
                ps->err = "out of memory";
                buf_free(&b);
                return NULL;
            }
            continue;
        }
        if (!buf_putc(&b, (char)c)) {
            ps->err = "out of memory";
            buf_free(&b);
            return NULL;
        }
    }
    ps->err = "unterminated string";
    buf_free(&b);
    return NULL;
}

static CasValue *parse_value(Parser *ps, int depth);

static CasValue *value_new(CasKind kind) {
    CasValue *v = calloc(1, sizeof *v);
    if (v) v->kind = kind;
    return v;
}

static int push_item(CasValue *v, size_t *cap, CasValue item, char *key) {
    if (v->count == *cap) {
        size_t next = *cap ? *cap * 2 : 4;
        CasValue *items = realloc(v->items, next * sizeof *items);
        if (!items) return 0;
        v->items = items;
        if (v->kind == CAS_OBJ) {
            char **keys = realloc(v->keys, next * sizeof *keys);
            if (!keys) return 0;
            v->keys = keys;
        }
        *cap = next;
    }
    v->items[v->count] = item;
    if (v->kind == CAS_OBJ) v->keys[v->count] = key;
    v->count++;
    return 1;
}

static CasValue *parse_value(Parser *ps, int depth) {
    if (depth > CAS_MAX_DEPTH) {
        ps->err = "nesting too deep";
        return NULL;
    }
    skip_ws(ps);
    if (ps->p >= ps->end) {
        ps->err = "unexpected end of input";
        return NULL;
    }
    char c = *ps->p;
    if (c == '{') {
        ps->p++;
        CasValue *v = value_new(CAS_OBJ);
        if (!v) {
            ps->err = "out of memory";
            return NULL;
        }
        size_t cap = 0;
        skip_ws(ps);
        if (ps->p < ps->end && *ps->p == '}') {
            ps->p++;
            return v;
        }
        for (;;) {
            skip_ws(ps);
            size_t klen;
            char *key = parse_string_raw(ps, &klen);
            if (!key) {
                cas_json_free(v);
                return NULL;
            }
            skip_ws(ps);
            if (ps->p >= ps->end || *ps->p != ':') {
                ps->err = "expected ':'";
                free(key);
                cas_json_free(v);
                return NULL;
            }
            ps->p++;
            CasValue *item = parse_value(ps, depth + 1);
            if (!item) {
                free(key);
                cas_json_free(v);
                return NULL;
            }
            if (!push_item(v, &cap, *item, key)) {
                free(item);
                free(key);
                cas_json_free(v);
                ps->err = "out of memory";
                return NULL;
            }
            free(item);
            skip_ws(ps);
            if (ps->p < ps->end && *ps->p == ',') {
                ps->p++;
                continue;
            }
            if (ps->p < ps->end && *ps->p == '}') {
                ps->p++;
                return v;
            }
            ps->err = "expected ',' or '}'";
            cas_json_free(v);
            return NULL;
        }
    }
    if (c == '[') {
        ps->p++;
        CasValue *v = value_new(CAS_ARR);
        if (!v) {
            ps->err = "out of memory";
            return NULL;
        }
        size_t cap = 0;
        skip_ws(ps);
        if (ps->p < ps->end && *ps->p == ']') {
            ps->p++;
            return v;
        }
        for (;;) {
            CasValue *item = parse_value(ps, depth + 1);
            if (!item) {
                cas_json_free(v);
                return NULL;
            }
            if (!push_item(v, &cap, *item, NULL)) {
                free(item);
                cas_json_free(v);
                ps->err = "out of memory";
                return NULL;
            }
            free(item);
            skip_ws(ps);
            if (ps->p < ps->end && *ps->p == ',') {
                ps->p++;
                continue;
            }
            if (ps->p < ps->end && *ps->p == ']') {
                ps->p++;
                return v;
            }
            ps->err = "expected ',' or ']'";
            cas_json_free(v);
            return NULL;
        }
    }
    if (c == '"') {
        size_t len;
        char *text = parse_string_raw(ps, &len);
        if (!text) return NULL;
        CasValue *v = value_new(CAS_STR);
        if (!v) {
            free(text);
            ps->err = "out of memory";
            return NULL;
        }
        v->text = text;
        v->text_len = len;
        return v;
    }
    if (ps->end - ps->p >= 4 && !strncmp(ps->p, "true", 4)) {
        ps->p += 4;
        CasValue *v = value_new(CAS_BOOL);
        if (v) v->boolean = 1;
        return v;
    }
    if (ps->end - ps->p >= 5 && !strncmp(ps->p, "false", 5)) {
        ps->p += 5;
        return value_new(CAS_BOOL);
    }
    if (ps->end - ps->p >= 4 && !strncmp(ps->p, "null", 4)) {
        ps->p += 4;
        return value_new(CAS_NULL);
    }
    if (c == '-' || (c >= '0' && c <= '9')) {
        const char *start = ps->p;
        while (ps->p < ps->end) {
            char d = *ps->p;
            if ((d >= '0' && d <= '9') || d == '-' || d == '+' || d == '.' || d == 'e' ||
                d == 'E')
                ps->p++;
            else
                break;
        }
        CasValue *v = value_new(CAS_NUM);
        if (!v) {
            ps->err = "out of memory";
            return NULL;
        }
        v->raw = dup_n(start, (size_t)(ps->p - start));
        if (!v->raw) {
            free(v);
            ps->err = "out of memory";
            return NULL;
        }
        v->number = strtod(v->raw, NULL);
        return v;
    }
    ps->err = "unexpected character";
    return NULL;
}

CasValue *cas_json_parse(const char *text, size_t len, const char **err) {
    Parser ps = { text, text + len, NULL };
    CasValue *v = parse_value(&ps, 0);
    if (!v && err) *err = ps.err ? ps.err : "invalid JSON";
    return v;
}

static void value_clear(CasValue *value) {
    for (size_t i = 0; i < value->count; i++) {
        value_clear(&value->items[i]);
        if (value->keys) free(value->keys[i]);
    }
    free(value->items);
    free(value->keys);
    free(value->raw);
    free(value->text);
    value->items = NULL;
    value->keys = NULL;
    value->raw = NULL;
    value->text = NULL;
    value->count = 0;
}

void cas_json_free(CasValue *value) {
    if (!value) return;
    value_clear(value);
    free(value);
}

const CasValue *cas_json_get(const CasValue *object, const char *key) {
    if (!object || object->kind != CAS_OBJ) return NULL;
    for (size_t i = 0; i < object->count; i++)
        if (!strcmp(object->keys[i], key)) return &object->items[i];
    return NULL;
}

/* ------------------------------------------------------------------ */
/* JSON writing                                                      */
/* ------------------------------------------------------------------ */

static int valid_utf8(const unsigned char *s, size_t len, size_t *step) {
    unsigned char c = s[0];
    if (c < 0x80) {
        *step = 1;
        return 1;
    }
    size_t n;
    unsigned cp;
    if ((c & 0xE0) == 0xC0) {
        n = 2;
        cp = c & 0x1F;
    } else if ((c & 0xF0) == 0xE0) {
        n = 3;
        cp = c & 0x0F;
    } else if ((c & 0xF8) == 0xF0) {
        n = 4;
        cp = c & 0x07;
    } else {
        *step = 1;
        return 0;
    }
    if (len < n) {
        *step = 1;
        return 0;
    }
    for (size_t i = 1; i < n; i++) {
        if ((s[i] & 0xC0) != 0x80) {
            *step = 1;
            return 0;
        }
        cp = (cp << 6) | (s[i] & 0x3F);
    }
    if ((n == 2 && cp < 0x80) || (n == 3 && cp < 0x800) || (n == 4 && cp < 0x10000) ||
        cp > 0x10FFFF || (cp >= 0xD800 && cp <= 0xDFFF)) {
        *step = 1;
        return 0;
    }
    *step = n;
    return 1;
}

void cas_json_write_string(const char *text, size_t len,
                           void (*sink)(void *, const char *, size_t), void *user) {
    static const char hex[] = "0123456789abcdef";
    sink(user, "\"", 1);
    const unsigned char *s = (const unsigned char *)text;
    size_t i = 0;
    while (i < len) {
        unsigned char c = s[i];
        if (c == '"' || c == '\\') {
            char esc[2] = { '\\', (char)c };
            sink(user, esc, 2);
            i++;
        } else if (c == '\n') {
            sink(user, "\\n", 2);
            i++;
        } else if (c == '\r') {
            sink(user, "\\r", 2);
            i++;
        } else if (c == '\t') {
            sink(user, "\\t", 2);
            i++;
        } else if (c < 0x20) {
            char esc[6] = { '\\', 'u', '0', '0', hex[c >> 4], hex[c & 0xF] };
            sink(user, esc, 6);
            i++;
        } else if (c < 0x80) {
            sink(user, (const char *)&s[i], 1);
            i++;
        } else {
            size_t step;
            if (valid_utf8(s + i, len - i, &step)) {
                sink(user, (const char *)&s[i], step);
                i += step;
            } else {
                sink(user, "\\ufffd", 6);
                i++;
            }
        }
    }
    sink(user, "\"", 1);
}

static void buf_sink(void *user, const char *data, size_t len) {
    buf_putn((Buf *)user, data, len);
}

static void write_number(Buf *b, double d, const char *raw) {
    if (raw) {
        buf_puts(b, raw);
        return;
    }
    if (isnan(d)) {
        buf_puts(b, "{\"$num\":\"NaN\"}");
        return;
    }
    if (isinf(d)) {
        buf_puts(b, d > 0 ? "{\"$num\":\"Infinity\"}" : "{\"$num\":\"-Infinity\"}");
        return;
    }
    if (d == 0 && signbit(d)) {
        buf_puts(b, "{\"$num\":\"-0\"}");
        return;
    }
    char tmp[64];
    if (d == (double)(long long)d && fabs(d) < 1e15)
        snprintf(tmp, sizeof tmp, "%lld", (long long)d);
    else
        snprintf(tmp, sizeof tmp, "%.17g", d);
    buf_puts(b, tmp);
}

static void write_value(Buf *b, const CasValue *v) {
    switch (v->kind) {
    case CAS_NULL: buf_puts(b, "null"); break;
    case CAS_BOOL: buf_puts(b, v->boolean ? "true" : "false"); break;
    case CAS_NUM: write_number(b, v->number, v->raw); break;
    case CAS_STR: cas_json_write_string(v->text, v->text_len, buf_sink, b); break;
    case CAS_ARR:
        buf_putc(b, '[');
        for (size_t i = 0; i < v->count; i++) {
            if (i) buf_putc(b, ',');
            write_value(b, &v->items[i]);
        }
        buf_putc(b, ']');
        break;
    case CAS_OBJ:
        buf_putc(b, '{');
        for (size_t i = 0; i < v->count; i++) {
            if (i) buf_putc(b, ',');
            cas_json_write_string(v->keys[i], strlen(v->keys[i]), buf_sink, b);
            buf_putc(b, ':');
            write_value(b, &v->items[i]);
        }
        buf_putc(b, '}');
        break;
    }
}

void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),
                       void *user) {
    Buf b;
    buf_init(&b);
    write_value(&b, value);
    sink(user, b.data ? b.data : "", b.len);
    buf_free(&b);
}

char *cas_json_write(const CasValue *value, size_t *len) {
    Buf b;
    buf_init(&b);
    write_value(&b, value);
    if (!b.data) buf_puts(&b, "null");
    if (len) *len = b.len;
    return b.data;
}

/* ------------------------------------------------------------------ */
/* the call loop                                                     */
/* ------------------------------------------------------------------ */

static int read_line(FILE *in, Buf *line) {
    line->len = 0;
    if (line->data) line->data[0] = '\0';
    int c;
    int any = 0;
    while ((c = fgetc(in)) != EOF) {
        any = 1;
        if (c == '\n') return 1;
        if (!buf_putc(line, (char)c)) return -1;
    }
    return any && line->len ? 1 : 0;
}

static const char *arg_text(const CasValue *v) {
    return v && v->kind == CAS_STR ? v->text : NULL;
}

size_t cas_argc(CasCtx *ctx) { return ctx->argc; }

const char *cas_fn(CasCtx *ctx) { return ctx->fn; }

const char *cas_arg(CasCtx *ctx, size_t i) {
    if (i >= ctx->argc) return NULL;
    return arg_text(&ctx->args[i]);
}

int cas_arg_is_undefined(CasCtx *ctx, size_t i) {
    if (i >= ctx->argc) return 1;
    const CasValue *v = &ctx->args[i];
    if (v->kind == CAS_NULL) return 1;
    const CasValue *marker = cas_json_get(v, "$undefined");
    return marker != NULL;
}

const char *cas_str(CasCtx *ctx, size_t i) {
    if (i >= ctx->argc) return NULL;
    const CasValue *v = &ctx->args[i];
    if (v->kind == CAS_STR) return v->text;
    if (v->kind == CAS_NULL) return NULL;
    if (cas_json_get(v, "$undefined")) return NULL;
    Buf b;
    buf_init(&b);
    write_value(&b, v);
    const char *stable = cas_take(ctx, b.data ? b.data : "null", b.len);
    buf_free(&b);
    return stable;
}

int cas_int(CasCtx *ctx, size_t i, long long *out) {
    if (i >= ctx->argc) return 0;
    const CasValue *v = &ctx->args[i];
    if (v->kind == CAS_NUM || v->kind == CAS_BOOL) {
        if (v->kind == CAS_BOOL) {
            *out = v->boolean;
            return 1;
        }
        /* the number as written, so integers beyond a double survive */
        if (v->raw) {
            char *end;
            long long n = strtoll(v->raw, &end, 10);
            if (end != v->raw && *end == '\0') {
                *out = n;
                return 1;
            }
        }
        *out = (long long)v->number;
        return 1;
    }
    if (v->kind == CAS_STR) {
        char *end;
        long long n = strtoll(v->text, &end, 10);
        if (end != v->text) {
            *out = n;
            return 1;
        }
    }
    return 0;
}

int cas_double(CasCtx *ctx, size_t i, double *out) {
    if (i >= ctx->argc) return 0;
    const CasValue *v = &ctx->args[i];
    if (v->kind == CAS_NUM || v->kind == CAS_BOOL) {
        *out = v->kind == CAS_BOOL ? (double)v->boolean : v->number;
        return 1;
    }
    if (v->kind == CAS_STR) {
        char *end;
        double d = strtod(v->text, &end);
        if (end != v->text) {
            *out = d;
            return 1;
        }
    }
    return 0;
}

int cas_bool(CasCtx *ctx, size_t i, int *out) {
    if (i >= ctx->argc) return 0;
    const CasValue *v = &ctx->args[i];
    if (v->kind == CAS_BOOL) {
        *out = v->boolean;
        return 1;
    }
    if (v->kind == CAS_NUM) {
        *out = v->number != 0;
        return 1;
    }
    if (v->kind == CAS_STR) {
        if (!strcmp(v->text, "true")) {
            *out = 1;
            return 1;
        }
        if (!strcmp(v->text, "false")) {
            *out = 0;
            return 1;
        }
    }
    return 0;
}

/* The items of argument i: the array itself, or the array inside a
 * {"$set": [...]} marker. */
static const CasValue *array_items(CasCtx *ctx, size_t i, size_t *len) {
    *len = 0;
    if (i >= ctx->argc) return NULL;
    const CasValue *v = &ctx->args[i];
    if (v->kind != CAS_ARR) {
        const CasValue *inner = cas_json_get(v, "$set");
        if (!inner || inner->kind != CAS_ARR) return NULL;
        v = inner;
    }
    *len = v->count;
    return v->items;
}

size_t cas_array_len(CasCtx *ctx, size_t i) {
    size_t len;
    array_items(ctx, i, &len);
    return len;
}

const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len) {
    const CasValue *items = array_items(ctx, i, len);
    if (!items) return NULL;
    const char **out = cas_alloc(ctx, (*len + 1) * sizeof *out);
    if (!out) return NULL;
    for (size_t k = 0; k < *len; k++) {
        if (items[k].kind == CAS_STR)
            out[k] = items[k].text;
        else if (items[k].kind == CAS_NULL)
            out[k] = NULL;
        else
            out[k] = cas_take(ctx, items[k].raw ? items[k].raw : "", (size_t)-1);
    }
    out[*len] = NULL;
    return out;
}

long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len) {
    const CasValue *items = array_items(ctx, i, len);
    if (!items) return NULL;
    long long *out = cas_alloc(ctx, (*len + 1) * sizeof *out);
    if (!out) return NULL;
    for (size_t k = 0; k < *len; k++) {
        const CasValue *v = &items[k];
        if (v->kind == CAS_NUM && v->raw) out[k] = strtoll(v->raw, NULL, 10);
        else if (v->kind == CAS_NUM) out[k] = (long long)v->number;
        else if (v->kind == CAS_BOOL) out[k] = v->boolean;
        else if (v->kind == CAS_STR) out[k] = strtoll(v->text, NULL, 10);
        else out[k] = 0;
    }
    return out;
}

double *cas_double_array(CasCtx *ctx, size_t i, size_t *len) {
    const CasValue *items = array_items(ctx, i, len);
    if (!items) return NULL;
    double *out = cas_alloc(ctx, (*len + 1) * sizeof *out);
    if (!out) return NULL;
    for (size_t k = 0; k < *len; k++) {
        const CasValue *v = &items[k];
        if (v->kind == CAS_NUM) out[k] = v->number;
        else if (v->kind == CAS_BOOL) out[k] = (double)v->boolean;
        else if (v->kind == CAS_STR) out[k] = strtod(v->text, NULL);
        else out[k] = 0.0;
    }
    return out;
}

double cas_nan(void) { return NAN; }
double cas_infinity(void) { return INFINITY; }

static void answer_raw(CasCtx *ctx, const char *json) {
    ctx->answer.len = 0;
    if (ctx->answer.data) ctx->answer.data[0] = '\0';
    buf_puts(&ctx->answer, json ? json : "null");
    ctx->has_answer = 1;
}

void cas_return(CasCtx *ctx, const char *json) { answer_raw(ctx, json); }

void cas_return_str(CasCtx *ctx, const char *text) {
    ctx->answer.len = 0;
    if (ctx->answer.data) ctx->answer.data[0] = '\0';
    if (!text) {
        buf_puts(&ctx->answer, "null");
    } else {
        cas_json_write_string(text, strlen(text), buf_sink, &ctx->answer);
    }
    ctx->has_answer = 1;
}

void cas_return_int(CasCtx *ctx, long long value) {
    ctx->answer.len = 0;
    if (ctx->answer.data) ctx->answer.data[0] = '\0';
    buf_printf(&ctx->answer, "%lld", value);
    ctx->has_answer = 1;
}

void cas_return_double(CasCtx *ctx, double value) {
    ctx->answer.len = 0;
    if (ctx->answer.data) ctx->answer.data[0] = '\0';
    write_number(&ctx->answer, value, NULL);
    ctx->has_answer = 1;
}

void cas_return_bool(CasCtx *ctx, int value) {
    answer_raw(ctx, value ? "true" : "false");
}

void cas_return_null(CasCtx *ctx) { answer_raw(ctx, "null"); }

void cas_throw(CasCtx *ctx, const char *type, const char *message) {
    ctx->failed = 1;
    snprintf(ctx->error_type, sizeof ctx->error_type, "%s", type ? type : "Error");
    ctx->answer.len = 0;
    if (ctx->answer.data) ctx->answer.data[0] = '\0';
    buf_puts(&ctx->answer, message ? message : "");
    ctx->has_answer = 1;
}

void cas_panic(CasCtx *ctx, const char *message) {
    cas_throw(ctx, "panic", message);
}

int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx)) {
    FILE *fin = (FILE *)in;
    FILE *fout = (FILE *)out;
    if (read_line(fin, &ctx->line) != 1) return 1;
    const char *err = NULL;
    CasValue *call = cas_json_parse(ctx->line.data, ctx->line.len, &err);
    if (!call) {
        fprintf(fout, "{\"ok\":{\"$harness_error\":\"%s\"}}\n", err ? err : "bad input");
        fflush(fout);
        return -1;
    }
    ctx->args = NULL;
    ctx->argc = 0;
    ctx->fn = NULL;
    ctx->failed = 0;
    ctx->has_answer = 0;
    ctx->answer.len = 0;
    if (ctx->answer.data) ctx->answer.data[0] = '\0';
    const CasValue *fn = cas_json_get(call, "fn");
    const CasValue *args = cas_json_get(call, "args");
    if (fn && fn->kind == CAS_STR) ctx->fn = fn->text;
    if (args && args->kind == CAS_ARR) {
        ctx->args = args->items;
        ctx->argc = args->count;
    }
    if (!ctx->fn) {
        cas_panic(ctx, "the call names no function");
    } else {
        dispatch(ctx);
    }
    if (!ctx->has_answer) cas_panic(ctx, "the port answered nothing");
    const char *overrun = arena_check(ctx);
    if (overrun) {
        ctx->failed = 1;
        snprintf(ctx->error_type, sizeof ctx->error_type, "HarnessError");
        ctx->answer.len = 0;
        if (ctx->answer.data) ctx->answer.data[0] = '\0';
        buf_puts(&ctx->answer, overrun);
    }

    if (ctx->failed) {
        Buf line;
        buf_init(&line);
        buf_puts(&line, "{\"error\":");
        cas_json_write_string(ctx->answer.data ? ctx->answer.data : "", ctx->answer.len,
                              buf_sink, &line);
        buf_puts(&line, ",\"error_type\":");
        cas_json_write_string(ctx->error_type, strlen(ctx->error_type), buf_sink, &line);
        buf_puts(&line, "}\n");
        fwrite(line.data, 1, line.len, fout);
        buf_free(&line);
    } else {
        Buf line;
        buf_init(&line);
        buf_puts(&line, "{\"ok\":");
        buf_putn(&line, ctx->answer.data ? ctx->answer.data : "null", ctx->answer.len);
        buf_puts(&line, "}\n");
        fwrite(line.data, 1, line.len, fout);
        buf_free(&line);
    }
    fflush(fout);

    cas_json_free(call);
    ctx->args = NULL;
    ctx->argc = 0;
    arena_free(ctx);
    return 0;
}
