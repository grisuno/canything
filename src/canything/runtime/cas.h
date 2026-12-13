/*
 * cas.h - the C runtime of canything.
 *
 * A recorded call is replayed through the harness: cas_argv reads the call from
 * stdin (one JSON object per line), the port converts it with cas_str, cas_int,
 * ... and answers with cas_return or cas_throw. Values that JSON cannot hold
 * (undefined, NaN, -0, big integers) travel as one-key marker objects:
 *
 *   {"$undefined": true}  {"$num": "NaN"}  {"$num": "-0"}  {"$num": "Infinity"}
 *   {"$bigint": "123"}    {"$int": "123"}  {"$bytes": [..]}  {"$object": {..}}
 *   {"$utf16": [..]}      {"$date": "..."} {"$map": [..]}    {"$set": [..]}
 *
 * Every string the port hands back goes through cas_take, which copies it into
 * a scratch arena that cas_ctx_finish frees after the answer is printed, so a
 * port may return pointers into static buffers, into the arena of another
 * function or into freshly allocated memory.
 */
#ifndef CAS_H
#define CAS_H

#include <stddef.h>
#include <stdlib.h>

#ifdef __cplusplus
extern "C" {
#endif

/* ---- the context of one harness process ---- */

typedef struct CasCtx CasCtx;

CasCtx *cas_ctx_new(void *user);
void *cas_ctx_user(CasCtx *ctx);
/* Runs one call: reads it from `in`, answers on `out`. Returns 0 when done,
 * 1 when the input ended, -1 on a malformed input line. */
int cas_call(CasCtx *ctx, void *in, void *out, int (*dispatch)(CasCtx *ctx));

/* ---- reading the arguments ---- */

size_t cas_argc(CasCtx *ctx);
/* The name of the function being called. */
const char *cas_fn(CasCtx *ctx);
/* The i-th argument as a JSON value (NULL when it is missing or `undefined`). */
const char *cas_arg(CasCtx *ctx, size_t i);
int cas_arg_is_undefined(CasCtx *ctx, size_t i);
const char *cas_str(CasCtx *ctx, size_t i);
int cas_int(CasCtx *ctx, size_t i, long long *out);
int cas_double(CasCtx *ctx, size_t i, double *out);
int cas_bool(CasCtx *ctx, size_t i, int *out);
/* Array arguments: the recorded JSON array converted to a C array in the
 * call's arena; *len holds its length. NULL when the argument is missing. */
size_t cas_array_len(CasCtx *ctx, size_t i);
const char **cas_str_array(CasCtx *ctx, size_t i, size_t *len);
long long *cas_int_array(CasCtx *ctx, size_t i, size_t *len);
double *cas_double_array(CasCtx *ctx, size_t i, size_t *len);

/* ---- answering ---- */

/* Copies text (len bytes, may contain NULs; len == (size_t)-1 means strlen)
 * into the answer arena and returns the stable pointer. */
const char *cas_take(CasCtx *ctx, const void *text, size_t len);
/* Answers `ok: value`; value is copied as raw JSON. */
void cas_return(CasCtx *ctx, const char *json);
void cas_return_str(CasCtx *ctx, const char *text);
void cas_return_int(CasCtx *ctx, long long value);
void cas_return_double(CasCtx *ctx, double value);
void cas_return_bool(CasCtx *ctx, int value);
void cas_return_null(CasCtx *ctx);
/* Answers `error: message` with the class `type` (e.g. "ValueError"). */
void cas_throw(CasCtx *ctx, const char *type, const char *message);
void cas_panic(CasCtx *ctx, const char *message);

/* ---- helpers ---- */

/* Allocates n bytes (zeroed) from the arena of the current call. */
void *cas_alloc(CasCtx *ctx, size_t n);
/* Duplicates text into the arena of the current call. */
char *cas_dup(CasCtx *ctx, const char *text);
char *cas_dupn(CasCtx *ctx, const char *text, size_t len);
double cas_nan(void);
double cas_infinity(void);

/* ---- small JSON reader/writer shared with the harness ---- */

typedef enum { CAS_NULL, CAS_BOOL, CAS_NUM, CAS_STR, CAS_ARR, CAS_OBJ } CasKind;

typedef struct CasValue CasValue;
struct CasValue {
    CasKind kind;
    int boolean;
    double number;
    /* numbers as written, so integers beyond a double survive */
    char *raw;
    char *text;
    size_t text_len;
    CasValue *items; /* array items / object values */
    char **keys;     /* object keys */
    size_t count;
};

/* Parses one JSON document from text; returns NULL on error and sets *err. */
CasValue *cas_json_parse(const char *text, size_t len, const char **err);
void cas_json_free(CasValue *value);
/* Looks up a key in an object (NULL when absent or not an object). */
const CasValue *cas_json_get(const CasValue *object, const char *key);
/* Writes value as JSON into a fresh buffer (free with free()). */
char *cas_json_write(const CasValue *value, size_t *len);
void cas_json_write_to(const CasValue *value, void (*sink)(void *, const char *, size_t),
                       void *user);
/* Appends a JSON-escaped string to the sink. */
void cas_json_write_string(const char *text, size_t len,
                           void (*sink)(void *, const char *, size_t), void *user);

#ifdef __cplusplus
}
#endif

#endif /* CAS_H */
