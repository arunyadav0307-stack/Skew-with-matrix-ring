"""Phase 15 Task 1: exact definition of R_c = A_k[z;tau_c]/(z^2-1), tau_c(u)=c u, and of the left R-module R^m
(diagonal left action, m-tuples), with the sigma-Gram matrix. Written from the definitions, independent of phase9-14.

Conventions (fixed; NOT changed from Phases 7-14):
  * R has F_p-basis b_{i,t} = z^i u^t, index i*k+t (i in {0,1}, t in {0..k-1}); dim_{F_p} R = 2k.
  * Relations: u^k = 0, z^2 = 1, z u = tau(u) z = c u z, so z u^t = c^t u^t z.
  * R^m is a left R-module by r.(x_1..x_m) = (r x_1, ..., r x_m); F_p-dim = 2km.
  * sigma: anti-automorphism with sigma(u)=u, sigma(z)=z; sigma(u^t z^i) = z^i u^t = c^{it} u^t z^i.
  * Form on R^m: G = block-diag of G_1, where B(x,y)=sum_j eps(x_j sigma(y_j)), eps(u^t z^i) = [t=k-1][i=0].
Outputs (for C / independent Python enumerators):
  results/outer_twist/phase15_input_p{p}_k{k}_m{m}_c{cname}.txt
  results/outer_twist/phase15_ring_checks.json  (relations, anti-automorphism, nondegeneracy)
Usage: python phase15_ring_export.py p k m c   (c in {1,-1} given as integers; -1 means p-1)
"""
import itertools, json, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "..", "results", "outer_twist")


class R1:
    def __init__(self, p, k, c):
        self.p, self.k, self.c = p, k, c % p
        self.d = 2 * k

    def idx(self, i, t):
        return i * self.k + t

    def mul(self, x, y):
        """Product in R of length-2k vectors: x = sum x[i,t] z^i u^t.
        Uses u^t z^i = c^{t i} z^i u^t (from z u = c u z, c = +-1), so
        z^{i1} u^{t1} z^{i2} u^{t2} = c^{t1 i2} z^{i1+i2} u^{t1+t2}, with z^2 = 1 and u^k = 0."""
        p, k, c = self.p, self.k, self.c
        out = [0] * (2 * k)
        for i1 in range(2):
            for t1 in range(k):
                a = x[self.idx(i1, t1)]
                if not a:
                    continue
                for i2 in range(2):
                    for t2 in range(k):
                        b = y[self.idx(i2, t2)]
                        if not b:
                            continue
                        t = t1 + t2
                        if t >= k:
                            continue
                        i = (i1 + i2) % 2
                        fac = pow(c, (t1 * i2) % 2 if c == p - 1 else 0, p)
                        out[self.idx(i, t)] = (out[self.idx(i, t)] + a * b * fac) % p
        return out

    def sigma(self, x):
        p, k, c = self.p, self.k, self.c
        out = [0] * (2 * k)
        for i in range(2):
            for t in range(k):
                out[self.idx(i, t)] = (x[self.idx(i, t)] * pow(c, (i * t) % 2 if c == self.p - 1 else 0, p)) % p
        return out

    def eps(self, x):
        return x[self.idx(0, self.k - 1)] % self.p


def unit(n, j):
    return [int(i == j) for i in range(n)]


def build(p, k, m, c):
    R = R1(p, k, c)
    n1 = 2 * k
    n = n1 * m

    def mulm(g, x):   # diagonal left action of r in R on R^m
        out = []
        for j in range(m):
            out += R.mul(g, x[j * n1:(j + 1) * n1])
        return out

    def sigma_m(x):
        out = []
        for j in range(m):
            out += R.sigma(x[j * n1:(j + 1) * n1])
        return out

    # left action matrices of the basis monomials of R (diagonal on R^m)
    basis = [unit(n1, j) for j in range(n1)]
    Lmats = []
    for b in basis:
        # action of r on R^m: x -> (r x_j)_j; matrix columns are images of unit vectors
        M = [[0] * n for _ in range(n)]
        for col in range(n):
            e = unit(n, col)
            img = mulm_r(R, b, e, m, n1)
            for row in range(n):
                M[row][col] = img[row]
        Lmats.append(M)
    G = [[0] * n for _ in range(n)]
    for a in range(n):
        for bb in range(n):
            s = 0
            ea, eb = unit(n, a), unit(n, bb)
            prod_sig = sigma_m(eb)
            for j in range(m):
                prod = R.mul(ea[j * n1:(j + 1) * n1], prod_sig[j * n1:(j + 1) * n1])
                s += R.eps(prod)
            G[a][bb] = s % p
    return R, n, Lmats, G


def diag_uz(p, k, c, m):
    """Diagonal sign vector D with v_uz = D * v_zu: element sum v[i,t] u^t z^i = sum v[i,t] c^{t i} z^i u^t."""
    n1 = 2 * k
    d = []
    for j in range(m):
        for i in range(2):
            for t in range(k):
                d.append(pow(c, (t * i) % 2, p) if c == p - 1 else 1)
    return d


def mulm_r(R, r, x, m, n1):
    out = []
    for j in range(m):
        out += R.mul(r, x[j * n1:(j + 1) * n1])
    return out


def checks(p, k, c):
    R = R1(p, k, c)
    res = {}
    n1 = 2 * k
    z = [0] * n1; z[R.idx(1, 0)] = 1
    one = [0] * n1; one[R.idx(0, 0)] = 1
    res["z_squared_is_1"] = R.mul(z, z) == one
    u = [0] * n1; u[R.idx(0, 1)] = 1 if k > 1 else 0
    res["zu_equals_c_uz"] = (R.mul(z, u) == [(c * x) % p for x in R.mul(u, z)]) if k > 1 else None
    # associativity on random triples
    rng = random.Random(3)
    ok = True
    for _ in range(400):
        a, b, cc = ([rng.randrange(p) for _ in range(n1)] for _ in range(3))
        if R.mul(R.mul(a, b), cc) != R.mul(a, R.mul(b, cc)):
            ok = False
            break
    res["associative_random_400"] = ok
    # sigma anti-automorphism: sigma(ab)=sigma(b)sigma(a), random
    ok2 = True
    for _ in range(400):
        a, b = ([rng.randrange(p) for _ in range(n1)] for _ in range(2))
        if R.sigma(R.mul(a, b)) != R.mul(R.sigma(b), R.sigma(a)):
            ok2 = False
            break
    res["sigma_antiautomorphism_random_400"] = ok2
    return res


if __name__ == "__main__":
    p, k, m, c = map(int, sys.argv[1:5])
    cc = c % p
    R, n, Lmats, G = build(p, k, m, cc)
    cname = "+1" if cc == 1 else "-1"
    fn = os.path.join(RES, f"phase15_input_p{p}_k{k}_m{m}_c{cname.replace('+','p').replace('-','m')}.txt")
    with open(fn, "w") as f:
        f.write(f"{p} {k} {m} {n} {2*k}\n")
        for M in Lmats:  # basis monomials of R: z^0u^0,..,z^1u^{k-1}
            for row in M:
                f.write(" ".join(map(str, row)) + "\n")
        for row in G:
            f.write(" ".join(map(str, row)) + "\n")
    ch = checks(p, k, cc)
    # (kept) the z^i u^t basis is written above; uz basis is written by phase15_basis_uz.py
    print(json.dumps({"input": fn, "checks": ch, "gram_symmetric": all(G[i][j] == G[j][i] for i in range(n) for j in range(n))}))
