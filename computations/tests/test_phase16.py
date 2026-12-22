"""Phase 16 tests (fast, < 10 s): exact Gram lemma, matrix-level audit of small cases, recorded ring checks."""
import glob, json, os, sys
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
PY = os.path.join(HERE, "..", "python")
RES = os.path.join(HERE, "..", "..", "results", "outer_twist")
sys.path.insert(0, PY)
import phase16_audit_inputs as AI  # noqa: E402
import phase16_gram_lemma as GL  # noqa: E402


def _path(p, k, m, c):
    cname = "p1" if c % p == 1 else "m1"
    return os.path.join(RES, f"phase15_input_p{p}_k{k}_m{m}_c{cname}.txt")


def test_gram_lemma_exact_on_all_uz_inputs():
    files = sorted(glob.glob(os.path.join(RES, "phase15_input_*_uz.txt")))
    assert len(files) == 22
    for f in files:
        p, k, m, n, D, L, G = AI.read_input(f)
        assert G == GL.expected_G_uz(p, k, m), f
        assert GL.det_mod(G, p) == 1, f


@pytest.mark.parametrize("case,expect_total,expect_dc", [
    ((3, 2, 1, 1), 9, {2: 1, 3: 2, 4: 1}),
    ((3, 2, 1, 2), 13, {2: 1, 3: 2, 4: 1}),
    ((3, 3, 1, 1), 16, {4: 1, 5: 2, 6: 1}),
    ((3, 3, 1, 2), 28, {4: 1, 5: 2, 6: 1}),
])
def test_matrix_audit_small_matches_c_counts(case, expect_total, expect_dc):
    p, k, m, c = case
    r = AI.audit_case(_path(p, k, m, c), c)
    assert r["R1_basis_is_zu_monomials"] and r["R2_relations_z2_uk_zu"]
    assert r["G1_nondegenerate"]
    assert r["total_submodules"] == expect_total
    dc = {int(d): v for d, v in r["dual_containing_by_dim_incl_whole_module"].items() if v}
    assert dc == expect_dc
    assert r["M1_dual_is_left_submodule_failures"] == 0
    assert r["M3_double_annihilator_failures"] == 0
    assert r["dim_NB_equals_n_minus_dimN_failures"] == 0


def test_recorded_ring_checks_all_pass():
    d = json.load(open(os.path.join(RES, "phase15_ring_checks.json")))
    assert d["n_files"] == 45
    assert d["all_zu_relations_ok"] and d["all_gram_symmetric"] and d["all_gram_nondegenerate"]


def test_recorded_matrix_audit_all_zero_failures():
    d = json.load(open(os.path.join(RES, "phase16_matrix_audit.json")))
    assert len(d["runs"]) == 12
    for r in d["runs"]:
        assert r["M1_dual_is_left_submodule_failures"] == 0
        assert r["M3_double_annihilator_failures"] == 0
        assert r["dim_NB_equals_n_minus_dimN_failures"] == 0
