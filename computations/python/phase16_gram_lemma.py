"""Phase 16: exact check of the Gram lemma and of det G = 1 on every committed u^t z^i-basis input.

Lemma G-uz (PROVED by hand, see mathematics/proofs/phase16_theorem_W_scope.md, Section 3):
  with sigma(u)=u, sigma(z)=z, eps(u^a z^b) = [a=k-1][b=0], and B(x,y) = eps(x sigma(y)),
  in the basis u^t z^i (index i*k+t per block of R, m blocks) one has
      B(u^t z^i, u^{t'} z^{i'}) = [t+t' = k-1] [i = i']   (no dependence on c).
  Hence G_uz = I_m (x) I_2 (x) J_k, with J_k the k x k anti-identity, and det G = det(J_k)^{2m} = 1.
This script checks the EXACT matrix equality and det G mod p for every committed *_uz.txt input.
Output: results/outer_twist/phase16_gram_lemma_check.json
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from phase16_audit_inputs import read_input  # noqa: E402

RES = os.path.join(HERE, "..", "..", "results", "outer_twist")


def det_mod(M, p):
    A = [list(r) for r in M]
    n = len(A)
    d = 1
    for c in range(n):
        piv = next((i for i in range(c, n) if A[i][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            d = -d
        d = d * A[c][c] % p
        inv = pow(A[c][c], p - 2, p)
        for i in range(c + 1, n):
            f = A[i][c] * inv % p
            A[i] = [(x - f * y) % p for x, y in zip(A[i], A[c])]
    return d % p


def expected_G_uz(p, k, m):
    n = 2 * k * m
    G = [[0] * n for _ in range(n)]
    for j in range(m):
        for i in range(2):
            for t in range(k):
                for i2 in range(2):
                    for t2 in range(k):
                        if i == i2 and t + t2 == k - 1:
                            G[j * 2 * k + i * k + t][j * 2 * k + i2 * k + t2] = 1
    return G


if __name__ == "__main__":
    runs = []
    for f in sorted(glob.glob(os.path.join(RES, "phase15_input_*_uz.txt"))):
        p, k, m, n, D, L, G = read_input(f)
        exact = G == expected_G_uz(p, k, m)
        d = det_mod(G, p)
        runs.append({"file": os.path.basename(f), "p": p, "k": k, "m": m, "n": n,
                     "G_equals_I_m_x_I_2_x_Jk": exact, "det_mod_p": d})
    out = {"description": "Phase 16 exact check of Lemma G-uz and det G = 1 on committed u^t z^i inputs",
           "n_files": len(runs), "all_exact": all(r["G_equals_I_m_x_I_2_x_Jk"] for r in runs),
           "all_det_one": all(r["det_mod_p"] == 1 for r in runs), "runs": runs}
    dest = os.path.join(RES, "phase16_gram_lemma_check.json")
    json.dump(out, open(dest, "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "runs"}, indent=1))
    print("written", dest)
