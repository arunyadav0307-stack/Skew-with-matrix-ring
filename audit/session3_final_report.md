# Session 3 Final Report — outer-twisted skew-cyclic codes over M_m(A_k), A_k = F_p[u]/(u^k)

Branch: `arena/6d297603-skew-with-matrix-ring`. Phases 13–16. Companion files: `audit/session3_claims_register.md` (every claim with a status), `audit/phase16_enumeration_audit.md` (enumerator audit), `mathematics/proofs/phase16_theorem_W_scope.md` (Theorem W, corrected and scoped).

**Status label: POTENTIAL NOVELTY NOT ESTABLISHED.**
**Decision: OPEN — ADDITIONAL MATHEMATICS REQUIRED.** Reasons in §13.
**Manuscript: not recommended** (§14).

---

## 1. Research objective and initial hypothesis

Objective: construct quantum codes from outer-twisted skew-cyclic codes over S = M_3(A_k), with twist Θ = Ad(P) ∘ τ_c, P = diag(1,−1,1), τ_c(u) = cu, and assess whether they give new quantum codes.

Initial hypothesis: the outer twist (c ≠ 1) produces non-classical dual-containing codes whose CSS parameters beat or differ from the untwisted and standard F_p families.

Outcome: in the frame-CSS setting with Hamming weight, the hypothesis is **refuted** for all parameters (Theorem W, PROVED). Under the Lee/Gray-type metric of the literature (Joshi et al. 2026), the hypothesis is **not tested** (OPEN). Hence the decision is OPEN, not closed.

## 2. Ring and module definitions

- A_k = F_p[u]/(u^k), p odd. τ_c(u) = cu, c ∈ {±1} (c = +1 untwisted, c = −1 outer).
- Θ = Ad(P) ∘ τ_c; Θ^n = id iff P^n = I and c^n = 1. For n even and c^n = 1 (hypothesis H), the skew-cyclic ring S[x;Θ]/(x^n − 1) ≅ M_m(R), with R = A_k[z;τ_c]/(z^n − 1). **Theorem O1, PROVED** (`outer_twist_reduction.md`; stated for m = 3 in the repository, general m by the same argument).
- For n = 2: R = R_c = A_k[z;τ_c]/(z²−1), relations z² = 1, u^k = 0, zu = c·uz, dim_{F_p} R = 2k, basis u^t z^i. R is not local for p odd; R/J ≅ F_p × F_p.
- **Corollary O2 (PROVED):** left ideals of M_m(R) ↔ left R-submodules of R^{1×m} (rows). Hence outer-twisted length-2 codes over M_m(A_k) are exactly the left R-submodules of R^{1×m} with diagonal action. This is the module enumerated in Phases 13–15.
- Duality: B(x,y) = ε(x σ(y)), σ(u) = u, σ(z) = z (anti-automorphism, σ² = id), ε(u^a z^b) = [a=k−1][b=0]. Dual-containing: N^B ⊆ N. For the CSS construction, a frame M with MᵀM = G maps N^B to F_p^n with the standard form.

**Project-size note.** The project's object is m = 3 (S = M_3(A_k)). Phases 13–15 enumerated m = 1, 2 completely for several k, and m = 3 only partially (§12).

## 3. Main mathematical construction

The construction is the CSS code C = (M N^B)^⊥ (with D = M N^B and D ⊆ D^⊥), obtained from a dual-containing left submodule N ⊆ R_c^{1×m} and a frame M ∈ F(G) = {M : MᵀM = G}. The quantum parameters are [[n, n−2r, d]] with n = 2km, r = n − dim N, d = min wt(D^⊥ ∖ D) (standard CSS convention for C_1 = C_2).

The Gram matrix (PROVED, Lemma G): in the u^t z^i basis, G = I_m ⊗ I_2 ⊗ J_k with J_k the k × k anti-identity. Hence det G = 1 for all parameters, G is symmetric and nondegenerate, and F(G) ≠ ∅.

## 4. Theorem W and its precise scope

