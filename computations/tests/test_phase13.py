"""Phase 13 regression tests. Independent of phase9/10/11/12 code except phase11_frames (frame sampler, checked here)."""
import os, sys, itertools, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
import numpy as np
import phase13_ring_independent as RI
import phase13_isotropic as ISO
import phase11_frames as pf
from phase13_orbit_check import D_of


def perm_expected(p, k, m):
    """Expected Gram of the sigma-form: B((i,t),(i',t')) = [i==i'][t+t'==k-1] per block (c-independent)."""
    n1 = 2 * k
    G1 = np.zeros((n1, n1), dtype=np.int64)
    for i in range(2):
        for t in range(k):
            for i2 in range(2):
                for t2 in range(k):
                    if i == i2 and t + t2 == k - 1:
                        G1[i * k + t, i2 * k + t2] = 1
    return np.kron(np.eye(m, dtype=np.int64), G1)


def test_gram_matches_hand_derivation_for_both_twists():
    for (p, k) in [(3, 2), (3, 3), (5, 2), (3, 4)]:
        for c in (1, p - 1):
            R = RI.Ring(p, k, c, 1)
            assert R.check_antiautomorphism(trials=200)
            assert np.array_equal(R.gram(), perm_expected(p, k, 1))


def test_frames_exist_since_det_is_square():
    # det of the permutation Gram is +1 for all (p,k,m): pairs (t,k-1-t) give floor(k/2) transpositions per block
    for (p, k, m) in [(3, 2, 1), (3, 3, 1), (5, 3, 1), (3, 4, 1), (3, 2, 2), (5, 4, 1)]:
        import sympy_free_det as sd
        G = perm_expected(p, k, m)
        assert sd.det_int(G) == 1          # +1 is a square mod p, so G is isometric to the identity form


def test_split_convention_free_and_counts_3_4_1():
    p, k = 3, 4
    Rm = RI.Ring(p, k, p - 1, 1); Rp = RI.Ring(p, k, 1, 1)
    Gm = Rm.gram(); Gp = Rp.gram()
    assert np.array_equal(Gm, Gp)
    Im, _ = RI.all_left_ideals(Rm)
    Ip, _ = RI.all_left_ideals(Rp)
    dm = []; dp = []
    for N in Im:
        if len(N) in (0, Rm.n): continue
        NB = RI.dual_B(N, Gm, p, Rm.n)
        if all(RI.in_span(v, N, p) for v in NB): dm.append(N)
    for N in Ip:
        if len(N) in (0, Rp.n): continue
        NB = RI.dual_B(N, Gp, p, Rp.n)
        if all(RI.in_span(v, N, p) for v in NB): dp.append(N)
    assert len(dm) == 12 and len(dp) == 8
    nonsplit_m = [N for N in dm if not RI.is_split(Rm, N)]
    assert len(nonsplit_m) == 4 and all(len(N) == 6 for N in nonsplit_m)
    assert set(dp) <= set(dm)                     # c=+1 dual-containing ideals are c=-1 ones too
    assert all(RI.is_split(Rp, N) for N in dp)     # c=+1 all split
    assert not (set(nonsplit_m) & set(dp))         # extra ideals are not c=+1 ideals


def test_witt_orbit_identity_exhaustive_n4():
    """For n=4 (p=3), all 1152 frames give exactly the family of isotropic subspaces of dimension n - dim N."""
    p, n = 3, 4
    Rp = RI.Ring(p, 2, 1, 1)
    G = Rp.gram()
    I, _ = RI.all_left_ideals(Rp)
    fam = ISO.isotropic_subspaces(p, n)
    frames = pf.all_frames_n4(G, p, n)
    assert len(frames) == 1152                     # |O_4^+(3)|
    dual = []
    for N in I:
        if len(N) in (0, n): continue
        NB = RI.dual_B(N, G, p, n)
        if all(RI.in_span(v, N, p) for v in NB):
            dual.append((N, NB))
    assert dual
    for N, NB in dual:
        r = n - len(N)
        Dset = {D_of(NB, M, p) for M in frames}
        assert Dset == fam[r]


def test_monomial_canonical_form_invariance_and_separation():
    rng = random.Random(3)
    p, n = 5, 4
    fam = ISO.isotropic_subspaces(p, n)[1]          # lines (dim 1): classes are {d=1} and {d=2}
    for D in list(fam)[:10]:
        A = np.array(D, dtype=np.int64)
        # random monomial transform: permute columns, scale columns, GL_1 scalar
        perm = list(range(n)); rng.shuffle(perm)
        sc = [rng.choice([1, 2, 3, 4]) for _ in range(n)]
        B = (A[:, perm] * np.array(sc)) % p
        B = (B * rng.choice([1, 2, 3, 4])) % p
        assert ISO.canon_monomial(list(D), p, n) == ISO.canon_monomial([list(map(int, r)) for r in B], p, n)
    keys = {}
    for D in fam:
        keys.setdefault(ISO.canon_monomial(list(D), p, n), set()).add(ISO.dist_CSS(list(D), p, n))
    assert len(keys) == 2 and all(len(v) == 1 for v in keys.values())   # two classes, each with one distance


def test_exact_dmax_tables_match_known_codes():
    # [[4,2,2]]_5 (r=1, n=4), [[6,2,2]]_3 (r=2, n=6), [[8,4,2]]_3 (r=2, n=8) are attained; d>=3 not found in these families
    assert max(ISO.dist_CSS(list(D), 5, 4) for D in ISO.isotropic_subspaces(5, 4)[1]) == 2
    assert max(ISO.dist_CSS(list(D), 3, 6) for D in ISO.isotropic_subspaces(3, 6)[2]) == 2
    fam8 = ISO.isotropic_subspaces(3, 8)[2]
    best = max(ISO.dist_CSS(list(D), 3, 8) for D in fam8)
    assert best == 2                     # exact over ALL isotropic 2-subspaces of F_3^8 (Witt reduction)
