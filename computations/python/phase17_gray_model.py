"""Phase 17 independent model: S_k = M_3(F_3[u]/u^k), Joshi et al. Gray maps, outer twist.

Everything is F_3-linear linear algebra on explicit coordinates. No code is shared with
the Phase 13-16 enumerators.

Coordinates for S_k (dimension 9k over F_3):
  x = sum_{t<k} u^t ( d_{3t+1} + e d_{3t+2} + e^2 d_{3t+3} ),  d_i in F_27,
  e^3 = 1, a e = e sigma(a), sigma(a) = a^3 (F_27 = F_3[w]/(w^3 - w - 1)).
  Each d_i is stored as 3 F_3-coordinates, so an element is a vector of length 9k.

Isomorphism to M_3(F_3[u]/u^k): F_27 is a 3-dim F_3-space, a in F_27 acts by
multiplication M_a, and e acts by E = sigma^2 (= sigma^{-1}). This satisfies
e b = sigma^{-1}(b) e, so e^j a -> E^j M_a gives a homomorphism A -> End_{F_3}(F_27)=M_3(F_3).
It is verified numerically in phase17_gray_verify.py.
"""
from itertools import product

P_ = 3
K_BASE = 3  # F_27 has F_3-dimension 3

# Cyclic-algebra convention. CONV = +1: a e = e sigma(a)  (Joshi et al., eq. (1)); E = sigma^2.
# CONV = -1: a e = e sigma^{-1}(a) (the opposite presentation); E = sigma.
# Changing CONV changes the multiplication table and the Psi-isomorphism consistently.
CONV = 1


# ---------- F_3 linear algebra ----------
def rref_mod3(rows, ncols):
    """Row-reduce a list of F_3 row vectors; return (basis rows in RREF, pivot cols)."""
    A = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        pr = None
        for i in range(r, len(A)):
            if A[i][c] % 3:
                pr = i
                break
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = 1 if A[r][c] % 3 == 1 else 2
        A[r] = [(x * inv) % 3 for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % 3:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % 3 for j in range(ncols)]
        piv.append(c)
        r += 1
        if r == len(A):
            break
    return [tuple(x) for x in A[:r]], piv


def span_key(vectors, ncols):
    """Canonical key of the F_3-span of vectors (RREF tuple)."""
    basis, _ = rref_mod3(vectors, ncols)
    return tuple(basis)


def nullspace_mod3(M, ncols):
    """Basis of {x in F_3^ncols : M x = 0}, M given as list of rows."""
    basis, piv = rref_mod3(M, ncols) if M else ([], [])
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for f in free:
        x = [0] * ncols
        x[f] = 1
        for row, pc in zip(basis, piv):
            x[pc] = (-row[f]) % 3
        out.append(tuple(x))
    return out


def in_span(v, basis, ncols):
    """Membership of v in the F_3-span of basis (basis already RREF or any)."""
    b2, _ = rref_mod3(list(basis) + [v], ncols)
    b1, _ = rref_mod3(list(basis), ncols)
    return len(b2) == len(b1)


# ---------- F_27 = F_3[w]/(w^3 - w - 1) ----------
def f27_mul(a, b):
    # a, b: tuples (c0, c1, c2) meaning c0 + c1 w + c2 w^2
    prod5 = [0] * 5
    for i in range(3):
        for j in range(3):
            prod5[i + j] = (prod5[i + j] + a[i] * b[j]) % 3
    # reduce w^4 = w^2 + w, w^3 = w + 1
    for d in (4, 3):
        c = prod5[d]
        if c:
            prod5[d] = 0
            if d == 4:
                prod5[2] = (prod5[2] + c) % 3
                prod5[1] = (prod5[1] + c) % 3
            else:
                prod5[1] = (prod5[1] + c) % 3
                prod5[0] = (prod5[0] + c) % 3
    return tuple(prod5[:3])


def f27_add(a, b):
    return tuple((x + y) % 3 for x, y in zip(a, b))


def f27_scal(c, a):
    return tuple((c * x) % 3 for x in a)


F27_ELEMS = [tuple(t) for t in product(range(3), repeat=3)]
ZERO = (0, 0, 0)
ONE = (1, 0, 0)
W = (0, 1, 0)


def f27_pow(a, n):
    r = ONE
    for _ in range(n):
        r = f27_mul(r, a)
    return r


def sigma(a):
    """Frobenius a -> a^3."""
    return f27_pow(a, 3)


def sigma_pow(a, s):
    s %= 3
    r = a
    for _ in range(s):
        r = sigma(r)
    return r


# Check the Frobenius order is 3 and the field is a field (every nonzero element invertible).
def _check_field():
    for a in F27_ELEMS:
        if a == ZERO:
            continue
        assert any(f27_mul(a, b) == ONE for b in F27_ELEMS), a
    assert f27_pow(W, 27) == W


_check_field()