**Theorem W (PROVED; hypothesis (F) added in Phase 16).** Let p be odd, G ∈ M_n(F_p) symmetric nondegenerate with F(G) ≠ ∅, and N ⊆ F_p^n a subspace with N^B ⊆ N, r = n − dim N. Then { M N^B : M ∈ F(G) } = Iso_r, the set of totally isotropic r-subspaces of the standard form.

Proof uses Witt's extension theorem (STANDARD) and a frame M_0 ∈ F(G). It uses no ring structure: only the form, the subspace N, and dimension.

Separated statements (full table: `phase16_theorem_W_scope.md` §5):

| Statement | Status |
|---|---|
| Frame-union family of codes for fixed (n, dim N) | PROVED (depends only on (n, dim N)) |
| Attainable dimension sets equal for c = ±1 | EXACT in 11 computed pairs; OPEN in general |
| Frame-optimised maximum distance equal | PROVED for equal (n, r) (W3) |
| Dimension multiplicities equal | FALSE in 5 of 11 pairs (not a family invariant) |
| Individual codes monomially equivalent | NOT PROVED; only family-level existence |
| Complete families equal | PROVED equivalent to S_+ = S_-; S_+ = S_- OPEN in general |

**Corollary W2 (PROVED, central negative result).** For every R_c^{1×m} (any p odd, k, m, c ∈ {±1}), every Hamming-metric frame-CSS code from a dual-containing submodule is an F_p-linear Euclidean CSS code, and every such code arises. Hence no Hamming-metric frame-CSS code from these rings has parameters beyond the standard F_p family for the same (n, r). **Scope:** Hamming weight in frame coordinates only.

## 5. Phase 13–15 results (what each established)

- **Phase 13** (cbd5953): independent audit of Phase 12; Theorem W (Witt); exact d-maxima for n ≤ 8; the four extra c=−1 ideals at (3,4,1) are monomially equivalent to c=+1 codes (exact certificates); the tuple of invariants is not a complete invariant (counterexample at (5,6), r=2); decision C (stop). Two wording errors found in Phase 13 are corrected in place in this phase (§9).
- **Phase 14** (ffa6da2): c=+1 reduction R_+ = eR ⊕ fR with e = (1+z)/2, f = (1−z)/2; block lemmas B1 and B2 now proved in one line each (§9); exact Frobenius table S(k,m); the (3,3,2) gap for c=+1.
- **Phase 15** (6aa841b): exhaustive enumeration of dual-containing submodules at (3,3,2) for both twists: dims {8,9,10,11}, multiplicities {1,8,18,8}; dims 6, 7 absent. Decision draft: NO VIABLE CONSTRUCTION FOUND — CLOSE LINE. Phase 16 reviews this decision (§13).
- **Phase 16** (this phase): repository and commit audit; independent matrix-level audit; Gram lemma; scope of Theorem W; literature review; this report.

## 6. Exact enumeration methodology

- **Enumerator** `computations/python/phase15_enum.c` (C, gcc 12.2.0, -O2 -Wall, no warnings). Enumerates all left submodules by BFS over sums of cyclic submodules Rv (v ∈ F_p^n ∖ 0), with RREF canonical forms as keys. Dual-containing test: N^B ⊆ N, computed as nullspace of S·G with rank(S ∪ NB) = dim N.
- **Completeness** (PROVED, `phase16_enumeration_audit.md` Q1): every submodule is a sum of cyclic submodules, and each partial sum is a submodule ⊆ N; no truncation occurs when maxdim = n.
- **Ring action** verified exactly (R1, R2) on all 23 zu-basis inputs.
- **Independent check**: `phase16_audit_inputs.py` (pure Python, reads only the committed inputs, closure method, brute-force duality). Agreement on counts and multisets for 12 cases with n ≤ 8 (both twists): (3,2,1), (3,3,1), (5,2,1), (5,3,1), (3,4,1), (3,2,2). Also a Phase 15 Python closure run for (3,2,1) and (3,3,1).
- **Sanity checks** (not proofs): duality symmetry of counts (true for all 24 cases); N^B left-submodule and double-annihilator checks (0 failures).
- Environment: Python 3.11.2, numpy 2.4.6, sympy 1.14.0, pytest 9.2.0, gcc 12.2.0. Machine: 2 cores, 3 GB RAM.

