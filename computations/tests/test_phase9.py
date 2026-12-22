"""Phase 9 regression tests (exact arithmetic, small cases)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
from phase9_counterexample_check import mul, rref, rank, in_span, ideal_gen, ann_left
from phase9_invariance_audit import props

P, K, C = 3, 3, 2   # p=3, k=3, c=-1
N_ = 2 * K
H = pow(2, -1, P)
E = [0] * N_; F = [0] * N_
E[0] = H; E[K] = H; F[0] = H; F[K] = (-H) % P

# Counterexample found by exhaustive search (phase9_counterexample_check.json)
NCE = [[1, 0, 0, 1, 1, 0], [0, 1, 0, 0, 1, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1]]
G_UNIT = [1, 0, 0, 0, 1, 0]          # g = 1 + z u


def test_counterexample_is_left_ideal():
    for r in NCE:
        for i in range(2):
            for t in range(K):
                b = [0] * N_; b[i * K + t] = 1
                assert in_span(NCE, mul(b, r, P, K, C), P, N_)


def test_counterexample_dual_containing_and_nonsplit():
    A = ann_left(NCE, P, K, C)
    assert len(A) == N_ - len(NCE)
    assert all(in_span(NCE, a, P, N_) for a in A)            # A(N) subset N
    assert not all(in_span(NCE, mul(x, E, P, K, C), P, N_) for x in NCE)  # N e not in N


def test_unit_multiple_is_split():
    Ng = rref([mul(r, G_UNIT, P, K, C) for r in NCE], P, N_)
    assert props(Ng, P, K, C, E, F)["split"]
    assert props(Ng, P, K, C, E, F)["dual"]


def test_delta_changes_under_unit():
    base = props(NCE, P, K, C, E, F)
    assert base["delta"] == 1 and not base["split"]
    Ng = rref([mul(r, G_UNIT, P, K, C) for r in NCE], P, N_)
    assert props(Ng, P, K, C, E, F)["delta"] == 0


def test_k2_no_dual_containing_nonsplit():
    # k=2, p=3, m=1: exhaustive census (phase9_counterexample_check) finds none.
    from phase9_counterexample_check import run
    res = run(3, 2, 2)
    assert all(r["split"] for r in res)
