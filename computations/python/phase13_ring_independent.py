"""Phase 13 Task 1: INDEPENDENT re-implementation of R_c^m = (A_k[z;tau]/(z^2-1))^m, A_k = F_p[u]/(u^k),
tau(u)=c u, relation z a = tau(a) z.  Written from the definitions only (does not import phase9/10/11/12).

Element of R (m=1): vector of length 2k, index (i,t) -> i*k+t, meaning u^t z^i.
Product: (a1 + b1 z)(a2 + b2 z) = (a1 a2 + b1 tau(b2)) + (a1 b2 + b1 tau(a2)) z,  with a_i, b_i in A_k.
Left ideals = F_p-subspaces closed under left multiplication by u and z (generators).
Form: B(x,y) = sum_j eps(x_j * sigma(y_j)), sigma(u)=u, sigma(z)=z, sigma an anti-automorphism (checked),
eps(x) = coefficient of u^{k-1} z^0.  Split test (convention-free): N = (N e) + (N f) with e=(1+z)/2, f=(1-z)/2,
equivalently N e subset N (N a left ideal, so N e and N f are left ideals and e+f=1, ef=0).
Output: results/outer_twist/phase13_ring_independent.json
"""
import itertools, json, os, platform, random, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "results", "outer_twist", "phase13_ring_independent.json")


