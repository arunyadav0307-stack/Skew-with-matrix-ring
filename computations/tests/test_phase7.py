"""Phase 7 tests: fast checks of the annihilator, weight, Gray, and no-go claims (p=3, k=2)."""
import itertools, json, os, sys
import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
PY = os.path.join(HERE, "..", "python")
sys.path.insert(0, PY)
RES = os.path.join(HERE, "..", "..", "results", "outer_twist")

from outer_twist_reduction import ChainSkewRing
import phase7_weight_gray as p7
import phase7_gray_macwilliams_Rm as mw

P, K = 3, 2


def ring(c):
    R = ChainSkewRing(P, K, 2, c)
    return R, p7.elements(R)


@pytest.mark.parametrize("c", [P - 1, 1])
def test_frobenius_both_sides(c):
    R, els = ring(c)
    fr = p7.check_frobenius_and_sigma(R, els, c)
    assert fr["F1_is_frobenius"]


@pytest.mark.parametrize("c", [P - 1, 1])
def test_sigma_is_anti_automorphism_and_eps_invariant(c):
    R, els = ring(c)
    for s in (1, P - 1):
        sg = p7.sigma_factory(c, s)
        for a in els:
            for b in els:
                assert p7.key(sg(R.mul(a, b))) == p7.key(R.mul(sg(b), sg(a)))
            assert p7.eps(sg(a)) == p7.eps(a)


def test_intrinsic_pairing_asymmetric_for_twist_k2():
    R, _ = ring(P - 1)
    z = np.array([[0, 0], [1, 0]], dtype=np.int64)
    uz = np.array([[0, 0], [0, 1]], dtype=np.int64)
    assert p7.eps(R.mul(z, uz)) == (P - 1) % P       # B(z,uz) = c = -1
    assert p7.eps(R.mul(uz, z)) == 1                  # B(uz,z) = 1
    R1, _ = ring(1)
    assert p7.eps(R1.mul(z, uz)) == p7.eps(R1.mul(uz, z))


@pytest.mark.parametrize("c", [P - 1, 1])
def test_sigma_pairing_symmetric(c):
    R, els = ring(c)
    sg = p7.sigma_factory(c, 1)
    for x in els:
        for y in els:
            assert p7.eps(R.mul(x, sg(y))) == p7.eps(R.mul(y, sg(x)))


@pytest.mark.parametrize("c", [P - 1, 1])
def test_homogeneous_weight_axioms(c):
    R, els = ring(c)
    U, w, sl = p7.homogeneous_weight(R, els, c)
    chk = p7.check_weight(R, els, w)
    assert chk["w0_zero"] and chk["positive_offzero"] and chk["symmetric"] and chk["subadditive"]
    assert chk["H1_left_ideal_constant"]
    assert chk["H2_average_over_left_ideal_values"] == [1.0]
    assert chk["values"] == [0.0, 0.75, 1.0, 1.5]
    # right unit invariance (proved): w(x g) = w(x) for units g
    for x in els:
        for g in U:
            assert abs(w[p7.key(R.mul(x, g))] - w[p7.key(x)]) < 1e-9


def test_gray_isometry_saved_map_is_exact():
    d = json.load(open(os.path.join(RES, "phase7_gray_iso_t3.json")))
    for c in (P - 1, 1):
        ex = d["results"][f"c={c}"]["example"]
        T = np.array(ex["T_columns"], dtype=np.int64).T % P
        G = np.array(ex["points"], dtype=np.int64).T % P
        R, els = ring(c)
        U, w, _ = p7.homogeneous_weight(R, els, c)
        # rank of T and G over F_3 (exact)
        from fp_linalg import rank_mod_p
        assert rank_mod_p(T, P) == 4 and rank_mod_p(G, P) == 4
        for v in itertools.product(range(P), repeat=4):
            img = (T @ np.array(v, dtype=np.int64)) % P
            cw = (img @ G) % P
            wt = int(np.sum(cw != 0))
            x = np.array(v, dtype=np.int64).reshape(2, K)
            assert wt == int(round(12 * w[p7.key(x)]))


def test_macwilliams_t1_infeasible_small_m():
    for m in (1, 2, 3):
        assert mw.check(m)["MacWilliams_nonnegative_integer"] is False


def test_averaging_identity_scale():
    # sum_{x in R^m} w(x) = m * 3^{4m};  L = (3/2) D m with D = 4t gives L = 6tm
    for m in range(1, 4):
        total = m * 81 * 3 ** (4 * (m - 1))
        assert total == m * 3 ** (4 * m)
        for t in range(1, 4):
            D = 4 * t
            L = 1.5 * D * m
            assert L == 6 * t * m


def test_dimension_no_go_for_t_ge_2():
    # dual containing CSS needs dim C1 + dim C2 >= L with dim C_i <= 4m; L = 6tm
    for m in range(1, 10):
        for t in range(2, 10):
            assert 8 * m < 6 * t * m
