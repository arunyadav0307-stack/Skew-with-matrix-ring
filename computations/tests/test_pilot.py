"""Unit tests for the exact-arithmetic layer.  Run:  python -m pytest computations/tests -q
(or: python computations/tests/test_pilot.py)."""
import os, sys
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'python')
sys.path.insert(0, ROOT)
from fp_linalg import rref_mod_p, rank_mod_p, nullspace_mod_p
from matrix_ring import CoefRing, SkewQuotient, free_skew_mul

P_MAT = [[1, 0, 0], [0, -1, 0], [0, 0, 1]]


def test_rank_and_nullspace():
    M = np.array([[1, 2, 0], [2, 4, 0], [0, 0, 1]])
    assert rank_mod_p(M, 3) == 2
    N = nullspace_mod_p(M, 3)
    assert N.shape[0] == 1
    assert np.all((M @ N.T) % 3 == 0)


def test_Ak_multiplication_truncates():
    A = CoefRing(3, 2, m=1)
    u = A.zero(); u[1] = 1
    assert A.equal(A.mul(u, u), A.zero())  # u^2 = 0


def test_theta_is_automorphism_and_involution():
    rng = np.random.default_rng(0)
    C = CoefRing(5, 2, m=3, P=P_MAT)
    for _ in range(5):
        a, b = C.random(rng), C.random(rng)
        assert C.equal(C.theta(C.mul(a, b)), C.mul(C.theta(a), C.theta(b)))
        assert C.equal(C.theta(C.theta(a)), a)


def test_skew_quotient_associative_and_x_power():
    rng = np.random.default_rng(1)
    C = CoefRing(3, 1, m=3, P=P_MAT)
    Q = SkewQuotient(C, 4)
    f, g, h = Q.random(rng), Q.random(rng), Q.random(rng)
    assert Q.equal(Q.mul(Q.mul(f, g), h), Q.mul(f, Q.mul(g, h)))
    x = Q.monomial(1)
    x4 = Q.one()
    for _ in range(4):
        x4 = Q.mul(x4, x)
    assert Q.equal(x4, Q.one())  # x^n = lambda = 1


def test_free_ring_centrality_detects_noncentral_lambda():
    rng = np.random.default_rng(2)
    C = CoefRing(3, 1, m=3, P=P_MAT)
    Pm = C.const_matrix(P_MAT)
    xnP = [C.neg(Pm), C.zero(), C.one()]  # x^2 - P
    found = False
    for _ in range(20):
        af = [C.random(rng), C.random(rng)]
        l = free_skew_mul(C, xnP, af); r = free_skew_mul(C, af, xnP)
        L = max(len(l), len(r)); l += [C.zero()] * (L - len(l)); r += [C.zero()] * (L - len(r))
        found |= not all(C.equal(a, b) for a, b in zip(l, r))
    assert found


if __name__ == '__main__':
    for name, fn in list(globals().items()):
        if name.startswith('test_'):
            fn(); print('ok', name)