## 7. Critical parameter results

- **(3,3,2)** (n = 12, 11504 submodules for c = −1, 5776 for c = +1). Proper dual-containing multiplicities {8:1, 9:8, 10:18, 11:8} for both twists. Dims 6 and 7 absent. **EXACT, reproduced byte-for-byte in Phase 16** (C only at this size).
- **(3,2,2)** (n = 8): {4:1, 5:8, 6:18, 7:8} both twists; totals 529 (c = +1), 961 (c = −1). **Matrix-level cross-check agrees.**
- **(3,4,1)**: c = −1 {4:1, 5:2, 6:7, 7:2}; c = +1 {4:1, 5:2, 6:3, 7:2}. Dimension sets equal; multiplicities differ. **Matrix-level cross-check agrees.**
- **(5,2,2)**: c = −1 {4:25, 5:132, 6:138, 7:12}; c = +1 {4:9, 5:36, 6:42, 7:12}. C only.
- **(3,5,1), (3,6,1), (5,4,1)**: multiplicities differ; dimension sets equal. C only.
- **Frobenius reduction (c=+1), notation S(k,m)**: S(k=3, m=2) = {4,5,6} (proper dimensions of the reduced module, as in `phase15_exact_gap_336.md`); dimension 3 absent for p ∈ {3,7,11,19}, present for p ∈ {5,13,17} (CONJECTURED pattern, mechanism unproved). p = 7–19 committed output not re-run in Phase 16.

## 8. Dimension-set versus multiplicity distinctions

- **Dimension set** S_c = set of δ with a proper dual-containing submodule of dimension δ. Determines the complete code family (Fam_c = ∪_{δ∈S_c} Fam(n,δ)). Equal for c = ±1 in all 11 computed pairs.
- **Multiplicity** = number of dual-containing submodules of each dimension. Differs in five pairs: (3,4,1), (3,5,1), (3,6,1), (5,2,2), (5,4,1). **Not a family invariant**: the family is a set of codes, not a count of ideals.
- Consequence: matching multisets is neither necessary nor sufficient for matching families; matching dimension sets is sufficient for matching families (W1) and necessary (§4(f)).

## 9. Corrections to earlier reports

| Item | Earlier statement | Correction (Phase 16) |
|---|---|---|
| Phase 13 equivalence §5 and audit | "multisets of dimensions coincide in every tested case" | Wrong. Sets coincide; multisets differ in five pairs. Corrected in place in `phase13_equivalence_analysis.md` and `phase13_independent_audit.md` (annotations; original text kept). |
| Phase 13 Theorem W | Hypothesis "G nondegenerate symmetric" | Incomplete. Requires F(G) ≠ ∅ (satisfied: det G = 1). Corrected in `phase16_theorem_W_scope.md` §2. |
| Phase 15 decision | Closure conditional on a "product convention" caveat | Caveat withdrawn. The enumerated module is the diagonal-action R-submodule of R^m, which is the M_m(R)-left-ideal object by Corollary O2. The open gap is m = 3, not the convention. |
| Phase 15 Theorem W wording | "any ring" | W's proof uses no ring structure; the family depends only on (n, dim N) and (F). |
| Phase 14 B2 | "proof sketch with numerical correction" | One-line proof: B(ea,eb) = ε(e·ab) = ½ ε_A(φ(a)φ(b)), φ: z ↦ 1. The numerical file covers all pairs only for (3,2); other cases are seeded samples (labelled in the JSON as random subsets). |
| Phase 15 enumerator header | "Dual-containing test: N subset N^B" | Comment is wrong; the code tests N^B ⊆ N, and the results are correct. Not edited; recorded here. |
| Phase 15 "phase15_ring_checks.json" | Listed as a deliverable | Did not exist before Phase 16. Generated now from committed inputs (`phase15_ring_checks.py`). |
| Phase 15 Python cross-check | Default output `phase15_python_crosscheck.json` | Committed results are in `phase15_python_crosscheck/` (four files); the default-path file was never committed. Recorded. |
| Phase 13–15 CHANGELOG labels | "session 6" | Mislabelled relative to this report's Session 3 naming. Not renamed (history preserved). |
| Earlier notes | "(3,2,3) c=+1 enumeration outcome unknown (PID 2004)" | PID 2004 was stopped by hand in the Phase 15 follow-up; it produced no output. The case is NOT COMPLETED. |
| Earlier notes | Phase 14 B2 "not re-verified" | Re-verified: `phase14_block_check.json` reproduces byte-for-byte. |