# ---------- coordinates of S_k ----------
class SK:
    """S_k = M_3(F_3[u]/u^k) in the Joshi d-coordinates (dimension 9k over F_3)."""

    def __init__(self, k):
        assert k >= 1
        self.k = k
        self.dim = 9 * k  # F_3-dimension

    # d-list: list of 3k elements of F_27; flatten to 9k F_3 coords
    @staticmethod
    def flat(dlist):
        out = []
        for d in dlist:
            out.extend(d)
        return tuple(out)

    def unflat(self, v):
        return [tuple(v[3 * i: 3 * i + 3]) for i in range(3 * self.k)]

    def zero(self):
        return tuple([0] * self.dim)

    # product in A[u]/u^k via d-coordinates (from the rule e^j a * e^l b = e^{j+l} sigma^l(a) b)
    def mul(self, x, y):
        dx = self.unflat(x)
        dy = self.unflat(y)
        out = [ZERO] * (3 * self.k)
        for t in range(self.k):
            for j in range(3):
                a = dx[3 * t + j]
                if a == ZERO:
                    continue
                for s in range(self.k - t):
                    for l in range(3):
                        b = dy[3 * s + l]
                        if b == ZERO:
                            continue
                        val = f27_mul(sigma_pow(a, (CONV * l) % 3), b)
                        idx_t = t + s
                        idx_j = (j + l) % 3
                        pos = 3 * idx_t + idx_j
                        out[pos] = f27_add(out[pos], val)
        return self.flat(out)

    # matrix form Psi: S_k -> M_3(F_3[u]/u^k) with entries in F_3[u]/u^k.
    # Returns a 3x3 array of length-k lists (coefficients of u^t, t<k), entries in F_3.
    def psi(self, x):
        dx = self.unflat(x)
        M = [[[0] * self.k for _ in range(3)] for _ in range(3)]
        for t in range(self.k):
            for j in range(3):
                a = dx[3 * t + j]
                E_pow = sigma_pow(ONE, 0)  # placeholder
                Mat = psi_element(a, j)
                for r in range(3):
                    for c in range(3):
                        M[r][c][t] = (M[r][c][t] + Mat[r][c]) % 3
        return M

    def psi_flat(self, x):
        """Flat F_3 representation of Psi(x): 9 entries each with k coefficients (row, col, t)."""
        M = self.psi(x)
        out = []
        for r in range(3):
            for c in range(3):
                out.extend(M[r][c])
        return tuple(out)


def psi_element(a, j):
    """3x3 F_3 matrix of e^j a acting on F_27 (basis 1,w,w^2): column i = image of basis i."""
    cols = []
    for i, basis in enumerate([ONE, W, f27_mul(W, W)]):
        # operator x -> E^j(M_a x) with E = sigma^2 ; e^j a acts as E^j M_a
        img = f27_mul(a, basis)
        img = sigma_pow(img, (-CONV * j) % 3)  # E^j, E = sigma^{-CONV}
        cols.append(img)
    M = [[0] * 3 for _ in range(3)]
    for c in range(3):
        for r in range(3):
            M[r][c] = cols[c][r]
    return M


def matmul3(A, B):
    return [[sum(A[r][m] * B[m][c] for m in range(3)) % 3 for c in range(3)] for r in range(3)]


# ---------- Gray maps (Joshi et al., Sect. 2.1 and 6.2) ----------
def theta_gray(dlist, k):
    """Joshi Sect 2.1 Lee-type map theta: F_27^{3k} -> F_27^{3k}.
    theta = (d_{3k}, d_{3k-1}+d_{3k}, ..., d_2+d_{3k}, d_1+...+d_{3k})."""
    n3 = 3 * k
    d = dlist
    out = [d[n3 - 1]]
    for i in range(n3 - 2, 0, -1):  # d_{3k-1}..d_2 (1-based) -> indices n3-2..1
        out.append(f27_add(d[i], d[n3 - 1]))
    total = ZERO
    for x in d:
        total = f27_add(total, x)
    out.append(total)
    return out


def phi1_gray(dlist):
    """Joshi Sect 6.2, k=3: (d9, d8+d7, d7, d6, d5, d4, d3+d2, d2, d1) (1-based)."""
    D = lambda i: dlist[i - 1]
    return [D(9), f27_add(D(8), D(7)), D(7), D(6), D(5), D(4), f27_add(D(3), D(2)), D(2), D(1)]


def phi2_gray(dlist):
    """Joshi Sect 6.2, k=2: (d6, d5+d4, d4, d3+d2, d2, d1) (1-based)."""
    D = lambda i: dlist[i - 1]
    return [D(6), f27_add(D(5), D(4)), D(4), f27_add(D(3), D(2)), D(2), D(1)]


def gray_F3_matrix(k, which):
    """F_3-matrix (rows: output coords, cols: input coords) of the Gray map on S_k.
    which in {'theta','phi'}; phi = phi1 for k=3, phi2 for k=2."""
    dim = 9 * k
    cols = []
    for i in range(dim):
        v = [0] * dim
        v[i] = 1
        dl = SK(k).unflat(tuple(v))
        if which == 'theta':
            out = theta_gray(dl, k)
        elif which == 'phi' and k == 3:
            out = phi1_gray(dl)
        elif which == 'phi' and k == 2:
            out = phi2_gray(dl)
        else:
            raise ValueError
        cols.append(SK.flat(out))
    # matrix M[r][c] = cols[c][r]
    return [[cols[c][r] for c in range(dim)] for r in range(dim)]


