"""Phase 10 regression tests (exact arithmetic)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
import numpy as np
from phase10_units import full_units
from phase10_sigma_audit import run as sigma_run
from phase9_counterexample_check import mul, rref, in_span
from phase9_invariance_audit import submodules, props
from fp_linalg import nullspace_mod_p


def test_full_unit_group_orders():
    # |R^x| = |J| * |(R/J)^x| = p^{2k-2} * (p-1)^2 with R/J = F_p x F_p
    assert len(full_units(3, 2)) == 36
    assert len(full_units(3, 3)) == 324
    assert len(full_units(5, 2)) == 400


def test_sigma_gram_is_permutation_involution():
    for (p, k, c) in [(3, 2, 2), (3, 3, 2), (5, 3, 4)]:
        r = sigma_run(p, k, c, 1)
        G = np.array(r["gram_standard_basis"])
        assert r["sigma_involution"] and r["sigma_anti_automorphism"] and r["eps_sigma_invariant"]
        assert (G @ G == np.eye(2 * k, dtype=int)).all()          # involution
        assert (G.sum(axis=0) == 1).all() and (G.sum(axis=1) == 1).all()  # permutation matrix


def test_s_minus_one_not_euclidean_for_k3():
    # s=-1 gives a non-square determinant at (p,k)=(3,3): not congruent to I, so not Euclidean
    r = sigma_run(3, 3, 1, 2)
    assert r["det_mod_p"] == 2 and not r["is_square_det"]


def test_sigma_dual_identity_CSS():
    # For a sigma-dual-containing N: C2 = Pi N has C2^{perp E} = N^{B_sigma}, and N^{B} subset N.
    p, k, c = 3, 2, 2
    n = 2 * k; h = pow(2, -1, p)
    e = [0] * n; f = [0] * n; e[0] = h; e[k] = h; f[0] = h; f[k] = (-h) % p
    G1 = np.array(sigma_run(p, k, c, 1)["gram_standard_basis"], dtype=np.int64) % p
    found = 0
    for N in submodules(p, k, c):
        rows = [[int(x) for x in r] for r in N]
        M = np.array([[sum(r[i] * G1[i, j] for i in range(n)) % p for j in range(n)] for r in rows], dtype=np.int64)
        Nb = np.array(nullspace_mod_p(M, p, n), dtype=np.int64).reshape(-1, n) % p
        if all(in_span(rows, [int(x) for x in y], p, n) for y in Nb):
            found += 1
            # Pi N and its Euclidean dual equal N^B
            Pi = G1
            C2 = [[int(x) for x in ((np.array(r) @ Pi) % p)] for r in rows]
            M2 = np.array(C2, dtype=np.int64)
            ns = np.array(nullspace_mod_p(M2, p, n), dtype=np.int64).reshape(-1, n) % p
            assert len(ns) == len(Nb)
            for y in ns:
                assert all(in_span([[int(x) for x in q] for q in Nb], [int(x) for x in y], p, n) for _ in [0])
                assert in_span([[int(x) for x in q] for q in Nb], [int(x) for x in y], p, n)
    assert found == 3


def test_classification_small_case():
    # p=3, k=2, c=-1: 11 nontrivial ideals fall into 7 unit orbits = (k+1)^2 - 2
    import phase10_classification as pc
    r = pc.run(3, 2)
    assert r["unit_orbits"] == 7 and r["every_orbit_contains_split"] and r["module_invariant_constant_on_orbits"]
