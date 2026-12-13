/* port.c - a reference port of example/textutil.py. */
#include <string.h>

#include "port.h"

int has_at(CasCtx *ctx, const char *text) {
    (void)ctx;
    return text && strchr(text, '@') != NULL;
}

long long clamp(CasCtx *ctx, long long value, long long low, long long high) {
    (void)ctx;
    if (value < low) return low;
    if (value > high) return high;
    return value;
}

/* One UTF-8 code point at p, its bytes in *len. */
static unsigned decode(const unsigned char *p, size_t *len) {
    unsigned cp;
    if (p[0] < 0x80) { *len = 1; return p[0]; }
    if ((p[0] & 0xE0) == 0xC0) { *len = 2; cp = p[0] & 0x1F; }
    else if ((p[0] & 0xF0) == 0xE0) { *len = 3; cp = p[0] & 0x0F; }
    else { *len = 4; cp = p[0] & 0x07; }
    for (size_t i = 1; i < *len; i++) cp = (cp << 6) | (p[i] & 0x3F);
    return cp;
}

/* Python's str.split() splits on Unicode whitespace */
static int is_space(unsigned cp) {
    switch (cp) {
    case ' ': case '\t': case '\n': case '\r': case '\v': case '\f':
    case 0x1c: case 0x1d: case 0x1e: case 0x1f: case 0x85:
    case 0xa0: case 0x1680: case 0x2028: case 0x2029: case 0x202f:
    case 0x205f: case 0x3000:
        return 1;
    default:
        return cp >= 0x2000 && cp <= 0x200a;
    }
}

const char *initials(CasCtx *ctx, const char *name) {
    if (!name) name = "";
    char *out = cas_alloc(ctx, strlen(name) + 1);
    size_t n = 0;
    int at_word = 0;
    for (const unsigned char *p = (const unsigned char *)name; *p;) {
        size_t start = (size_t)(p - (const unsigned char *)name);
        size_t size;
        unsigned cp = decode(p, &size);
        p += size;
        if (is_space(cp)) {
            at_word = 0;
        } else if (!at_word) {
            /* the first character of the word, however many bytes it is */
            memcpy(out + n, name + start, size);
            n += size;
            at_word = 1;
        }
    }
    out[n] = '\0';
    return out;
}
