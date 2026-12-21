"""Exact linear algebra over F_p (p prime) using Python integers / numpy int64.

Used for spans, ranks, kernels (duals) in the pilot computations.
"""
import numpy as np


def rref_mod_p(M, p):
    """Return (R, pivots): reduced row echelon form over F_p of M, nonzero rows only."""
    M = np.array(M, dtype=np.int64) % p
    if M.ndim != 2:
        raise ValueError("expected a 2-D array")
    rows, cols = M.shape
    pivots = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c] % p)[0]
        if nz.size == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), -1, p)
        M[r] = (M[r] * inv) % p
        for i in range(rows):
            if i != r and M[i, c] % p:
                M[i] = (M[i] - M[i, c] * M[r]) % p
        pivots.append(c)
        r += 1
    return M[:r], pivots


def rank_mod_p(M, p):
    M = np.array(M, dtype=np.int64)
    if M.size == 0:
        return 0
    return len(rref_mod_p(M, p)[1])


def span_basis_mod_p(vectors, p):
    """Row-reduced basis of the F_p-span of the given vectors (list of 1-D arrays)."""
    if len(vectors) == 0:
        return np.zeros((0, 0), dtype=np.int64)
    M = np.array(vectors, dtype=np.int64)
    R, _ = rref_mod_p(M, p)
    return R


def nullspace_mod_p(M, p, ncols=None):
    """Basis (as rows) of {x in F_p^cols : M x = 0}."""
    M = np.array(M, dtype=np.int64)
    if M.size == 0:
        if ncols is None:
            raise ValueError("ncols required for empty matrix")
        return np.eye(ncols, dtype=np.int64)
    rows, cols = M.shape
    R, piv = rref_mod_p(M % p, p)
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for f in free:
        v = np.zeros(cols, dtype=np.int64)
        v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-R[i, f]) % p
        basis.append(v)
    if not basis:
        return np.zeros((0, cols), dtype=np.int64)
    return np.array(basis, dtype=np.int64)


def in_span(vectors_basis_rows, v, p):
    """True iff v lies in the F_p-row-span of the given basis rows."""
    B = np.array(vectors_basis_rows, dtype=np.int64)
    r1 = rank_mod_p(B, p) if B.size else 0
    r2 = rank_mod_p(np.vstack([B, np.array(v, dtype=np.int64)[None, :]]), p) if B.size else rank_mod_p(np.array(v, dtype=np.int64)[None, :], p)
    return r1 == r2
