"""Phase 15 Task 4: exact S(k,m) for the c=+1 Frobenius reduction via the C enumerator (independent of the
Python code in phase14_c1_frobenius.py). Module: A_k^m as a left A_k-module, A_k = F_p[u]/(u^k), with
Frobenius Gram G[(j,s),(j',s')] = [j=j'][s+s'=k-1] (eps_A(c)=c_{k-1}, form <x,y>=sum_j eps_A(x_j y_j)).
Dual-containing (CSS convention, N^perp subset N) A-submodules give S(k,m). Writes input files and runs phase15_enum.
Usage: python phase15_frobenius_c.py p k m  -> prints dims of dual-containing A-submodules (proper, nonzero).
"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "..", "results", "outer_twist")


def write_input(p, k, m, path):
    n = k * m
    def idx(j, s): return j * k + s
    mats = []
    for t in range(k):              # action of u^t on A^m: coefficient shift
        M = [[0] * n for _ in range(n)]
        for j in range(m):
            for s in range(k):
                if s + t < k:
                    M[idx(j, s + t)][idx(j, s)] = 1
        mats.append(M)
    G = [[0] * n for _ in range(n)]
    for j in range(m):
        for s in range(k):
            for s2 in range(k):
                if s + s2 == k - 1:
                    G[idx(j, s)][idx(j, s2)] = 1
    with open(path, "w") as f:
        f.write(f"{p} {k} {m} {n} {k}\n")
        for M in mats:
            for row in M:
                f.write(" ".join(map(str, row)) + "\n")
        for row in G:
            f.write(" ".join(map(str, row)) + "\n")


def dc_dims(p, k, m, exe):
    inp = os.path.join(RES, f"phase15_frob_input_p{p}_k{k}_m{m}.txt")
    write_input(p, k, m, inp)
    out = os.path.join(tempfile.mkdtemp(), "frob")
    subprocess.run([exe, inp, str(k * m), out], check=True, capture_output=True)
    res = {}
    for ln in open(out + "_summary.txt"):
        if ln.startswith("dim "):
            parts = ln.split()
            d, cnt, dc = int(parts[1].rstrip(":")), int(parts[3]), int(parts[5])
            if dc and 0 < d < k * m:
                res[d] = dc
    return res


if __name__ == "__main__":
    import shutil
    exe = os.path.join(tempfile.mkdtemp(), "enum")
    subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(HERE, "phase15_enum.c")], check=True)
    cases = [tuple(map(int, a.split(","))) for a in sys.argv[1:]] or [(3, 3, 2), (5, 3, 2), (7, 3, 2), (3, 2, 3), (5, 2, 3), (3, 3, 1), (7, 3, 1), (3, 3, 3)]
    import json
    out = {}
    for (p, k, m) in cases:
        if p ** (k * m) > 50_000_000:
            out[f"p{p}_k{k}_m{m}"] = "skipped: p^(km) too large for exhaustive enumeration in this session"
            continue
        r = dc_dims(p, k, m, exe)
        out[f"p{p}_k{k}_m{m}"] = dict(dual_containing_proper_dim_multiplicities=r, S_set=sorted(r))
        print(p, k, m, sorted(r), r, flush=True)
    json.dump(out, open(os.path.join(RES, "phase15_frobenius_S_values.json"), "w"), indent=1)
