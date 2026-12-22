# Phase 15: final research decision (outer-twist CSS line)

## Decision
**NO VIABLE CONSTRUCTION FOUND — CLOSE CURRENT LINE.**

Scope of the closure: the CSS / frame-optimised quantum-code construction from dual-containing left submodules of R_c^m, for the
twists c = ±1 studied in Phases 7–15 (R = A_k[z;τ_c]/(z²−1), σ-form, standard Hamming weight). It does not decide other metrics
(Lee/Gray; Phase 11 showed the homogeneous Gray isometry is obstructed) or non-CSS constructions. Those were not examined here
and are not recommended as an automatic next step.

## Why this decision (mathematical and computational)
1. **The exact question has a precise answer.** At (p,k,m) = (3,3,2), c = −1: no dual-containing left submodule of F_3-dimension
   6 or 7. The proper dual-containing dimensions are {8,9,10,11}, multiplicities {8:1, 9:8, 10:18, 11:8}. This is EXACT
   COMPUTATION (exhaustive over all 11,504 left submodules, validated; see mathematics/proofs/phase15_exact_gap_336.md and
   phase15_independent_verification.md). It is not a structural proof.
2. **The twist does not change the code families.** Theorem W (re-derived in phase15_claim_G_reassessment.md) shows that every
   frame-CSS code from any dual-containing N of dimension δ is D^⊥ for a totally isotropic D of dimension n−δ under the standard
   dot product, and that the whole family depends only on (n,δ). So every CSS code from R_c^m is a classical Euclidean CSS code of
   length n = 2km. The ring contributes only the set of dimensions δ that occur.
3. **The dimension sets agree in every computed case.** S_- = S_+ in all 11 computed twist-pairs (including (3,3,2)). Multisets
   differ in five pairs. Parameter equality therefore holds, but it gives no new code family: the families are equal once the
   dimension sets are equal.
4. **Consequence for novelty.** The only remaining open item (S_- = S_+ in general) would be a classification of dimensions of
   submodules of a specific module. Its coding payoff is nil: the resulting families are the known classical families of
   Euclidean dual-containing CSS codes. No novelty evidence supports continuing.
5. **The Frobenius mechanism (c=+1) explains the gap but does not generalise by itself.** The gap at dimension 3 for S(3,2) occurs
   for p ≡ 3 (mod 4) in seven computed primes (CONJECTURE, phase15_exact_gap_336.md §6b; not needed for the decision). It is not
   a route to new codes, for the reason in point 2.

Why not "CLASSIFICATION RESULT FOUND, BUT EQUIVALENCE OPEN": the equivalence question is essentially resolved (Corollary W1 gives
family identity whenever dimension sets agree), and the remaining classification would not change any code family.
Why not "INCOMPLETE": the decision does not depend on the unfinished computations (listed below).

## Corrections to earlier phases (recorded; earlier results NOT overwritten)
| # | Earlier statement | Status | Correction |
|---|---|---|---|
| K1 | Phase 13 equivalence analysis §5 and audit line 51: "the dimension multiset ... is the same for c=+1 and c=−1 in every case tested" | **WRONG** | Multisets differ at (3,4,1) (12 vs 8 ideals), (5,2,2), (3,5,1), (3,6,1), (5,4,1). Dimension SETS agree in all computed cases. Source: phase15_exact_counts.json. |
| K2 | Phase 14 §8 and report: c=−1 at (3,3,2) "SAMPLED ONLY — no dim 6/7" | **SUPERSEDED** | Now EXACT: no dim 6/7 dual-containing c=−1 submodule (exhaustive). The Monte Carlo result is consistent with it. |
| K3 | Phase 14 report: "NO VIABLE CONSTRUCTION — not yet a final mathematical closure" | **UPDATED** | Closure now justified by Corollary W2 (families are classical) rather than by the (3,3,2) gap alone. |
| K4 | Phase 13: "Gram identical for c=±1" (Phase 12 claim) | **CLARIFIED** | True in the basis u^t z^i (Phase 12/13 convention), verified in all tested cases. In the basis z^i u^t it differs by a diagonal ±1 matrix (monomial congruence). Counts are basis-invariant (checked at (3,3,2)). |
| K5 | Phase 13 tuple (3,8,3) "status not confirmed" | Confirmed (no change) | phase13_tuple_separation.json lists (3,8,3) under not_completed. |
| K6 | Phase 12 D1: shared RNG in phase12_compare.py (Phase 14 confirmed) | No change | Still an unmatched-frame sampling defect; does not affect exact results (Corollary W1). |
| K7 | Phase 14 Frobenius: "(3,3,2) gap only among the cases run" | Still true | Extended: gap at dimension 3 for S(3,2) for p ∈ {3,7,11,19} (≡3 mod 4); absent for p ∈ {5,13,17}. Conjecture, computed for seven primes. |