def apply_F3(M, v):
    return tuple(sum(M[r][c] * v[c] for c in range(len(v))) % 3 for r in range(len(M)))


# ---------- outer twist Theta = Ad(P) o tau_c ----------
P_DIAG = (1, -1, 1)


def theta_twist(S, c, x):
    """Outer twist on S_k: tau_c(u)=c u (F_3 scalar c=+-1), Ad(P), P=diag(1,-1,1).
    Acts on the matrix form Psi(x) by X_t -> c^t * P X_t P^{-1}; returned in d-coordinates."""
    M = S.psi(x)  # M[r][c][t]
    k = S.k
    # tau_c : coefficient of u^t gets multiplied by c^t
    newM = [[[0] * k for _ in range(3)] for _ in range(3)]
    for r in range(3):
        for cc in range(3):
            sgn = P_DIAG[r] * P_DIAG[cc]  # (P X P^{-1})_{rc} = p_r p_c X_{rc}
            for t in range(k):
                newM[r][cc][t] = (sgn * (c ** t) * M[r][cc][t]) % 3
    return psi_inverse(S, newM)


def psi_inverse(S, M):
    """Inverse of Psi: rebuild d-coordinates from matrix form M[r][c][t] (F_3 entries)."""
    k = S.k
    # Psi is F_3-linear: find preimage by solving with basis images (precompute table lazily)
    table = _psi_table(S)
    # table: list of (psi_flat image) for basis vectors
    target = []
    for r in range(3):
        for cc in range(3):
            target.extend(M[r][cc])
    target = tuple(target)
    # Solve linear system over F_3: sum_i a_i table[i] = target
    cols = [list(t) for t in table]  # each is image of basis e_i (length 9k)
    m = len(cols)
    rows = [[cols[i][r] for i in range(m)] + [target[r]] for r in range(len(target))]
    sol = _solve_mod3(rows, m)
    return tuple(sol)


_TABLE_CACHE = {}


def set_convention(conv):
    """Set CONV (+1 or -1) and clear caches. Used by phase17_convention_robustness.py."""
    global CONV
    assert conv in (1, -1)
    CONV = conv
    _TABLE_CACHE.clear()


def _psi_table(S):
    if S.k not in _TABLE_CACHE:
        tab = []
        for i in range(S.dim):
            v = [0] * S.dim
            v[i] = 1
            tab.append(S.psi_flat(tuple(v)))
        _TABLE_CACHE[S.k] = tab
    return _TABLE_CACHE[S.k]


def _solve_mod3(aug, m):
    A = [list(r) for r in aug]
    piv = []
    r = 0
    for c in range(m):
        pr = None
        for i in range(r, len(A)):
            if A[i][c] % 3:
                pr = i
                break
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = 1 if A[r][c] == 1 else 2
        A[r] = [(x * inv) % 3 for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % 3:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % 3 for j in range(m + 1)]
        piv.append(c)
        r += 1
    # consistency
    for i in range(r, len(A)):
        assert A[i][m] % 3 == 0, "inconsistent system"
    sol = [0] * m
    for row, pc in zip(A[:r], piv):
        sol[pc] = row[m] % 3
    return sol


# ---------- F_27 pairing and duals on F_27^N (Joshi's reversed inner product) ----------
def f27_pair_reversed(x, y):
    """<x,y>_R = sum_i x_i y_{N-1-i} over F_27 (x,y lists of F_27 elements)."""
    N = len(x)
    acc = ZERO
    for i in range(N):
        acc = f27_add(acc, f27_mul(x[i], y[N - 1 - i]))
    return acc


def f27_dual_of_F3_span(basis_flat, N):
    """Set {y in F_27^N : <x,y>_R = 0 for all x in span_F3(basis)} as an F_3-subspace (flat coords).
    basis_flat: list of flat F_3 vectors of length 3N (F_27 coordinates grouped by 3)."""
    unknowns = 3 * N
    eqs = []
    for x in basis_flat:
        xs = [tuple(x[3 * i: 3 * i + 3]) for i in range(N)]
        # <x,y> is F_3-linear in y: coefficient matrix via unit vectors of y
        for comp in range(3):
            row = []
            for j in range(unknowns):
                yv = [0] * unknowns
                yv[j] = 1
                ys = [tuple(yv[3 * i: 3 * i + 3]) for i in range(N)]
                val = f27_pair_reversed(xs, ys)
                row.append(val[comp])
            eqs.append(row)
    return nullspace_mod3(eqs, unknowns)


def F27_scalar_closed(basis_flat, N, w_index=None):
    """Is the F_3-span closed under multiplication by the generator w of F_27?"""
    basis, _ = rref_mod3(list(basis_flat), 3 * N)
    for v in basis:
        xs = [tuple(v[3 * i: 3 * i + 3]) for i in range(N)]
        wx = []
        for a in xs:
            wx.extend(f27_mul(W, a))
        if not in_span(tuple(wx), basis, 3 * N):
            return False
    return True