## 10. Computational reproducibility

- Test suite: `python -m pytest computations/tests -q`. Before Phase 16 (commit 6aa841b): 56 passed. Re-run in Phase 16 on the restored tree: **56 passed, 390 s**. Phase 16 adds 7 tests (`test_phase16.py`). Final full run on the Phase 16 tree: **63 passed, 391.7 s, exit 0** (§15).
- Regenerated from committed inputs and identical to the committed files: `phase15_enum_summaries/full_p3_k3_m2_c{m1,p1}_summary.txt`, the certificates for dims 6 and 7, `phase15_exact_counts.json`, `phase14_block_check.json`.
- New Phase 16 artifacts: `phase15_ring_checks.json`, `phase16_matrix_audit.json`, `phase16_gram_lemma_check.json`.
- Repository state (Phase 16 start): the local clone was on the initial commit with the Phase 13–15 files untracked; the working tree was byte-identical to `origin/arena/6d297603-skew-with-matrix-ring` at 6aa841b. The local branch was moved to 6aa841b by a mixed reset (backup `/tmp/phase16_worktree_backup.tgz`). The tree was clean after the reset.
- The Phase 15 venv `/home/user/.venv-research` was missing in this sandbox and was recreated (numpy, pytest, sympy).

## 11. Literature and novelty assessment

**Standard (not claimed as new):** CSS construction from self-orthogonal codes and the quantum distance convention (CRSS, IEEE TIT 44(4), 1998, DOI 10.1109/18.681315; full text not read here, snippets only); Witt's extension theorem for symmetric forms in odd characteristic (STANDARD); skew polynomial rings and matrix-ring/left-ideal correspondences (Corollary O2 is elementary).

**Independently established in this project (PROVED here; priority not verified):** Theorem O1 for the outer twist (n = 2 case) and its m-generalisation; Corollary O2 as applied; Lemma G (Gram); Theorem W in its corrected form; Corollary W2 (Hamming-frame collapse to classical codes).

**Computational only:** exact (3,3,2) classification and the other counts in §7; the multiplicity differences; the Frobenius table.

**Open:** Lee/Gray-type CSS families (Joshi et al. metric) for the outer twist; dimension-set equality in general; monomial equivalence of individual codes; m = 3 enumeration; the mod-p dimension-3 pattern for S(k=3,m=2) (conjecture).

**Literature status:** Joshi, Patel, Prakash (QIP 25:207, 2026; DOI 10.1007/s11128-026-05230-0) — full text read in an earlier phase; Theorem 15 (k = 2 outline, k = 3 "similarly") NOT verified. Jitman, Ling, Udomkavanich (arXiv:1008.0327) — full text read; chain rings only. Pandey et al. (QIP 2024, DOI 10.1007/s11128-023-04240-6) — abstract and references only; NOT READ IN FULL. Entropy 25(3):525 (2023) — introduction and preliminaries only. Other items in `literature/search_log.md` — search or abstract level only.

**Novelty statement.** No novelty is claimed for any statement in this report. Theorem W is a short application of Witt's theorem; the CSS-from-self-orthogonal framework is standard. The priority of the Corollary W2 conclusion (that Hamming-frame CSS codes from these rings are classical) was not checked against the full literature.

