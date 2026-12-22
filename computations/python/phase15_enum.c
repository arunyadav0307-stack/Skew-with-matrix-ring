/* Phase 15 exhaustive enumerator (C, independent of the Python code).
 * Enumerates ALL left R-submodules of R^m over F_p (R acts diagonally by matrices L_b, b basis of R),
 * by BFS over sums of cyclic submodules, dedup by reduced row echelon form (RREF).
 * Dual-containing test: N subset N^B  <=>  x G y^T = 0 for all basis pairs (x,y) of N.
 * Usage: enum input.txt maxdim outprefix [cert_dims...]
 * Input (see phase15_ring_export.py): "p k m n d", then d matrices n x n (L_b), then G (n x n).
 * Output: outprefix_summary.txt (counts per dimension, total and dual-containing) and
 *         outprefix_cert_dim{D}.txt (bases of all dual-containing submodules of dimension D, if requested).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 16
static int P, K, M, N, D;
static int L[MAXN][MAXN][MAXN]; /* L[b][row][col] */
static int G[MAXN][MAXN];
static int inv_tab[MAXN * 0 + 64];

typedef struct { int dim; uint8_t *rows; } Sub; /* rows: dim*N bytes, RREF */

/* RREF in place on r x N matrix (rows of uint8); returns rank, rows compacted to first rank rows */
static int rref(uint8_t *A, int r, int n) {
    int rank = 0;
    for (int c = 0; c < n && rank < r; c++) {
        int pr = -1;
        for (int i = rank; i < r; i++) if (A[i * n + c] % P) { pr = i; break; }
        if (pr < 0) continue;
        if (pr != rank) for (int j = 0; j < n; j++) { uint8_t t = A[pr * n + j]; A[pr * n + j] = A[rank * n + j]; A[rank * n + j] = t; }
        int iv = inv_tab[A[rank * n + c] % P];
        for (int j = 0; j < n; j++) A[rank * n + j] = (uint8_t)((A[rank * n + j] * iv) % P);
        for (int i = 0; i < r; i++) if (i != rank && A[i * n + c] % P) {
            int f = A[i * n + c] % P;
            for (int j = 0; j < n; j++) A[i * n + j] = (uint8_t)((A[i * n + j] + (P - f) * A[rank * n + j]) % P);
        }
        rank++;
    }
    return rank;
}

/* hash set of subspaces keyed by (dim, RREF bytes) */
typedef struct { Sub *items; size_t cap, cnt; uint64_t *keys; } Set;
static uint64_t fnv(const uint8_t *b, size_t len, int dim) {
    uint64_t h = 1469598103934665603ULL ^ (uint64_t)dim;
    for (size_t i = 0; i < len; i++) { h ^= b[i]; h *= 1099511628211ULL; }
    return h;
}
static void set_init(Set *s, size_t cap) { s->cap = cap; s->cnt = 0; s->items = calloc(cap, sizeof(Sub)); s->keys = calloc(cap, sizeof(uint64_t)); }
static int set_insert(Set *s, int dim, uint8_t *rows, int *idx_out);
static void set_grow(Set *s) {
    Set t; set_init(&t, s->cap * 2);
    for (size_t i = 0; i < s->cap; i++) if (s->items[i].rows) {
        size_t len = (size_t)s->items[i].dim * N; uint64_t h = fnv(s->items[i].rows, len, s->items[i].dim);
        size_t j = h & (t.cap - 1); while (t.items[j].rows) j = (j + 1) & (t.cap - 1);
        t.items[j] = s->items[i]; t.keys[j] = h; t.cnt++;
    }
    free(s->items); free(s->keys); *s = t;
}
/* insert; returns 1 if new (and takes ownership of rows), 0 if present (rows freed) */
static int set_insert(Set *s, int dim, uint8_t *rows, int *idx_out) {
    if (s->cnt * 2 >= s->cap) set_grow(s);
    size_t len = (size_t)dim * N; uint64_t h = fnv(rows, len, dim);
    size_t j = h & (s->cap - 1);
    while (s->items[j].rows) {
        if (s->keys[j] == h && s->items[j].dim == dim && memcmp(s->items[j].rows, rows, len) == 0) { free(rows); return 0; }
        j = (j + 1) & (s->cap - 1);
    }
    s->items[j].dim = dim; s->items[j].rows = rows; s->keys[j] = h; s->cnt++;
    if (idx_out) *idx_out = (int)j;
    return 1;
}


