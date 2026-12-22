"""Phase 11 Task 1/3: independent verification of frame-dependent CSS quantum codes.

For selected sigma-dual-containing ideals N and Euclidean frames M (M^T M = G):
  C := M N (codewords M v, v in N, as column vectors);  stabilizer S = {X(c) Z(c') : c, c' in C^perp},
  where C^perp is computed INDEPENDENTLY by nullspace of the generator matrix of C (standard dot product).
  Checks: C^perp subset C (self-orthogonal containment), dim S = 2 dim C^perp, k = n - dim S.
  Distance: brute force over the FULL symplectic normalizer N(S) = {P in F_p^{2n} : <P,s>=0 for all s in S}
  (for n <= 6, all p^{2n} Paulis are enumerated and vectorised), minimum Hamming weight of P (= |supp a ∪ supp b|)
  over P in N(S) \\ S.  Membership in S tested by rank.
For n = 8 the full Pauli enumeration (3^16) is too large; there the normalizer is enumerated as X(a)Z(b) with
a,b in C (exact), and membership in S by rank.  Output results/outer_twist/phase11_verify.json
"""
import json, os, sys, itertools, platform, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fp_linalg import rank_mod_p, nullspace_mod_p
import phase11_frames as pf
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase11_verify.json")


def span_all(B, p):
    B = np.array(B, dtype=np.int64) % p
    if B.size == 0:
        return np.zeros((1, 0), dtype=np.int64)
    coeffs = np.array(list(itertools.product(range(p), repeat=B.shape[0])), dtype=np.int64)
    return (coeffs @ B) % p


def in_rowspace(vecs_basis, v, p):
    B = np.array(vecs_basis, dtype=np.int64)
    return rank_mod_p(np.vstack([B, v[None, :]]) % p, p) == rank_mod_p(B, p)


def verify_full(C_rows, p, n):
    """C_rows: generator (rows) of C in F_p^n. Full symplectic brute force (n<=6)."""
    Cperp = np.array(nullspace_mod_p(np.array(C_rows, dtype=np.int64) % p, p, n), dtype=np.int64).reshape(-1, n) % p
    dimC = len(C_rows) if rank_mod_p(np.array(C_rows, dtype=np.int64) % p, p) == len(C_rows) else rank_mod_p(np.array(C_rows, dtype=np.int64) % p, p)
    contained = rank_mod_p(np.vstack([np.array(C_rows) % p, Cperp]) % p, p) == rank_mod_p(np.array(C_rows) % p, p) if len(Cperp) else True
    # stabilizer generators in symplectic form [X | Z]: X(c) = (c,0), Z(c) = (0,c)
    gens = []
    for c in Cperp:
        gens.append(np.concatenate([c, np.zeros(n, dtype=np.int64)]))
        gens.append(np.concatenate([np.zeros(n, dtype=np.int64), c]))
    S = np.array(gens, dtype=np.int64) % p if gens else np.zeros((0, 2 * n), dtype=np.int64)
    dimS = rank_mod_p(S, p) if len(S) else 0
    Om = np.block([[np.zeros((n, n), dtype=np.int64), np.eye(n, dtype=np.int64)], [-np.eye(n, dtype=np.int64), np.zeros((n, n), dtype=np.int64)]]) % p
    allP = np.array(list(itertools.product(range(p), repeat=2 * n)), dtype=np.int64)
    syn = (allP @ (S @ Om).T) % p if len(S) else np.zeros((len(allP), 0), dtype=np.int64)
    norm = allP[np.all(syn == 0, axis=1)]
    best = None
    for P in norm:
        if not np.any(P):
            continue
        if dimS and in_rowspace(S, P, p):
            continue
        w = int(np.count_nonzero(P[:n] | P[n:]))
        if best is None or w < best:
            best = w
    return dict(dimC=int(rank_mod_p(np.array(C_rows) % p, p)), dimCperp=int(len(Cperp)), CperpSubsetC=bool(contained),
                dimS=int(dimS), k=int(n - dimS), d=best, normalizer_size=int(len(norm)), method="full symplectic enumeration")


def verify_pairs(C_rows, p, n):
    """n=8: normalizer enumerated as X(a)Z(b), a,b in C; membership via C^perp."""
    Cm = np.array(C_rows, dtype=np.int64) % p
    dimC = rank_mod_p(Cm, p)
    Cperp = np.array(nullspace_mod_p(Cm, p, n), dtype=np.int64).reshape(-1, n) % p
    contained = rank_mod_p(np.vstack([Cm, Cperp]) % p, p) == dimC if len(Cperp) else True
    CW = span_all(Cm, p)
    CpW = span_all(Cperp, p) if len(Cperp) else np.zeros((1, n), dtype=np.int64)
    # membership of a in C^perp: a . c_i = 0 for c_i in C (equivalently a in C^perp iff a orthogonal to C)
    inCperp = lambda a: not np.any((Cm @ a) % p)
    best = None
    for a in CW:
        for b in CW:
            if inCperp(a) and inCperp(b):
                continue                          # element of S
            w = int(np.count_nonzero(a | b))
            if best is None or w < best:
                best = w
    return dict(dimC=int(dimC), dimCperp=int(len(Cperp)), CperpSubsetC=bool(contained), dimS=int(2 * len(Cperp)),
                k=int(n - 2 * len(Cperp)), d=best, method="normalizer X(a)Z(b), a,b in C (exact)")


def find_frame_with_d(ideal_N, G, p, n, target_d, rng, tries=3000):
    for _ in range(tries):
        M = pf.random_frame(G, p, n, rng, tries=30)
        if M is None:
            continue
        d = pf.code_distance(ideal_N, G, M, p)
        if d is not None and d >= target_d:
            return M, d
    return None, None


def main():
    res = {"description": "Phase 11 independent verification of frame CSS codes", "meta": {"python": platform.python_version()}, "codes": []}
    rng = random.Random(1)
    for (p, k, m, want) in [(5, 2, 1, [2]), (3, 3, 1, [2]), (3, 2, 2, [2])]:
        ideals, G, n = pf.dual_containing_ideals(p, k, m)
        for I in ideals:
            if I["dimN"] * 2 - n < 1 or I["dimN"] == n:
                continue
            M, d_frame = find_frame_with_d(I["N"], G, p, n, 2, rng, tries=3000 if n <= 6 else 400)
            if M is None:
                continue
            N = I["N"]
            # codewords of C = M N as row vectors: (M v)^T for v in N rows
            C_rows = [list((M @ v) % p) for v in N]
            if n <= 6:
                ver = verify_full(C_rows, p, n)
            else:
                ver = verify_pairs(C_rows, p, n)
            entry = dict(p=p, k=k, m=m, n=n, dimN=I["dimN"], frame=M.tolist(), recomputed=ver,
                         predicted_k=2 * I["dimN"] - n, predicted_d=d_frame,
                         consistent=(ver["d"] == d_frame and ver["k"] == 2 * I["dimN"] - n and ver["CperpSubsetC"]))
            res["codes"].append(entry)
            print(json.dumps({x: entry[x] for x in ("p", "k", "m", "n", "dimN", "predicted_k", "predicted_d", "consistent")}),
                  "recomputed:", {x: ver[x] for x in ("k", "d", "CperpSubsetC", "method")}, flush=True)
            break   # one verified code per (p,k,m,dimN class) is enough here
    json.dump(res, open(OUT, "w"), indent=2)
    print("written")


if __name__ == "__main__":
    main()
