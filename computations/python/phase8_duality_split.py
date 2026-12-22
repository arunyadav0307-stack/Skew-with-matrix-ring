"""Phase 8 Task 2/3: does the splitting invariant interact with the annihilator duality A(.)?
p = 3, k = 2 (computed cases), c in {-1, 1}, m in {1, 2}.  For each nontrivial left submodule N:
  split(N), split(A(N)), dim(N cap A(N)) (hull dimension), A(N) subset N (dual containing).
Exhaustive over all submodules returned by enumerate_submodules.  Output: results/outer_twist/phase8_duality_split.json
"""
import json, os, sys, time, platform
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from outer_twist_reduction import ChainSkewRing
from fp_linalg import rank_mod_p
import outer_twist_audit_and_codes as aud
import outer_twist_intrinsic as oti          # ann_of(N_rows,R,m,n): A(N) in F_p^n
import phase8_split_invariant as s8
P, K = 3, 2
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase8_duality_split.json")


def rank(rows, p=P):
    rows = [np.asarray(r, dtype=np.int64) % p for r in rows]
    return rank_mod_p(np.array(rows, dtype=np.int64), p) if rows else 0


def split_flag(N, Ve, Vf, d, p=P):
    dN = d
    dim_e = rank(N) + rank(Ve) - rank(N + Ve) if Ve else 0
    dim_f = rank(N) + rank(Vf) - rank(N + Vf) if Vf else 0
    return dN == dim_e + dim_f


def run(c, m):
    t0 = time.time()
    R = ChainSkewRing(P, K, 2, c)
    n = 2 * K * m
    # V_e, V_f as in phase8_split_invariant
    info, R2, e, f = s8.analyse_ring(P, K, c)
    Re_basis = s8.basis_of([s8.mul_(R, b, e, P).reshape(-1) for b in aud.basis_R(R)], P)
    Rf_basis = s8.basis_of([s8.mul_(R, b, f, P).reshape(-1) for b in aud.basis_R(R)], P)
    Ve, Vf = [], []
    for j in range(m):
        for v in Re_basis:
            w = np.zeros(n, dtype=np.int64); w[j * 2 * K:(j + 1) * 2 * K] = v; Ve.append(w)
        for v in Rf_basis:
            w = np.zeros(n, dtype=np.int64); w[j * 2 * K:(j + 1) * 2 * K] = v; Vf.append(w)
    # RIGHT pieces for the right submodule A(N): eR^m and fR^m (right ideals)
    Er_basis = s8.basis_of([s8.mul_(R, e, b, P).reshape(-1) for b in aud.basis_R(R)], P)
    Fr_basis = s8.basis_of([s8.mul_(R, f, b, P).reshape(-1) for b in aud.basis_R(R)], P)
    Ver, Vfr = [], []
    for j in range(m):
        for v in Er_basis:
            w = np.zeros(n, dtype=np.int64); w[j * 2 * K:(j + 1) * 2 * K] = v; Ver.append(w)
        for v in Fr_basis:
            w = np.zeros(n, dtype=np.int64); w[j * 2 * K:(j + 1) * 2 * K] = v; Vfr.append(w)
    _, subs, dimV = aud.enumerate_submodules(P, K, c, m)
    subsets = {}
    table = {"note": "split(N): left pieces Re^m,Rf^m; split(A(N)): right pieces eR^m,fR^m", "total": 0, "split_N": 0, "split_dual_equal": 0, "dual_containing": 0,
             "hull_dim_hist": {}, "split_pairs": {}, "dual_split_counts": {}}
    for kk in subs:
        d = len(kk)
        if d == 0 or d == dimV:
            continue
        table["total"] += 1
        N = [np.array(v, dtype=np.int64) for v in kk]
        A = oti.ann_of(np.array(kk, dtype=np.int64), R, m, n)
        A = [np.array(v, dtype=np.int64) for v in A]
        dA = len(A)
        sN = split_flag(N, Ve, Vf, d)
        sA = split_flag(A, Ver, Vfr, dA) if dA else True   # right-module split of A(N)
        hull = d + dA - rank(N + A) if dA else 0
        dc = all(rank(N + [a]) == d for a in A) if dA else True
        table["split_N"] += int(sN)
        if dc:
            kdc = f"dual_containing_split={sN}"
            table[kdc] = table.get(kdc, 0) + 1
        table["dual_containing"] += int(dc)
        key = f"split(N)={sN},split(A(N))={sA}"
        table["split_pairs"][key] = table["split_pairs"].get(key, 0) + 1
        table["hull_dim_hist"][f"split={sN},hull={hull}"] = table["hull_dim_hist"].get(f"split={sN},hull={hull}", 0) + 1
    table["seconds"] = round(time.time() - t0, 1)
    return {"c": c % P, "m": m, "n": n, **table}


if __name__ == "__main__":
    out = {"description": "Phase 8 splitting vs annihilator duality (p=3,k=2)",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "runs": []}
    for c in (P - 1, 1):
        for m in (1, 2):
            r = run(c, m)
            out["runs"].append(r)
            print(json.dumps(r), flush=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=2)
    print("written", OUT)
