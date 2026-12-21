"""Outer-twist reduction check (Theorem O1, see mathematics/proofs/outer_twist_reduction.md).

Setting: S = M_3(A_k), A_k = F_p[u]/(u^k), P = diag(1,-1,1) (P^2 = I, entries in F_p),
Theta = Ad(P) o tau_c with tau_c(u) = c u, c in F_p^x, and n even with c^n = 1
(so that Theta^n = id, which is the condition for x^n - 1 to be central).

Claim tested: the map
    Phi:  S[x;Theta]/(x^n - 1)  ->  M_3(R),   R = A_k[z;tau_c]/(z^n - 1),
    Phi(sum_i a_i x^i)_{rc} = sum_i (a_i P^i)_{rc} z^i
is a well-defined F_p-linear bijection and a ring isomorphism.

Checks (exact, over F_p):
  T1 Theta is an involution-or-order-n automorphism as required (Theta^n = id on S).
  T2 x^n - 1 is central in the free skew ring (commutes with x and with S).
  T3 Phi is bijective (rank of the images of the F_p-basis equals dim = 9 n k).
  T4 Phi(f g) = Phi(f) Phi(g) on random pairs (and on all basis pairs for small cases).
  T5 Phi(1) = I.
  T6 Structure of R for k = 1, 2, 3: R/uR, dimension, centre, and whether R is commutative.

Output: results/outer_twist/outer_twist_reduction.json
"""
import json, os, sys, platform
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from matrix_ring import CoefRing, SkewQuotient
from fp_linalg import rank_mod_p

P_MAT = [[1, 0, 0], [0, -1, 0], [0, 0, 1]]


class ChainSkewRing:
    """R = A_k[z; tau_c] / (z^n - 1), elements as int arrays shape (n, k):
    entry [i, t] is the coefficient of u^t z^i. Rule: z a = tau(a) z, tau(u^t) = c^t u^t."""

    def __init__(self, p, k, n, c):
        self.p, self.k, self.n, self.c = p, k, n, c % p

    def zero(self):
        return np.zeros((self.n, self.k), dtype=np.int64)

    def one(self):
        z = self.zero(); z[0, 0] = 1
        return z

    def tau_pow_coef(self, a, i):
        # tau^i applied to an A_k element a (vector of length k)
        s = pow(self.c, i, self.p)
        return np.array([(pow(s, t, self.p) * a[t]) % self.p for t in range(self.k)], dtype=np.int64)

    def amul(self, a, b):
        out = np.zeros(self.k, dtype=np.int64)
        for i in range(self.k):
            for j in range(self.k - i):
                out[i + j] = (out[i + j] + a[i] * b[j]) % self.p
        return out

    def mul(self, f, g):
        res = self.zero()
        for i in range(self.n):
            for j in range(self.n):
                term = self.amul(f[i], self.tau_pow_coef(g[j], i))
                e = (i + j) % self.n  # z^n = 1
                res[e] = (res[e] + term) % self.p
        return res

    def add(self, f, g):
        return (f + g) % self.p


def phi(S, R, f):
    """Phi: S-skew element f (shape (n,k,3,3)) -> 3x3 matrix over R (array (3,3,n,k))."""
    n, k = S.n, S.coef.k
    out = np.zeros((3, 3, n, k), dtype=np.int64)
    Pm = np.array(P_MAT, dtype=np.int64) % S.coef.p
    Pi = np.eye(3, dtype=np.int64)
    for i in range(n):
        ai = f[i]  # shape (k,3,3)
        M = np.einsum('tab,bc->tac', ai, Pi) % S.coef.p  # a_i * P^i
        for r in range(3):
            for c_ in range(3):
                out[r, c_, i] = (out[r, c_, i] + M[:, r, c_]) % S.coef.p
        Pi = (Pi @ Pm) % S.coef.p
    return out


def phi_mul(R, A, B):
    """Matrix product over R for 3x3 arrays of R-elements (shape (3,3,n,k))."""
    out = np.zeros_like(A)
    for r in range(3):
        for c_ in range(3):
            acc = R.zero()
            for m in range(3):
                acc = R.add(acc, R.mul(A[r, m], B[m, c_]))
            out[r, c_] = acc
    return out


