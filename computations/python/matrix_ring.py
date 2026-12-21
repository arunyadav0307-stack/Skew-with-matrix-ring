"""Exact arithmetic for M_m(A_k) with A_k = F_p[u]/(u^k) and for skew polynomial
quotients S[x; Theta]/(x^n - lam).

Element conventions
-------------------
* A coefficient-ring element of S = M_m(A_k) is an int64 numpy array of shape (k, m, m):
  entry [t] is the matrix coefficient of u^t.  (m = 1 gives A_k itself.)
* A skew element of S[x;Theta]/(x^n - lam) is an array of shape (n, k, m, m):
  entry [i] is the coefficient a_i of x^i.

Automorphism convention (Theta(X) = P X P^{-1} * c^t on the u^t-coefficient)
-----------------------------------------------------------------------------
Theta acts on coefficients; with P = None it is the identity on M_m, and with
c != 1 it is the outer automorphism u -> c*u of A_k (entrywise).  Skew
multiplication follows x a = Theta(a) x  (Jitman-Ling-Udomkavanich convention).
"""
import numpy as np


class CoefRing:
    """S = M_m(A_k) over F_p, optionally twisted by Theta = (u -> c u) o Ad(P)."""

    def __init__(self, p, k, m=3, P=None, c=1):
        self.p, self.k, self.m, self.c = p, k, m, c % p
        self.P = None if P is None else np.array(P, dtype=np.int64) % p
        if self.P is not None:
            # P is assumed to be an involution here (P^2 = I) so P^{-1} = P
            self.Pinv = self.P.copy()
        self.shape = (k, m, m)
        self.size = k * m * m

    # --- basic ops -------------------------------------------------------
    def zero(self):
        return np.zeros(self.shape, dtype=np.int64)

    def one(self):
        z = self.zero()
        z[0] = np.eye(self.m, dtype=np.int64)
        return z

    def const_matrix(self, M):
        z = self.zero()
        z[0] = np.array(M, dtype=np.int64) % self.p
        return z

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def neg(self, a):
        return (-a) % self.p

    def mul(self, a, b):
        p, k = self.p, self.k
        res = np.zeros(self.shape, dtype=np.int64)
        for i in range(k):
            for j in range(k - i):
                res[i + j] = (res[i + j] + a[i] @ b[j]) % p
        return res

    def theta(self, a):
        """Apply the coefficient automorphism Theta."""
        out = np.zeros(self.shape, dtype=np.int64)
        for t in range(self.k):
            X = a[t]
            if self.P is not None:
                X = self.P @ X @ self.Pinv
            out[t] = (pow(self.c, t, self.p) * X) % self.p
        return out % self.p

    def equal(self, a, b):
        return np.array_equal(a % self.p, b % self.p)

    # --- F_p-structure --------------------------------------------------
    def basis(self):
        """Standard F_p-basis of S: unit matrix E_{rc} times u^t."""
        B = []
        for t in range(self.k):
            for r in range(self.m):
                for c_ in range(self.m):
                    e = self.zero()
                    e[t, r, c_] = 1
                    B.append(e)
        return B

    def vec(self, a):
        return np.array(a, dtype=np.int64).reshape(-1) % self.p

    def from_vec(self, v):
        return np.array(v, dtype=np.int64).reshape(self.shape) % self.p

    def random(self, rng):
        return rng.integers(0, self.p, size=self.shape, dtype=np.int64)

    def is_unit_scalar_free(self):
        return True


class SkewQuotient:
    """Ring S[x;Theta]/(x^n - lam) with lam central, or the ordinary S[z]/(z^n - lam)
    when twist=False (Theta replaced by identity)."""

    def __init__(self, coef, n, lam=None, twist=True):
        self.coef = coef
        self.n = n
        self.twist = twist
        self.lam = coef.one() if lam is None else lam

    def zero(self):
        return np.zeros((self.n,) + self.coef.shape, dtype=np.int64)

    def one(self):
        z = self.zero()
        z[0] = self.coef.one()
        return z

    def monomial(self, i, s=None):
        z = self.zero()
        z[i] = self.coef.one() if s is None else s
        return z

    def theta_pow(self, a, i):
        if not self.twist:
            return a
        for _ in range(i):
            a = self.coef.theta(a)
        return a

    def add(self, f, g):
        return (f + g) % self.coef.p

    def sub(self, f, g):
        return (f - g) % self.coef.p

    def mul(self, f, g):
        C = self.coef
        res = self.zero()
        for i in range(self.n):
            if not f[i].any():
                continue
            for j in range(self.n):
                if not g[j].any():
                    continue
                term = C.mul(f[i], self.theta_pow(g[j], i))
                e = i + j
                if e >= self.n:
                    term = C.mul(self.lam, term)  # lam central, x^n = lam
                    e -= self.n
                res[e] = (res[e] + term) % C.p
        return res

    def left_scalar(self, s, f):
        """s * f, coefficientwise left multiplication by s in S."""
        out = self.zero()
        for i in range(self.n):
            out[i] = self.coef.mul(s, f[i])
        return out

    def equal(self, f, g):
        return np.array_equal(f % self.coef.p, g % self.coef.p)

    def vec(self, f):
        return np.array(f, dtype=np.int64).reshape(-1) % self.coef.p

    def from_vec(self, v):
        return np.array(v, dtype=np.int64).reshape((self.n,) + self.coef.shape) % self.coef.p

    def random(self, rng):
        return rng.integers(0, self.coef.p, size=(self.n,) + self.coef.shape, dtype=np.int64)


def free_skew_mul(coef, f, g):
    """Multiply two skew polynomials WITHOUT reducing x^N (lists of coefficient arrays).

    f = [f_0, f_1, ...] meaning sum f_i x^i ; rule (a x^i)(b x^j) = a Theta^i(b) x^{i+j}.
    """
    res = [coef.zero() for _ in range(len(f) + len(g) - 1)]
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            tb = b
            for _ in range(i):
                tb = coef.theta(tb)
            res[i + j] = (res[i + j] + coef.mul(a, tb)) % coef.p
    return res
