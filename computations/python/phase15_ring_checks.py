"""Phase 15/16: exact ring and Gram checks on EVERY committed Phase 15 input file.

Writes results/outer_twist/phase15_ring_checks.json.
For z^i u^t inputs (phase15_input_*.txt, not *_uz.txt):
  R1  basis matrix at index i*k+t equals L_z^i L_u^t
  R2  L_z^2 = I, L_u^k = 0, L_z L_u = c L_u L_z
For all inputs (both bases):
  G1  Gram matrix symmetric; G1r rank over F_p (n means nondegenerate, so dim N^perp = n - dim N)
Exact integer/mod-p arithmetic; no random sampling.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from phase16_audit_inputs import read_input, matmul, ident, rank_mod  # noqa: E402

RES = os.path.join(HERE, "..", "..", "results", "outer_twist")


def check_file(path):
    p, k, m, n, D, L, G = read_input(path)
    name = os.path.basename(path)
    cval = p - 1 if re.search(r"_cm1", name) else 1
    rep = {"file": name, "p": p, "k": k, "m": m, "c": cval, "n": n, "D": D, "basis": "uz" if name.endswith("_uz.txt") else "zu"}
    rep["G1_symmetric"] = all(G[i][j] == G[j][i] for i in range(n) for j in range(n))
    rep["G1_rank"] = rank_mod(G, p)
    rep["G1_nondegenerate"] = rep["G1_rank"] == n
    if rep["basis"] == "zu":
        Lz = L[k]
        Lu = L[1] if k > 1 else None
        r1 = True
        for i in range(2):
            for t in range(k):
                e = ident(n)
                for _ in range(i):
                    e = matmul(e, Lz, p)
                for _ in range(t):
                    e = matmul(e, Lu, p)
                r1 = r1 and e == L[i * k + t]
        r2 = matmul(Lz, Lz, p) == ident(n)
        if k > 1:
            Lk = ident(n)
            for _ in range(k):
                Lk = matmul(Lk, Lu, p)
            r2 = r2 and all(x == 0 for row in Lk for x in row)
            A, B = matmul(Lz, Lu, p), matmul(Lu, Lz, p)
            r2 = r2 and all((A[i][j] - cval * B[i][j]) % p == 0 for i in range(n) for j in range(n))
        rep["R1_basis_is_zu_monomials"] = r1
        rep["R2_relations"] = r2
    else:
        rep["R1_basis_is_zu_monomials"] = None   # not applicable: u^t z^i basis, checked via Gram only
        rep["R2_relations"] = None
    return rep


if __name__ == "__main__":
    files = sorted(glob.glob(os.path.join(RES, "phase15_input_*.txt")))
    runs = [check_file(f) for f in files]
    out = {"description": "Phase 15 exact ring and Gram checks on all committed inputs (see phase15_ring_checks.py docstring)",
           "n_files": len(runs),
           "all_zu_relations_ok": all(r["R2_relations"] and r["R1_basis_is_zu_monomials"] for r in runs if r["basis"] == "zu"),
           "all_gram_symmetric": all(r["G1_symmetric"] for r in runs),
           "all_gram_nondegenerate": all(r["G1_nondegenerate"] for r in runs),
           "runs": runs}
    dest = os.path.join(RES, "phase15_ring_checks.json")
    json.dump(out, open(dest, "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "runs"}, indent=1))
    print("written", dest)