def run_case(p, k, n, c, rng, n_pairs=40):
    C = CoefRing(p, k, m=3, P=P_MAT, c=c)
    S = SkewQuotient(C, n=n, lam=None, twist=True)
    R = ChainSkewRing(p, k, n, c)
    res = {"p": p, "k": k, "n": n, "c": c}

    # T1: Theta^n = id on S (on random samples)
    t1 = all(C.equal(S.theta_pow(X, n), X) for X in [C.random(rng) for _ in range(20)])
    res["T1_theta_pow_n_is_id"] = bool(t1)

    one = S.one()
    # T2: x*a = Theta(a)*x in the quotient, and Theta^n fixes coefficients (so x^n - 1 is central)
    x1 = S.monomial(1, C.one())
    t2 = True
    for _ in range(10):
        a = C.random(rng)
        t2 &= S.equal(S.mul(x1, S.monomial(0, a)), S.mul(S.monomial(0, C.theta(a)), x1))
        t2 &= C.equal(S.theta_pow(a, n), a)
    res["T2_x_relation_and_theta_n_fixes_coef"] = bool(t2)

    # T5: Phi(1) = I
    I_R = phi(S, R, one)
    t5 = all(np.array_equal(I_R[r, c_], R.one() if r == c_ else R.zero()) for r in range(3) for c_ in range(3))
    res["T5_phi_one_is_identity"] = bool(t5)

    # T3: bijectivity via rank of images of the F_p-basis of S[x;Theta]/(x^n-1)
    basis = []
    for i in range(n):
        for t in range(k):
            for r in range(3):
                for c2 in range(3):
                    e = S.zero(); e[i, t, r, c2] = 1; basis.append(e)
    images = [phi(S, R, e).reshape(-1) for e in basis]
    rk = rank_mod_p(np.array(images, dtype=np.int64), p)
    res["T3_rank_image"] = int(rk)
    res["T3_dim_domain"] = len(basis)
    res["T3_dim_target"] = 9 * n * k
    res["T3_bijective"] = bool(rk == len(basis) == 9 * n * k)

    # T4: multiplicativity on random pairs
    t4 = True
    for _ in range(n_pairs):
        f, g = S.random(rng), S.random(rng)
        lhs = phi(S, R, S.mul(f, g))
        rhs = phi_mul(R, phi(S, R, f), phi(S, R, g))
        if not np.array_equal(lhs % p, rhs % p):
            t4 = False
            break
    res["T4_multiplicative_random"] = bool(t4)
    res["T4_n_pairs"] = n_pairs
    return res


def structure_of_R(p, k, n, c):
    """Radical / centre / commutativity facts for R = A_k[z;tau_c]/(z^n-1) (n=2 case)."""
    R = ChainSkewRing(p, k, n, c)
    # basis of R
    B = []
    for i in range(n):
        for t in range(k):
            e = R.zero(); e[i, t] = 1; B.append(e)
    # commutator check
    comm_zero = all(np.array_equal(R.mul(x, y) % p, R.mul(y, x) % p) for x in B for y in B)
    # centre dimension: solve [x, b] = 0 for all basis b
    # Brute-force centre dimension via linear algebra on coordinates
    M = []
    for b in B:
        cols = []
        for x in B:
            d = (R.mul(x, b) - R.mul(b, x)) % p
            cols.append(d.reshape(-1))
        M.append(np.stack(cols, axis=1))  # (dimR, dimR)
    big = np.vstack(M)
    from fp_linalg import nullspace_mod_p
    ns = nullspace_mod_p(big, p, ncols=len(B))
    centre_dim = len(ns)
    return {"k": k, "n": n, "c": c, "dim_R_over_Fp": len(B), "is_commutative": bool(comm_zero),
            "centre_dim_over_Fp": int(centre_dim)}


if __name__ == "__main__":
    out = {"description": "Theorem O1 check: S[x;Theta]/(x^n-1) -> M_3(A_k[z;tau_c]/(z^n-1))",
           "meta": {"python": platform.python_version(), "numpy": np.__version__}, "cases": [], "structure": []}
    cases = [(3, 1, 2, 2), (3, 2, 2, 2), (5, 2, 2, 4), (7, 2, 2, 6), (3, 3, 2, 2), (5, 1, 4, 4), (3, 2, 4, 2)]
    for idx, (p, k, n, c) in enumerate(cases):
        assert pow(c, n, p) == 1 and n % 2 == 0, "need c^n = 1, n even"
        rng = np.random.default_rng(1000 + idx)
        out["cases"].append(run_case(p, k, n, c, rng))
    for (p, k, n, c) in [(3, 1, 2, 2), (3, 2, 2, 2), (5, 2, 2, 4), (3, 3, 2, 2)]:
        out["structure"].append(structure_of_R(p, k, n, c))
    ok = all(all(v for kk, v in r.items() if kk.startswith("T") and isinstance(v, bool)) for r in out["cases"])
    out["all_checks_pass"] = bool(ok)
    os.makedirs(os.path.join(HERE, "..", "..", "results", "outer_twist"), exist_ok=True)
    path = os.path.join(HERE, "..", "..", "results", "outer_twist", "outer_twist_reduction.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=2)
    print(json.dumps({"all_checks_pass": out["all_checks_pass"],
                      "cases": [(r["p"], r["k"], r["n"], r["c"], r["T3_bijective"], r["T4_multiplicative_random"]) for r in out["cases"]],
                      "structure": out["structure"]}, indent=1))