/* N^B = {w : (N G) w^T = 0}. Dual-containing (CSS convention): N^B subset N. */
static int dual_contained(const uint8_t *S, int d) {
    if (d == 0) return 0;
    int A[MAXN][MAXN];
    for (int a = 0; a < d; a++) for (int y = 0; y < N; y++) {
        long s = 0; for (int x = 0; x < N; x++) s += S[a * N + x] * G[x][y];
        A[a][y] = (int)(s % P);
    }
    /* RREF of A (d x N) over F_p */
    int piv[MAXN]; int rank = 0;
    for (int c = 0; c < N && rank < d; c++) {
        int pr = -1; for (int i = rank; i < d; i++) if (A[i][c]) { pr = i; break; }
        if (pr < 0) continue;
        for (int j = 0; j < N; j++) { int t = A[pr][j]; A[pr][j] = A[rank][j]; A[rank][j] = t; }
        int iv = inv_tab[A[rank][c]];
        for (int j = 0; j < N; j++) A[rank][j] = (A[rank][j] * iv) % P;
        for (int i = 0; i < d; i++) if (i != rank && A[i][c]) { int f = A[i][c];
            for (int j = 0; j < N; j++) A[i][j] = (A[i][j] + (P - f) * A[rank][j]) % P; }
        piv[rank] = c; rank++;
    }
    int ispiv[MAXN] = {0}; for (int r = 0; r < rank; r++) ispiv[piv[r]] = 1;
    /* nullspace basis vectors */
    uint8_t *NB = malloc((size_t)N * N + 1); int nb = 0;
    for (int fc = 0; fc < N; fc++) if (!ispiv[fc]) {
        int w[MAXN] = {0}; w[fc] = 1;
        for (int r = 0; r < rank; r++) w[piv[r]] = (P - A[r][fc]) % P;
        for (int j = 0; j < N; j++) NB[nb * N + j] = (uint8_t)w[j];
        nb++;
    }
    /* test: rank(S + NB) == d */
    uint8_t *T = malloc((size_t)(d + nb) * N + 1);
    memcpy(T, S, (size_t)d * N); memcpy(T + (size_t)d * N, NB, (size_t)nb * N);
    int r = rref(T, d + nb, N);
    free(T); free(NB);
    return r == d;
}

