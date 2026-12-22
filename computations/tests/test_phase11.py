"""Phase 11 regression tests."""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
import numpy as np
import phase11_frames as pf
import phase11_verify as pv


def test_frame_code_422_5_full_symplectic():
    ideals, G, n = pf.dual_containing_ideals(5, 2, 1)
    rng = random.Random(1)
    got = None
    for I in ideals:
        if I["dimN"] == 3:
            M, d = pv.find_frame_with_d(I["N"], G, 5, n, 2, rng, tries=3000)
            if M is not None:
                C = [list((M @ v) % 5) for v in I["N"]]
                ver = pv.verify_full(C, 5, n)
                got = (ver["k"], ver["d"], ver["CperpSubsetC"])
                break
    assert got == (2, 2, True)


def test_identity_frame_gives_distance_one():
    # Phase-10 standard-coordinate code (no orthonormal frame): weight-1 vectors remain in N \ N^B
    ideals, G, n = pf.dual_containing_ideals(5, 2, 1)
    dists = [pf.code_distance(I["N"], G, np.eye(n, dtype=np.int64), 5) for I in ideals if I["dimN"] == 3]
    assert dists and all(d == 1 for d in dists)


def test_gray_dimension_obstruction_arithmetic():
    # quantum k = dim C1 + dim C2 - L, with dim_F3 of an R^m-subcode <= 4m and L = 6tm (Phase 7 identity)
    for m in range(1, 7):
        for t in range(2, 6):
            L = 6 * t * m
            assert 2 * 4 * m - L < 0
