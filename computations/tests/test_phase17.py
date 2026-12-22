"""Phase 17 tests.

Fast recomputation of the core Phase 17 facts (independent of the saved JSON), plus
consistency checks of the saved result files in results/outer_twist/phase17_*.json.
Run:  python -m pytest computations/tests/test_phase17.py -q
"""
import json
import os
import random
import sys

import pytest

HERE = os.path.dirname(__file__)
PY = os.path.abspath(os.path.join(HERE, '..', 'python'))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, PY)

import phase17_gray_model as gm  # noqa: E402
import phase17_theorem15_check as t15  # noqa: E402
import phase17_outer_twist as ot  # noqa: E402

RES = os.path.join(ROOT, 'results', 'outer_twist')


def _load(name):
    with open(os.path.join(RES, name)) as f:
        return json.load(f)


# ---------- F_27 and the cyclic algebra ----------
def test_f27_is_field_and_frobenius_order_three():
    gm._check_field()
    assert gm.f27_pow(gm.W, 27) == gm.W
    for a in gm.F27_ELEMS:
        assert gm.sigma(gm.sigma(gm.sigma(a))) == a


@pytest.mark.parametrize('k', [2, 3])
def test_psi_is_isomorphism_to_M3(k):
    S = gm.SK(k)
    cols = []
    for i in range(S.dim):
        v = [0] * S.dim
        v[i] = 1
        cols.append(list(S.psi_flat(tuple(v))))
    basis, _ = gm.rref_mod3(cols, 9 * k)
    assert len(basis) == S.dim  # bijective onto M_3(F_3[u]/u^k)


@pytest.mark.parametrize('k', [2, 3])
def test_psi_multiplicative_random(k):
    S = gm.SK(k)
    rng = random.Random(7 + k)
    from phase17_gray_verify import B_matmul
    for _ in range(200):
        x = tuple(rng.randrange(3) for _ in range(S.dim))
        y = tuple(rng.randrange(3) for _ in range(S.dim))
        lhs = S.psi(S.mul(x, y))
        rhs = B_matmul(S.psi(x), S.psi(y), k)
        assert lhs == rhs


# ---------- Gray maps ----------
@pytest.mark.parametrize('k', [2, 3])
def test_gray_maps_bijective_F3_linear(k):
    for which in ('theta', 'phi'):
        M = gm.gray_F3_matrix(k, which)
        basis, _ = gm.rref_mod3([list(r) for r in M], len(M[0]))
        assert len(basis) == 9 * k, (k, which)


def test_joshi_phi2_formula_on_basis_vectors():
    # phi2 on d_6 = 1 must give the first coordinate (d6)
    d = [gm.ZERO] * 6
    d[5] = gm.ONE
    assert gm.phi2_gray(d)[0] == gm.ONE
    d = [gm.ZERO] * 6
    d[4] = gm.ONE  # d5: appears in coordinate 2 (d5 + d4)
    assert gm.phi2_gray(d)[1] == gm.ONE


def test_theta_formula_k2_structure():
    d = [gm.ZERO] * 6
    d[0] = gm.ONE  # d1
    out = gm.theta_gray(d, 2)
    # theta = (d6, d5+d6, d4+d6, d3+d6, d2+d6, d1+...+d6)
    assert out[5] == gm.ONE and all(out[i] == gm.ZERO for i in range(5))


# ---------- Morita lemma (left ideals <-> B-submodules) ----------
def test_B_submodule_count_k2():
    subs, _ = t15.B_submodules(2)
    assert len(subs) == 445


# ---------- Theorem 15 at n = 1, k = 2, exhaustive ----------
def test_theorem15_k2_n1_exhaustive_left_and_right():
    S = gm.SK(2)
    G = gm.gray_F3_matrix(2, 'phi')
    subs, dim = t15.B_submodules(2)
    fails = {'left': 0, 'right': 0}
    fam_left = {}
    for N in subs:
        Nb = [list(v) for v in N]
        L = t15.span_basis(t15.left_ideal_basis(S, Nb, 2), S.dim)
        R = t15.span_basis(t15.right_ideal_basis(S, Nb, 2), S.dim)
        fam_left[tuple(L)] = True
        for side, C in (('left', L), ('right', R)):
            r = t15.check_T15(S, G, C, S.dim)
            if not r['T15_equal']:
                fails[side] += 1
    assert len(fam_left) > 0
    # Recorded result (see phase17_theorem15_n1.json): T15 fails for some ideals
    rec = _load('phase17_theorem15_n1.json')
    assert rec['k2_left_T15_tally']['total'] == len(subs)
    assert fails['left'] == sum(
        v for key, v in rec['k2_left_T15_tally']['key=(T15_equal, phiC_F27_linear, Cperp_subset_C)'].items()
        if key.startswith('(False'))


def test_pointwise_claim_has_counterexample_k2():
    """The per-pair claim 'ab = 0 => <phi(a),phi(b)>_R = 0' is tested on random pairs."""
    S = gm.SK(2)
    G = gm.gray_F3_matrix(2, 'phi')
    res = t15.pointwise_test(S, G, random.Random(99), 600)
    rec = _load('phase17_theorem15_n1.json')
    assert res['pairs_tested'] > 0
    assert (res['fails'] > 0) == (rec['k2_pointwise']['fails'] > 0)


