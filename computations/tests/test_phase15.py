"""Phase 15 tests.
Fast: ring relations (Task 1), Python enumerator vs known small counts (Task 3).
Medium (~1 min): C enumerator reproduces Phase 13 counts for small cases; (3,3,2) dual-containing dimension
distribution for both twists, exhaustively (dims 6 and 7 absent).
Requires gcc for the C tests (skipped if gcc is missing)."""
import json, os, shutil, subprocess, sys, tempfile
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
PY = os.path.join(HERE, "..", "python")
RES = os.path.join(HERE, "..", "..", "results", "outer_twist")
sys.path.insert(0, PY)
import phase15_ring_export as EX
import phase15_enum_python as EP


def test_ring_relations_and_sigma():
    for p, k in [(3, 2), (3, 3), (5, 2)]:
        for c in (1, p - 1):
            ch = EX.checks(p, k, c)
            assert ch["z_squared_is_1"] and ch["associative_random_400"] and ch["sigma_antiautomorphism_random_400"]
            if k > 1:
                assert ch["zu_equals_c_uz"]


def test_python_enum_small_matches_phase13():
    # Phase 13 proper dual-containing dims: (3,2,1) c=-1 [2,3,3]; c=+1 [2,3,3]; (3,3,1) c=-1 [4,5,5]
    r = EP.run(3, 2, 1, 2)
    assert r["total"] == 13 and r["dual_containing_by_dim"] == {2: 1, 3: 2, 4: 1}  # dim 4 = whole module
    r = EP.run(3, 2, 1, 1)
    assert r["total"] == 9 and r["dual_containing_by_dim"] == {2: 1, 3: 2, 4: 1}


def _c_enum():
    if shutil.which("gcc") is None:
        pytest.skip("gcc not available")
    exe = os.path.join(tempfile.mkdtemp(), "enum")
    subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(PY, "phase15_enum.c")], check=True)
    return exe


def _run_c(exe, p, k, m, c, maxdim, tag, dims=()):
    cname = "p1" if c == 1 else "m1"
    inp = os.path.join(RES, f"phase15_input_p{p}_k{k}_m{m}_c{cname}.txt")
    if not os.path.exists(inp):
        subprocess.run([sys.executable, os.path.join(PY, "phase15_ring_export.py"), str(p), str(k), str(m), str(c % p)], check=True, capture_output=True)
    out = os.path.join(tempfile.mkdtemp(), tag)
    subprocess.run([exe, inp, str(maxdim), out, *map(str, dims)], check=True, capture_output=True)
    lines = open(out + "_summary.txt").read().splitlines()
    rows = {}
    for ln in lines:
        if ln.startswith("dim "):
            parts = ln.split()
            rows[int(parts[1].rstrip(":"))] = (int(parts[3]), int(parts[5]))
    return rows


def test_c_enum_matches_phase13_counts():
    exe = _c_enum()
    # proper dual-containing dims (dim 0 and dim n excluded below)
    r = _run_c(exe, 3, 2, 2, 2, 8, "t322m")
    dc = {d: v[1] for d, v in r.items() if 0 < d < 8 and v[1]}
    assert sum(dc.values()) == 35 and dc == {4: 1, 5: 8, 6: 18, 7: 8}
    r = _run_c(exe, 3, 2, 2, 1, 8, "t322p")
    dc = {d: v[1] for d, v in r.items() if 0 < d < 8 and v[1]}
    assert dc == {4: 1, 5: 8, 6: 18, 7: 8}
    r = _run_c(exe, 3, 4, 1, 2, 8, "t341m")
    dc = {d: v[1] for d, v in r.items() if 0 < d < 8 and v[1]}
    assert sum(dc.values()) == 12
    r = _run_c(exe, 3, 4, 1, 1, 8, "t341p")
    dc = {d: v[1] for d, v in r.items() if 0 < d < 8 and v[1]}
    assert sum(dc.values()) == 8


def test_critical_336_exhaustive_dims_6_7_absent_both_twists():
    exe = _c_enum()
    for c in (1, 2):
        r = _run_c(exe, 3, 3, 2, c, 7, f"t336_{c}", dims=(6, 7))
        assert r[6][1] == 0 and r[7][1] == 0
        assert r[5][1] == 0          # dim < 6 impossible for dual-containing (N^perp subset N needs dim >= n/2)


def test_gram_identical_for_both_twists_in_uz_basis():
    # Phase 12/13 convention: basis u^t z^i. Gram is c-free there; in the z^i u^t basis it differs by a +-1 diagonal.
    for p, k, m in [(3, 2, 2), (3, 4, 1), (5, 2, 2), (3, 3, 2)]:
        Gp = EX.build(p, k, m, 1)[3]
        Gm = EX.build(p, k, m, p - 1)[3]
        D1 = EX.diag_uz(p, k, 1, m); Dm = EX.diag_uz(p, k, p - 1, m)
        Gp_uz = [[(D1[i] * Gp[i][j] * D1[j]) % p for j in range(len(D1))] for i in range(len(D1))]
        Gm_uz = [[(Dm[i] * Gm[i][j] * Dm[j]) % p for j in range(len(Dm))] for i in range(len(Dm))]
        assert Gp_uz == Gm_uz


def test_frobenius_S_values_p3_k3_m2_gap_and_full_for_p5():
    import phase15_frobenius_c as FC
    exe = _c_enum()
    r3 = FC.dc_dims(3, 3, 2, exe)
    r5 = FC.dc_dims(5, 3, 2, exe)
    # proper dims found; the whole module (dim 6) is always dual-containing
    assert sorted(r3) == [4, 5] and sorted(r5) == [3, 4, 5]
