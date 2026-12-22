"""Phase 10 Task 1 (m=2, PARTIAL/SAMPLED): does every nonsplit left submodule of R^2 (p=3,k=2,c=-1) have a
diagonal-unit multiple diag(g1,g2) (g_j in R^x) that is split?  Exhaustive enumeration of submodules (phase9),
but for each nonsplit N only a fixed random sample of unit pairs is tried (seed 0, cap 400 pairs), so a
'not found' means 'not found in sample', not a refutation.
Output results/outer_twist/phase10_m2_diag_units.json
"""
import json, os, sys, platform, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from phase9_structure import Setup, enumerate_all, rank
from phase9_counterexample_check import mul, rref, in_span
from phase10_units import full_units
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase10_m2_diag_units.json")
P, K, M, C = 3, 2, 2, 2


def split_flag(rows, S):
    e = S.e
    return all(S.in_span(rows, S.rmul(r, e)) for r in rows)


def diag_mul(S, v, gs):
    X = S.vec_to_el(v); R = S.R
    out = np.stack([R.mul(X[j], gs[j]) for j in range(S.m)])
    return S.el_to_vec(out)


def main():
    S = Setup(P, K, C, M); n = S.n
    # flat unit lists -> (2,k) arrays for ChainSkewRing.mul
    U = [np.array(u, dtype=np.int64).reshape(2, K) for u in full_units(P, K, C)]
    subs, _ = enumerate_all(S)
    rng = random.Random(0)
    pairs = [(a, b) for a in range(len(U)) for b in range(len(U))]
    nonsplit = 0; found = 0; exhaustive_tests = 0; examples = []
    for N in subs:
        d = N.shape[0]
        if d == 0 or d == n: continue
        rows = [np.array(r, dtype=np.int64) for r in N]
        if split_flag(rows, S): continue
        nonsplit += 1
        ok = False
        sample = pairs  # exhaustive over all diagonal unit pairs
        for ia, ib in sample:
            gs = [U[ia], U[ib]]
            Ng = [diag_mul(S, r, gs) for r in rows]
            if split_flag(Ng, S):
                ok = True; examples.append({"g1": U[ia].reshape(-1).tolist(), "g2": U[ib].reshape(-1).tolist()}); break
        found += ok
    res = dict(p=P, k=K, m=M, c=C, n=n, submodules_nontrivial=len([N for N in subs if 0 < N.shape[0] < n]),
               nonsplit=nonsplit, nonsplit_with_split_diagonal_multiple_found_in_sample=found,
               sampled_pairs_per_ideal=len(pairs), units=len(U), exhaustive_over_submodules=True,
               sampled_over_unit_pairs=False, note="exhaustive over diagonal unit pairs (36^2); not found = no diagonal multiple splits",
               example_first_found=examples[:1])
    print(json.dumps(res), flush=True)
    json.dump({"description": "Phase 10 m=2 diagonal-unit splitting (sampled)", "meta": {"python": platform.python_version()}, "result": res},
              open(OUT, "w"), indent=2)
    print("written")


if __name__ == "__main__":
    main()
