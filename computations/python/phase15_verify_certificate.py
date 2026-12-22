"""Phase 15 Task 3: brute-force verification (no nullspace code) of dual-containing certificates.
Reads a certificate file written by phase15_enum.c (bases of dual-containing submodules of one dimension),
input file for (G, L_b), and checks for each submodule N:
  (i)  N is a left R-submodule: L_b N subset N for all basis monomials b (membership via brute-force span test),
  (ii) N^perp subset N, where N^perp is computed by BRUTE FORCE over all vectors w of F_p^n,
       w in N^perp  iff  x G w^T = 0 for every basis vector x of N.
Writes results/outer_twist/phase15_certificate_check_*.json
Usage: python phase15_verify_certificate.py input.txt cert.txt out.json
"""
import itertools, json, sys


def read_input(fn):
    L = open(fn).read().split("\n")
    p, k, m, n, d = map(int, L[0].split())
    rows = [list(map(int, x.split())) for x in L[1:] if x.strip()]
    mats = [rows[b * n:(b + 1) * n] for b in range(d)]
    G = rows[d * n:d * n + n]
    return p, k, m, n, d, mats, G


def rank(vectors, p):
    A = [list(v) for v in vectors]
    r = 0
    if not A:
        return 0
    ncol = len(A[0])
    for c in range(ncol):
        pr = next((i for i in range(r, len(A)) if A[i][c] % p), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = pow(A[r][c], -1, p)
        A[r] = [(x * iv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        r += 1
    return r


def in_span(v, basis, p):
    return rank(list(basis) + [v], p) == rank(basis, p) if basis else all(x % p == 0 for x in v)


def read_certs(fn):
    subs, cur = [], None
    for ln in open(fn):
        if ln.startswith("submodule"):
            if cur is not None:
                subs.append(cur)
            cur = []
        elif ln.startswith("#"):
            continue
        elif ln.strip() and cur is not None:
            cur.append(list(map(int, ln.split())))
    if cur:
        subs.append(cur)
    return subs


if __name__ == "__main__":
    inp, cert, outj = sys.argv[1], sys.argv[2], sys.argv[3]
    p, k, m, n, d, mats, G = read_input(inp)
    subs = read_certs(cert)
    allvecs = list(itertools.product(range(p), repeat=n))
    report = dict(input=inp, certificate=cert, p=p, k=k, m=m, n=n, count=len(subs), checked=[], all_ok=True)
    for idx, N in enumerate(subs):
        dimN = rank(N, p)
        ok_sub = all(in_span([sum(M[i][j] * x[j] for j in range(n)) % p for i in range(n)], N, p)
                     for x in N for M in mats)
        # brute-force perp
        perp = []
        for w in allvecs:
            if all(sum(x[a] * G[a][b] * w[b] for a in range(n) for b in range(n)) % p == 0 for x in N):
                perp.append(w)
        ok_perp = all(in_span(list(w), N, p) for w in perp)
        report["checked"].append(dict(index=idx, dim=dimN, left_submodule=ok_sub, perp_size=len(perp),
                                      perp_dim=n - dimN, perp_subset_N=ok_perp))
        report["all_ok"] = report["all_ok"] and ok_sub and ok_perp
    json.dump(report, open(outj, "w"), indent=1)
    print("checked", len(subs), "all_ok", report["all_ok"])
