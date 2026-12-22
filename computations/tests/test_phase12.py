"""Phase 12 regression tests."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
import numpy as np
import phase12_compare as pc
from phase12_split_compare import split_flag


def test_gram_identical_for_both_twists_and_is_permutation():
    # Proof-consistent: B(u^t z^i, u^t' z^i') = s^{i'} c^{(i+i') t'} [t+t'=k-1, i+i' even]; with c^2=1, s=1 this is c-free.
    for (p, k) in [(3, 2), (3, 3), (5, 2), (5, 3), (3, 4)]:
        Gp = pc.gram(p, k, 1, 1); Gm = pc.gram(p, k, 1, p - 1)
        assert np.array_equal(Gp, Gm)
        assert (Gp.sum(axis=0) == 1).all() and (Gp.sum(axis=1) == 1).all()


def test_c_plus_ideals_all_split_and_match_c_minus_split_part():
    p, k = 3, 4
    idp, _, _ = pc.ideals(p, k, 1, 1)
    idm, _, _ = pc.ideals(p, k, 1, p - 1)
    assert all(split_flag(I["N"], p, k, 1) for I in idp)
    from fp_linalg import rref_mod_p
    def norm(N):
        R_, piv = rref_mod_p(np.array(N, dtype=np.int64) % p, p)
        return tuple(map(tuple, R_[:len(piv)].tolist()))
    sp = {norm(I["N"]) for I in idp}
    sm = {norm(I["N"]) for I in idm if split_flag(I["N"], p, k, p - 1)}
    assert sp == sm            # split part identical as subsets
    assert len(idm) - len(sm) == 4   # four nonsplit sigma-dual ideals (computed)


def test_m2_sigma_dual_all_split_small():
    p, k, m = 3, 2, 2
    idm, _, _ = pc.ideals(p, k, m, p - 1)
    from phase9_structure import Setup
    S = Setup(p, k, p - 1, m)
    assert len(idm) == 35
    assert all(all(S.in_span([np.array(r) for r in I["N"]], S.rmul(np.array(r), S.e)) for r in I["N"]) for I in idm)
