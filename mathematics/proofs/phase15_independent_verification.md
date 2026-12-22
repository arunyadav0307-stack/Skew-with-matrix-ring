# Phase 15: independent verification of the exact computations

Labels: EXACT COMPUTATION (validated) / SAMPLED / NOT COMPLETED. Nothing here is a proof of the structure of c = −1 ideals.

## 1. Two enumerators with different code paths
| | phase15_enum.c (primary) | phase15_enum_python.py (independent) |
|---|---|---|
| language | C, -O2 | Python 3.11 |
| cyclic submodules | span of {b·v : b basis monomial} over all v | closure of {v} under the generators L_u, L_z |
| lattice | BFS over sums, RREF dedup | BFS over sums, explicit element-set dedup (frozenset) |
| dual test | nullspace of N G, rank test | brute force over all vectors w ∈ F_p^n (x G wᵀ = 0 for x in N) |
| ring action | exported matrices (phase15_ring_export.py) | normal-ordering rule written separately (ring_mul) |

### 1a. Agreement (EXACT)
| case | twist | total submodules (C = Py) | dual-containing by dim (C = Py) |
|---|---|---|---|
| (3,2,1) | c=+1 | 9 = 9 | {2:1, 3:2, 4:1 (whole)} = same |
| (3,2,1) | c=−1 | 13 = 13 | {2:1, 3:2, 4:1 (whole)} = same |
| (3,3,1) | c=+1 | 16 = 16 | {4:1, 5:2, 6:1 (whole)} = same |
| (3,3,1) | c=−1 | 28 = 28 | {4:1, 5:2, 6:1 (whole)} = same |
Source: results/outer_twist/phase15_python_crosscheck/*.json; C numbers in phase15_enum_summaries/.

### 1b. Agreement with Phase 13 (EXACT; phase13_ring_independent.json)
C enumerator, proper dual-containing counts (dim 0 and whole module excluded):
- (3,2,1): c=−1 [2,3,3], c=+1 [2,3,3]; totals 13, 9. Phase 13: same.
- (3,3,1): c=−1 [4,5,5], c=+1 [4,5,5]; totals 28, 16. Phase 13: same.
- (3,4,1): c=−1 12 ideals (dims 4,5,5,6×7,7,7); c=+1 8 ideals (dims 4,5,5,6×3,7,7); totals 61, 25. Phase 13: same.
- (3,2,2): c=−1 and c=+1 both {4:1, 5:8, 6:18, 7:8} (35 each); totals 961, 529. Phase 13: same.
All 8 cases agree (test_phase15.py::test_c_enum_matches_phase13_counts for four of them).

### 1c. Agreement with Phase 14 (C vs Python Frobenius code, EXACT)
The c=+1 Frobenius sets S(k,m) of Phase 14 (computed by phase14_c1_frobenius.py) are reproduced by the C enumerator on the
A_k^m module with the Frobenius Gram (phase15_frobenius_c.py), for every case compared:
S(2,1)={1,2}, S(3,1)={2,3}, S(2,2)={2,3,4}, S(3,2)={4,5,6}, S(2,3)={3,4,5,6}. Values are in
results/outer_twist/phase15_frobenius_S_values.json. (The C filter excludes the whole module; S includes it.)

## 2. Basis invariance (EXACT)
At (3,3,2), the enumeration in the u^t z^i basis (Phase 12/13 convention; phase15_input_*_uz.txt) gives identical
per-dimension counts to the z^i u^t basis for both twists (submodules and dual-containing). Recorded in
results/outer_twist/phase15_enum_summaries/full_uzbasis_p3_k3_m2_c{m1,p1}_summary.txt (identical per-dimension counts to
the full_p3_k3_m2_c{m1,p1} summaries). The Gram matrix is identical for c = ±1 in the uz basis (phase15_basis_uz.json).

## 3. Consistency checks on the full lattice (EXACT)
- Duality symmetry: #submodules of dim d equals #submodules of dim n−d, for all twists computed at n = 8, 10, 12
  (phase15_exact_counts.json, field duality_symmetric_counts). This is a check of enumeration completeness: the duality
  N ↦ N^B is a bijection on submodules, so asymmetric counts would signal a missed submodule.
- At (3,3,2): c=+1 dims 5↔7: 1152 = 1152; dims 4↔8: 515 = 515; c=−1: dims 5↔7: 2192 = 2192; dims 4↔8: 1347 = 1347.

## 4. Brute-force certificate check (EXACT, positive case)
phase15_verify_certificate.py checks each certificate with no nullspace or RREF-based dual code:
- The unique dual-containing 8-dimensional submodule at (3,3,2), c=−1 (certificate from phase15_enum.c with cut-off 8)
  is a left R-submodule and N^⊥ ⊆ N, where N^⊥ is obtained by testing all 531,441 vectors w.
  Output: results/outer_twist/phase15_certificate_check_p3_k3_m2_cm1_dim8.json (all_ok = true).
- For dimensions 6 and 7 there is no certificate to check (none exist). The C certificate files for these dimensions are empty.

## 5. What is NOT verified independently
- The Python enumerator was not completed at (3,2,2) within this session (see log status in the decision report); its
  results are not reported unless completed.
- The (3,3,2) c=−1 dimension 6/7 result rests on the C enumerator. It is validated on 8 cases (§1b), 4 cases against the Python
  implementation (§1a), basis change (§2), and duality symmetry (§3). It has NOT been checked by a third, structurally different
  method (e.g. a Lagrangian-type argument). That is a limitation.
- Certificates for dimensions 9–11 were not all brute-force checked (only dimension 8, the unique one).

## 6. Failures recorded
- Wrong-direction dual test in the first C build (N ⊆ N^B instead of N^B ⊆ N): caught by disagreement with Phase 13;
  fixed; no result from the wrong version is reported.
- Python enumerator: correct on small cases but too slow for (3,2,2) (see §5).
- Full-lattice (3,2,3), c=+1: process terminated without output; not completed.
