"""Regression tests for the outer-twist results (session 3). Fast cases only."""
import os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
import outer_twist_reduction as otr
import outer_twist_audit_and_codes as aud
import outer_twist_form as frm
from matrix_ring import CoefRing, SkewQuotient
from fp_linalg import rank_mod_p

P_MAT = otr.P_MAT


def test_theorem_O1_small_case():
    p, k, n, c = 3, 2, 2, 2
    rng = np.random.default_rng(7)
    res = otr.run_case(p, k, n, c, rng, n_pairs=10)
    assert res["T1_theta_pow_n_is_id"] and res["T2_x_relation_and_theta_n_fixes_coef"]
    assert res["T3_bijective"] and res["T4_multiplicative_random"] and res["T5_phi_one_is_identity"]


def test_negative_control_fails():
    p, k, n, c = 3, 2, 2, 2
    C = CoefRing(p, k, m=3, P=P_MAT, c=c); S = SkewQuotient(C, n=n, twist=True)
    R = otr.ChainSkewRing(p, k, n, c)
    def phi_bad(f):
        out = np.zeros((3, 3, n, k), dtype=np.int64)
        for i in range(n):
            for r in range(3):
                for c2 in range(3):
                    out[r, c2, i] = f[i][:, r, c2] % p
        return out
    rng = np.random.default_rng(3)
    fails = 0
    for _ in range(10):
        f, g = S.random(rng), S.random(rng)
        if not np.array_equal(phi_bad(S.mul(f, g)), otr.phi_mul(R, phi_bad(f), phi_bad(g)) % p):
            fails += 1
    assert fails > 0


def test_structure_idempotents_and_peirce():
    s = aud.audit_structure(3, 2, 2)
    assert s["idempotents_ok"] and s["twisted_commutation_rule_ok"] and not s["commutative"]
    assert s["peirce_dims"] == {"eRe": 1, "eRf": 1, "fRe": 1, "fRf": 1}


def test_left_ideal_counts_small():
    _, subs_skew, _ = aud.enumerate_submodules(3, 2, 2, 1)
    _, subs_untw, _ = aud.enumerate_submodules(3, 2, 1, 1)
    assert len(subs_skew) == 13 and len(subs_untw) == 9
    _, subs_k1, _ = aud.enumerate_submodules(3, 1, 2, 1)
    assert len(subs_k1) == 4


def test_anti_automorphism_exists_and_form_symmetric():
    r = frm.run(3, 2, 2)
    assert r["n_antiautomorphisms_diagonal"] > 0
    assert r["gram_symmetric"] and r["eps_sigma_invariant"]
    assert r["gram_rank_R"] < 4  # the form is degenerate on R (dim 4)


def test_socle_form_nondegenerate_and_symmetric():
    import outer_twist_quantum as q
    from outer_twist_reduction import ChainSkewRing
    for p, k, c in [(3, 2, 2), (5, 2, 4)]:
        R = ChainSkewRing(p, k, 2, c)
        sg, betas = q.find_sigma(R, p, k)
        assert sg is not None
        B = aud.basis_R(R)
        G = np.array([[int(R.mul(x, sg(y))[0, k - 1]) % p for y in B] for x in B], dtype=np.int64)
        assert np.array_equal(G, G.T)
        assert rank_mod_p(G, p) == 2 * k


def test_quantum_small_case_and_twist_invariance_m1():
    import outer_twist_quantum as q
    r_sk = q.run(3, 2, 1, 2, seed=0)
    r_un = q.run(3, 2, 1, 1, seed=0)
    assert r_sk["congruent_to_I"] and r_un["congruent_to_I"]
    assert r_sk["quantum_parameters_count"] == r_un["quantum_parameters_count"] == {"[[4,2,1]]_3": 2}