## Failures and limitations (kept, not hidden)
- First C enumerator used the wrong dual direction (N ⊆ N^B). Disagreed with Phase 13. Fixed; no result from it is reported.
- Python enumerator (independent) agrees on four small cases but is too slow for (3,2,2) within this session; the (3,2,2) run was
  still going at the time of writing and is NOT reported.
- Full-lattice (3,2,3), c=+1: the process was terminated without output (suspected memory). NOT completed. (The Frobenius S(2,3)
  for the same module was computed separately and is reported.)
- (5,3,2) at c=−1 and (3,3,3) at both twists: not feasible by naive enumeration in this session (5¹² and 3¹⁸ vectors). Not computed.
- The (3,3,2) c=−1 result is validated by one independent Python run on small cases, basis change, duality symmetry, and a
  brute-force check of the unique 8-dimensional certificate. It has no independent structural proof.
- Model assumption inherited from Phases 7–14: codes over M_m(A_k) are modelled by left submodules of R^m. Not re-derived here.
- No Magma or Sage run (not installed); all computations are Python and C (gcc 12.2.0).

## Final report (Phase 15)
1. **Exact answer for dimensions 6 and 7, c = −1, (p,k,m) = (3,3,2): none.** Dual-containing left submodules of F_3-dimension 6
   and 7 do not exist. The dual-containing dimensions are {8,9,10,11}.
2. **Status of that answer:** EXACT COMPUTATION (exhaustive, validated). Not proved structurally.
3. **Strongest valid mathematical result:** Corollary W2 (proved): every frame-CSS code from R_c^m is classical; families depend only
   on (n, δ). Together with exact data, this closes the twist-comparison line for CSS codes.
4. **Corrections:** K1 (multisets claim, wrong), K2 (superseded), K4 (clarified), K7 (extended). See table.
5. **Decision:** close the line. NO VIABLE CONSTRUCTION FOUND. The line is not recommended to continue, and no alternative direction is
   recommended automatically.
6. **Files created or modified (Phase 15):**
   - mathematics/proofs/phase15_exact_gap_336.md
   - mathematics/proofs/phase15_independent_verification.md
   - mathematics/proofs/phase15_claim_G_reassessment.md
   - audit/phase15_final_research_decision.md
   - computations/python/: phase15_ring_export.py, phase15_basis_uz.py, phase15_enum.c, phase15_enum_python.py,
     phase15_generalise.sh, phase15_frobenius_c.py, phase15_collect.py, phase15_verify_certificate.py
   - computations/tests/test_phase15.py
   - results/outer_twist/: phase15_input_*.txt (ring inputs), phase15_input_*_uz.txt, phase15_basis_uz.json,
     phase15_enum_summaries/*.txt, phase15_python_crosscheck/*.json, phase15_frobenius_S_values.json,
     phase15_frob_input_*.txt, phase15_exact_counts.json, phase15_certificate_check_p3_k3_m2_cm1_dim8.json
   (phase15_exact_counts.json is produced by phase15_collect.py from the summaries. The generalisation batch was first run with
   outputs in /tmp and then copied into results/outer_twist/phase15_enum_summaries/; phase15_generalise.sh now writes directly to
   that directory. Its (3,2,3) c=+1 case did not complete and is absent. The (3,3,2) full-lattice summaries come from direct runs.)
7. **Test results:** see the commit message and the run log in this session: test_phase15.py (6 tests: ring relations, Python enum
   vs known counts, C enum vs Phase 13 counts, critical (3,3,2) dims 6/7 absent for both twists, Gram identity in uz basis,
   Frobenius S values). Full regression suite: run at commit time; result recorded in the commit message.
8. **Git commit and remote status:** recorded after commit, using `git ls-remote` to confirm the push. Not claimed before that check.

## Session 3 final report status
Still owed, as recorded in the project memory. This document is the Phase 15 decision, not the Session 3 final report.