def rref(rows, p):
    A = [list(r) for r in rows]
    piv, r = [], 0
    if not A:
        return ()
    ncol = len(A[0])
    for c in range(ncol):
        pr = next((i for i in range(r, len(A)) if A[i][c] % p), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = pow(A[r][c], -1, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
        if r == len(A):
            break
    return tuple(tuple(x) for x in A[:r])


class Ring:
    """R^m for given p,k,c (c in F_p, c^2 = 1)."""
    def __init__(self, p, k, c, m=1):
        assert (c * c) % p == 1
        self.p, self.k, self.c, self.m = p, k, c % p, m
        self.n1 = 2 * k          # dim of R
        self.n = 2 * k * m       # dim of R^m

    def tau_pow_coeffs(self, a, j):
        # tau^j(a)(u) = a(c^j u): coefficient t multiplied by c^{j t}
        return [(x * pow(self.c, j * t, self.p)) % self.p for t, x in enumerate(a)]

    def mul1(self, x, y):
        """Product in R (m=1). x,y length 2k: first k = a (z^0 part), last k = b (z^1 part)."""
        p, k = self.p, self.k
        a1, b1, a2, b2 = x[:k], x[k:], y[:k], y[k:]
        def pm(u, v):  # product in A_k
            out = [0] * k
            for s in range(k):
                if u[s] == 0: continue
                for t in range(k - s):
                    out[s + t] = (out[s + t] + u[s] * v[t]) % p
            return out
        tb2 = self.tau_pow_coeffs(b2, 1); ta2 = self.tau_pow_coeffs(a2, 1)
        A = [(x1 + x2) % p for x1, x2 in zip(pm(a1, a2), pm(b1, tb2))]
        B = [(x1 + x2) % p for x1, x2 in zip(pm(a1, b2), pm(b1, ta2))]
        return A + B

    def mul(self, x, y):
        """Product in R^m: componentwise."""
        n1 = self.n1
        out = []
        for j in range(self.m):
            out += self.mul1(x[j * n1:(j + 1) * n1], y[j * n1:(j + 1) * n1])
        return out

    def elements(self):
        return [list(v) for v in itertools.product(range(self.p), repeat=self.n)]

    def eps(self, x1):
        # coefficient of u^{k-1} z^0 in an R-element of length 2k
        return x1[self.k - 1] % self.p

    def sigma1(self, x):
        """sigma on R (m=1) defined on basis by sigma(u^t z^i)=sigma(z)^i sigma(u)^t = z^i u^t (anti-automorphism)."""
        p, k = self.p, self.k
        out = [0] * (2 * k)
        for i in range(2):
            for t in range(k):
                coef = x[i * k + t]
                if coef == 0: continue
                # z^i u^t as element: u^t z^i = u^t z^i; z^i u^t = tau^i(u^t) z^i = c^{i t} u^t z^i
                out[i * k + t] = (out[i * k + t] + coef * pow(self.c, i * t, p)) % p
        return out

    def sigma(self, x):
        n1 = self.n1; out = []
        for j in range(self.m):
            out += self.sigma1(x[j * n1:(j + 1) * n1])
        return out

    def gram(self):
        n = self.n
        basis = [[1 if i == j else 0 for i in range(n)] for j in range(n)]
        G = np.zeros((n, n), dtype=np.int64)
        for a in range(n):
            for b in range(n):
                prod = self.mul(basis[a], self.sigma(basis[b]))
                G[a, b] = sum(self.eps(prod[j * self.n1:(j + 1) * self.n1]) for j in range(self.m)) % self.p
        return G

    def check_antiautomorphism(self, trials=300, seed=0):
        rng = random.Random(seed)
        p, n = self.p, self.n
        for _ in range(trials):
            x = [rng.randrange(p) for _ in range(n)]; y = [rng.randrange(p) for _ in range(n)]
            if self.sigma(self.mul(x, y)) != self.mul(self.sigma(y), self.sigma(x)):
                return False
        return True

    def left_closure(self, vecs):
        """Smallest left ideal containing vecs (closure under left mult by u and z)."""
        gens = [self.mul(self.u_el(), [0]*0 or None) if False else None]  # placeholder (not used)
        return None


def u_elem(R):
    v = [0] * R.n
    if R.k > 1:
        v[1] = 1            # u = basis index (i=0,t=1) -> position 1 in first block
    return v


def z_elem(R):
    v = [0] * R.n
    v[R.k] = 1              # z = (i=1,t=0) -> position k in first block
    return v


def span_closure(R, vecs, U, Z):
    """Left ideal generated by vecs: close under x -> U*x and x -> Z*x (left multiplication)."""
    p = R.p
    basis = rref(vecs, p) if vecs else ()
    frontier = [list(b) for b in basis]
    while frontier:
        new = []
        for x in frontier:
            for y in (R.mul(U, x), R.mul(Z, x)):
                cand = basis + (tuple(y),)
                if rref(list(cand), p) != basis:
                    basis = rref(list(cand), p)
                    new.append(y)
        frontier = new
        # keep basis rows as frontier candidates handled above
    return basis


def all_left_ideals(R):
    p = R.p
    U = u_elem(R) if R.m == 1 else None
    # R^m is a left R-module with DIAGONAL action: u and z act on every block simultaneously.
    gens = []
    uu = [0] * R.n; zz = [0] * R.n
    for j in range(R.m):
        if R.k > 1: uu[j * R.n1 + 1] = 1
        zz[j * R.n1 + R.k] = 1
    gens = [uu, zz]
    def closure(vecs):
        basis = rref(vecs, p) if vecs else ()
        while True:
            new = list(basis)
            for x in basis:
                for g in gens:
                    new.append(R.mul(g, list(x)))
            nb = rref(new, p) if new else ()
            if nb == basis:
                return basis
            basis = nb
    # all cyclic left ideals
    cyc = set()
    for x in itertools.product(range(p), repeat=R.n):
        x = list(x)
        if not any(x):
            continue
        cyc.add(closure([x]))
    cyc = list(cyc)
    ideals = {()}
    frontier = {()}
    while frontier:
        nxt = set()
        for S in frontier:
            for C in cyc:
                T = rref(list(S) + list(C), p) if (S or C) else ()
                if T not in ideals:
                    ideals.add(T); nxt.add(T)
        frontier = nxt
    return sorted(ideals, key=lambda s: (len(s), s)), cyc


def dual_B(N, G, p, n):
    """B-dual (right orthogonal under G): {w : N G w^T = 0}; returns rref basis."""
    N = np.array(N, dtype=np.int64).reshape(-1, n)
    if N.shape[0] == 0:
        return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
    M = (N @ G) % p
    # nullspace of M over F_p
    rows = rref([list(map(int, r)) for r in M], p)
    piv = [next(j for j in range(n) if r[j]) for r in rows]
    free = [j for j in range(n) if j not in piv]
    basis = []
    for f in free:
        v = [0] * n; v[f] = 1
        for r, pc in zip(rows, piv):
            v[pc] = (-r[f]) % p
        basis.append(v)
    return rref(basis, p) if basis else ()


def in_span(vec, basis, p):
    if not basis:
        return not any(x % p for x in vec)
    return rref(list(basis) + [list(vec)], p) == rref(list(basis), p)


def is_split(R, N):
    """Ne subset N with e=(1+z)/2 acting on the right: x -> x*e (right multiplication by e in R^m)."""
    p = R.p
    half = pow(2, -1, p)
    e = [0] * R.n
    for j in range(R.m):
        e[j * R.n1 + 0] = half       # 1 = u^0 z^0 at position 0 of block
        e[j * R.n1 + R.k] = half     # z = position k
    return all(in_span(R.mul(list(x), e), N, p) for x in N)


def run_case(p, k, m, c):
    R = Ring(p, k, c, m)
    assert R.check_antiautomorphism(), "sigma not an anti-automorphism"
    G = R.gram()
    ideals, cyc = all_left_ideals(R)
    n = R.n
    dc = []
    for N in ideals:
        if len(N) in (0, n):
            continue
        NB = dual_B(N, G, p, n)
        if all(in_span(v, N, p) for v in NB):
            dc.append(dict(dimN=len(N), split=is_split(R, N), N=[list(r) for r in N], NB=[list(r) for r in NB]))
    return dict(p=p, k=k, m=m, c=c % p, n=n, num_left_ideals=len(ideals), num_cyclic=len(cyc),
                gram=G.tolist(), dual_containing=len(dc),
                nonsplit=sum(1 for d in dc if not d["split"]),
                nonsplit_dimN=sorted(d["dimN"] for d in dc if not d["split"]),
                dual_containing_dimN=sorted(d["dimN"] for d in dc),
                ideals_detail=dc)


if __name__ == "__main__":
    cases = [(3, 2, 1), (5, 2, 1), (3, 3, 1), (5, 3, 1), (3, 4, 1), (3, 2, 2)]
    out = dict(description="Phase 13 independent ring/ideal re-implementation (EXACT enumeration of all left ideals)",
               meta=dict(python=platform.python_version(), numpy=np.__version__), runs=[])
    for (p, k, m) in cases:
        for c in (p - 1, 1):
            r = run_case(p, k, m, c)
            print(json.dumps({x: r[x] for x in ("p", "k", "m", "c", "n", "num_left_ideals", "dual_containing", "nonsplit", "nonsplit_dimN")}), flush=True)
            out["runs"].append(r)
    json.dump(out, open(OUT, "w"), indent=1)
    print("written", OUT)