# ---------- Outer twist ----------
def test_outer_twist_is_involutive_automorphism():
    for k in (2, 3):
        S = gm.SK(k)
        rng = random.Random(3)
        for c in (1, -1):
            for _ in range(50):
                x = tuple(rng.randrange(3) for _ in range(S.dim))
                y = tuple(rng.randrange(3) for _ in range(S.dim))
                assert gm.theta_twist(S, c, gm.theta_twist(S, c, x)) == x
                assert gm.theta_twist(S, c, S.mul(x, y)) == S.mul(gm.theta_twist(S, c, x), gm.theta_twist(S, c, y))


def test_outer_twist_not_gray_isometry_smallest_counterexample():
    k = 2
    S = gm.SK(k)
    N = 3 * k
    G = gm.gray_F3_matrix(k, 'phi')
    Ginv = ot.gray_inverse_matrix(G)
    for c in (1, -1):
        T = ot.theta_matrix(S, c)
        Tg = ot.mat_mul(ot.mat_mul(G, T), Ginv)
        # unit symbol vector y = (0,0,1 in symbol 0)
        y = [0] * (3 * N)
        y[2] = 1
        wy = ot.wt_symbols(tuple(y), N)
        wz = ot.wt_symbols(tuple(gm.apply_F3(Tg, tuple(y))), N)
        assert (wy, wz) != (None, None)
        assert wy == 1 and wz == 3, (c, wy, wz)
    # identity control is an isometry on the same vector
    I = ot.theta_matrix(S, None)
    Ig = ot.mat_mul(ot.mat_mul(G, I), Ginv)
    assert ot.wt_symbols(tuple(gm.apply_F3(Ig, tuple(y))), N) == 1


def test_saved_outer_twist_json_consistent():
    rec = _load('phase17_outer_twist.json')
    for k in ('k2', 'k3'):
        ex = rec[k]['O1_exact_weight_le2']
        assert ex['identity']['isometry_on_weight_le_2'] is True
        assert ex['c=+1 (Ad P)']['isometry_on_weight_le_2'] is False
        assert ex['c=-1 (Ad P o tau_-1)']['isometry_on_weight_le_2'] is False
        assert rec[k]['O1_monomial_structure']['identity']['F27_monomial'] is True


def test_saved_gray_verify_json_consistent():
    rec = _load('phase17_gray_verify.json')
    for k in ('k2', 'k3'):
        r = rec[k]
        assert r['G1_psi_bijective'] and r['G3_theta_bijective'] and r['G3_phi_bijective']
        assert r['G2_psi_multiplicative_fails'] == 0
        assert r['assoc_fails'] == 0
        assert r['G6_c+1_multiplicative_fails'] == 0 and r['G6_c-1_multiplicative_fails'] == 0


def test_theorem15_witness_recheck():
    """Recompute the recorded counterexample (k=2, n=1) from scratch and check it."""
    rec = _load('phase17_theorem15_witness.json')
    w = rec['witness_search_phi2']['smallest_by_nonzero_d_blocks']
    assert w is not None
    S = gm.SK(2)
    a = tuple(x for blk in w['a_d_coords'] for x in blk)
    b = tuple(x for blk in w['b_d_coords'] for x in blk)
    # a*b = 0 via matrices Psi(a) Psi(b) (independent of the d-coordinate product)
    from phase17_gray_verify import B_matmul
    M = B_matmul(S.psi(a), S.psi(b), 2)
    assert all(not any(M[r][c]) for r in range(3) for c in range(3))
    # b lies in the right annihilator of a, so C = S a (left ideal) has b in C^perp
    assert S.mul(a, b) == tuple([0] * 18)
    G = gm.gray_F3_matrix(2, 'phi')
    pa = gm.apply_F3(G, a)
    pb = gm.apply_F3(G, b)
    val = gm.f27_pair_reversed([tuple(pa[3 * i:3 * i + 3]) for i in range(6)],
                               [tuple(pb[3 * i:3 * i + 3]) for i in range(6)])
    assert val != gm.ZERO
    assert list(val) == w['pairing_value_F27']


def test_no_witness_with_single_nonzero_block_k2():
    """Exhaustive over a with one nonzero F_27 d-block: every b in ann(a) pairs to zero."""
    S = gm.SK(2)
    G = gm.gray_F3_matrix(2, 'phi')
    for i in range(6):
        for al in gm.F27_ELEMS[1:]:
            v = [0] * 18
            v[3 * i:3 * i + 3] = list(al)
            a = tuple(v)
            ann = t15.right_annihilator(S, [a])
            pa = gm.apply_F3(G, a)
            for w_ in ann:
                pb = gm.apply_F3(G, w_)
                val = gm.f27_pair_reversed([tuple(pa[3 * j:3 * j + 3]) for j in range(6)],
                                           [tuple(pb[3 * j:3 * j + 3]) for j in range(6)])
                assert val == gm.ZERO