/* apply L_b to vector v */
static void act(int b, const int *v, int *out) {
    for (int i = 0; i < N; i++) { int s = 0; for (int j = 0; j < N; j++) s += L[b][i][j] * v[j]; out[i] = s % P; }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: enum input maxdim outprefix [cert dims...]\n"); return 1; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("input"); return 1; }
    if (fscanf(f, "%d %d %d %d %d", &P, &K, &M, &N, &D) != 5) return 2;
    for (int b = 0; b < D; b++) for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) if (fscanf(f, "%d", &L[b][i][j]) != 1) return 3;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) if (fscanf(f, "%d", &G[i][j]) != 1) return 4;
    fclose(f);
    int maxdim = atoi(argv[2]);
    for (int a = 1; a < P; a++) for (int b = 1; b < P; b++) if (a * b % P == 1) inv_tab[a] = b;
    /* 1. cyclic submodules */
    Set cyc; set_init(&cyc, 1 << 16);
    long total_vec = 1; for (int i = 0; i < N; i++) total_vec *= P;
    int v[MAXN], w[MAXN];
    for (long code = 1; code < total_vec; code++) {
        long c = code; for (int i = 0; i < N; i++) { v[i] = c % P; c /= P; }
        uint8_t *A = malloc((size_t)D * N * sizeof(uint8_t) + 1);
        for (int b = 0; b < D; b++) { act(b, v, w); for (int i = 0; i < N; i++) A[b * N + i] = (uint8_t)w[i]; }
        int r = rref(A, D, N);
        uint8_t *rows = malloc((size_t)r * N + 1); memcpy(rows, A, (size_t)r * N); free(A);
        if (!set_insert(&cyc, r, rows, NULL)) {}
    }
    /* collect cyclic bases */
    int ncyc = (int)cyc.cnt;
    Sub *cy = malloc(sizeof(Sub) * ncyc); int q = 0;
    for (size_t i = 0; i < cyc.cap; i++) if (cyc.items[i].rows) cy[q++] = cyc.items[i];
    fprintf(stderr, "cyclic submodules (nonzero): %d\n", ncyc);
    /* 2. BFS over sums */
    Set all; set_init(&all, 1 << 16);
    uint8_t *zero = malloc(1); set_insert(&all, 0, zero, NULL);
    /* queue as dynamic array of indices into all.items (items may move on grow -> store copies of rows) */
    size_t qcap = 1 << 16, qh = 0, qt = 0; Sub *queue = malloc(sizeof(Sub) * qcap);
    queue[qt].dim = 0; queue[qt].rows = malloc(1); qt++;
    while (qh < qt) {
        Sub S = queue[qh++];
        for (int ci = 0; ci < ncyc; ci++) {
            /* check C subset S: rank(S + C) == dim S */
            int r0 = S.dim, rc = cy[ci].dim;
            if (r0 + rc > N) { /* still compute if fits */ }
            if (r0 + rc > maxdim && r0 + rc > N) continue;
            uint8_t *A = malloc((size_t)(r0 + rc) * N + 1);
            memcpy(A, S.rows, (size_t)r0 * N); memcpy(A + (size_t)r0 * N, cy[ci].rows, (size_t)rc * N);
            int r = rref(A, r0 + rc, N);
            if (r == r0) { free(A); continue; }
            if (r > maxdim) { free(A); continue; }
            uint8_t *rows = malloc((size_t)r * N + 1); memcpy(rows, A, (size_t)r * N); free(A);
            if (set_insert(&all, r, rows, NULL)) {
                if (qt >= qcap) { qcap *= 2; queue = realloc(queue, sizeof(Sub) * qcap); }
                Sub T; T.dim = r; T.rows = malloc((size_t)r * N + 1); memcpy(T.rows, rows, (size_t)r * N);
                queue[qt++] = T;
            }
        }
    }
    /* 3. count and dual-containing test */
    int cnt_dim[MAXN + 1] = {0}, dc_dim[MAXN + 1] = {0};
    char sname[512]; snprintf(sname, sizeof sname, "%s_summary.txt", argv[3]);
    FILE *so = fopen(sname, "w");
    for (size_t i = 0; i < all.cap; i++) if (all.items[i].rows) {
        Sub *S = &all.items[i]; cnt_dim[S->dim]++;
        int ok = dual_contained(S->rows, S->dim);
        if (ok) dc_dim[S->dim]++;
    }
    fprintf(so, "convention: dual-containing means N^perp subset N (CSS). dim 0 counted, dim n (whole module) counted when N^perp=0.\n"); fprintf(so, "p=%d k=%d m=%d n=%d maxdim=%d total_submodules_dim<=maxdim=%zu cyclic=%d\n", P, K, M, N, maxdim, all.cnt, ncyc);
    for (int d = 0; d <= N; d++) if (cnt_dim[d]) fprintf(so, "dim %d: submodules %d dual_containing %d\n", d, cnt_dim[d], dc_dim[d]);
    fclose(so);
    /* certificates for requested dims */
    for (int a = 4; a < argc; a++) {
        int dd = atoi(argv[a]);
        char cname[512]; snprintf(cname, sizeof cname, "%s_cert_dim%d.txt", argv[3], dd);
        FILE *co = fopen(cname, "w"); int written = 0;
        for (size_t i = 0; i < all.cap; i++) if (all.items[i].rows && all.items[i].dim == dd) {
            Sub *S = &all.items[i]; int ok = dual_contained(S->rows, S->dim);
            if (ok) { written++; fprintf(co, "submodule %d\n", written); for (int r = 0; r < S->dim; r++) { for (int j = 0; j < N; j++) fprintf(co, "%d ", S->rows[r * N + j]); fprintf(co, "\n"); } }
        }
        fprintf(co, "# count %d\n", written); fclose(co);
    }
    printf("ok total=%zu\n", all.cnt);
    return 0;
}