## 12. Limitations and incomplete cases

- **Project size m = 3 not enumerated.** (3,2,3) c = +1 was stopped with no output; (3,2,3) c = −1 input was never generated. The dimension sets for m = 3 are unknown. The Hamming conclusion (W2) covers m = 3 without enumeration, but the dimension sets do not.
- **(3,8,3) monomial classes** (Phase 13): not completed.
- **Python independent check** not run for (5,2,2), (5,4,1), (3,5,1), (3,6,1), (3,3,2), (3,2,3): C only.
- **Frobenius p = 7, 11, 13, 17, 19**: committed output, not re-run in Phase 16.
- **Lee/Gray metric (Joshi et al.)**: not analysed for outer-twisted codes. Phase 7 no-go covers only the homogeneous isometry.
- **Joshi Theorem 15** (k = 2, 3): unverified.
- **Pandey et al. (QIP 2024)**: not read in full.
- **No Magma or Sage run.** Scripts are Python and C only.
- **Matrix-level audit** handles only n ≤ 8 in pure Python (5^8 vectors too slow).
- **Test count** (§15) depends on the final run.
- **Sampled results**: Phase 14 (3,3,2) distributions (30000 trials); Phase 14 block-check pairs other than (3,2). Not presented as exhaustive.

## 13. Final research decision

**OPEN — ADDITIONAL MATHEMATICS REQUIRED.**

Why not NO VIABLE CONSTRUCTION FOUND — CLOSE CURRENT LINE: the closure is proved only for the Hamming-metric frame-CSS route (W2). The literature construction for these rings (Joshi et al. 2026) uses a Lee-type map into F_{p³}^{3k}, which is not the Hamming metric. Phase 13 and 15 did not analyse that map for the outer twist. Closing the line would therefore overstate what was established.

Why not MATHEMATICAL CONTRIBUTION READY FOR MANUSCRIPT DEVELOPMENT: no new quantum code class has been found; the main results are classical or standard in form; the project size m = 3 is not enumerated; novelty is not established.

Why not LIMITED COMPUTATIONAL CLASSIFICATION — MANUSCRIPT POSSIBLE: the computational classification is limited to small (p,k,m); the correspondence and the collapse theorem are elementary; the main open item (Lee-type metric) is unresolved; a short-note positioning would rest on claims whose novelty is unverified.

**What would change the decision.**
- If the Lee-type CSS families for the m = 3 outer-twisted codes reduce to classical families (or are obstructed), the line can be closed with status NO VIABLE CONSTRUCTION FOUND.
- If they give parameters beyond the standard family, the result must be verified and the novelty gate re-run before any further decision.

## 14. Whether manuscript development is recommended

**No.** Manuscript development is not recommended in the present state. The gate for novelty (literature verification, Lee-type analysis, m = 3 dimension sets) has not been passed. No Q1 acceptance is promised.

## 15. Possible future work (only if justified)

1. **Lee-type/Gray CSS analysis for outer-twisted codes (m = 3)**: justified, because it is the only route not excluded by W2 and it is the route used in the literature comparator. Output: a proof or a counterexample of "beyond classical", with exact computation.
2. **Verification of Joshi et al. Theorem 15 (k = 2, 3)**: justified as a literature check; cheap relative to (1).
3. **m = 3 dimension sets (k = 2, both twists)**: justified only to complete the project object; not needed for the Hamming conclusion.

Not recommended: extending the census of small (p,k,m); further Frobenius conjectures; new constructions outside this line.

**Final test count (Phase 16 tree, full run):** 63 passed in 391.7 s, exit 0 (56 pre-existing tests plus 7 in `test_phase16.py`).

---

**Status label (final): POTENTIAL NOVELTY NOT ESTABLISHED.** The Hamming-frame route is closed for all parameters (PROVED). The Lee/Gray-type route is open. No novelty claim is made.
