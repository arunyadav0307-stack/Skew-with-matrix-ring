# Unresolved issues (living document)

Severity: **H** = affects a claim or a publication decision; **M** = affects completeness; **L** = housekeeping.

## Source-paper audit points (Phase 0/11 preview)
| ID | Sev | Source | Issue | Status |
|---|---|---|---|---|
| A1 | M | Jitman et al. Prop 2.2 (arXiv 1008.0327) | Centrality criterion stated as "λ fixed by Θ"; the proof uses λt = tλ implicitly. Correct for non-commutative S: λ ∈ Z(S) (Lemma C). Harmless for their commutative R. | Corrected in `mathematics/algebraic_framework.md §3`; counterexample computed. |
| A2 | H | Joshi et al. Thm 14 | Claim "φ(C) is a linear code over F_27". F_27 is not central in S = M_3(A_k) (it does not commute with e), so F_27-linearity of the Gray image is not justified by the text. | OPEN — test by constructing φ(C) for k = 2, n = 2 and checking F_27-closure. |
| A3 | H | Joshi et al. Remark 2, Lemma 1, Thm 13, Thm 16 | The dual-containment conditions are proven for the reversed product ⟨a,b⟩_R = Σ a_i b_{n−1−i}. Lemma 3 (CSS input) requires Euclidean dual-containment C^⊥ ⊆ C. The index convention for ⟨·,·⟩_R on F_27^{3kn} (block vs symbol reversal) is ambiguous. | OPEN — recompute with Euclidean C^⊥ ⊆ C for the Table-4 codes. |
| A4 | M | Joshi et al. Thm 16, Tables 4 | Quantum distance reported as d_H (classical minimum distance). CSS gives d_q = min wt(C∖C^⊥) ≥ d(C) only. | OPEN — exact d_q via MacWilliams for small cases (Phase 7). |
| A5 | M | Joshi et al. Tables 1–4 | All classical distances from Magma; no code or data artefact provided. | OPEN — reproduce with own code (dual dimension 4 for [12,8]_27 is feasible). |
| A6 | M | Joshi et al. Intro | Novelty claim "first study … quantum codes from such matrix rings". Not verified (search incomplete). | OPEN — complete literature search. |
| A7 | L | Joshi et al. Thm 3 | Submodule classification of S-modules via case analysis; sub-cases sketched. | OPEN — independent check in Phase 4. |
| A8 | L | Joshi et al. | Reference-list date problems (e.g. "Accessed 20 Aug 2025", MinT "last accessed 13 Aug 2025") and an apparently truncated Oggier/Patel citation text. | Recorded; citations marked REFLIST until checked. |

## Project-level issues
| ID | Sev | Issue | Status |
|---|---|---|---|
| P1 | H | The prompt requests a **new GitHub repository**. This session is bound to branch `arena/6d297603-skew-with-matrix-ring`, and work must stay on that branch. The research record is therefore kept in **this repository on the current branch**. A new repository can be created only by the user or with explicit approval. | Reported to user. |
| P2 | H | The pilot as specified (inner Ad(P), λ=1, n=2) is **equivalent to ordinary cyclic codes over M_3(A_k)** (Theorem R). Its novelty is nil. | Recorded as NO-GO in `literature/novelty_audit.md`. User decision needed on the alternative direction (C1). |
| P3 | H | Literature search is first-pass only (7 logged queries, web search only). No zbMATH/MathSciNet access. | OPEN — see `literature/search_log.md`. |
| P4 | M | Magma and SageMath are not installed; all computations use Python (numpy, exact integer arithmetic mod p). Magma/Sage scripts have **not** been written yet. | OPEN (Phase 8). |
| P5 | M | Hermitian version of the reduction (Theorem R for order-2 Θ) not done. | OPEN (OQ2). |
| P6 | M | The Skolem–Noether-type claim Aut(M_m(A)) = Inn ⋊ Aut(A) for local A is used only as context and is **not** established in this repo; needs a textbook reference. | OPEN. |
| P7 | L | Classical code tables and quantum code tables (`tables/classical_code_table.csv`, `tables/quantum_code_table.csv`) are not yet produced because no Gray-image code has been built yet. | OPEN (Phases 4, 7). |
| P8 | L | Manuscript (`manuscript/`) not started, deliberately (per the prompt: no manuscript before the construction is established). | By design. |
| P9 | M | `sympy` was installed in the venv but not used; the pilot relies only on numpy int64 arithmetic. Overflow is not a risk for p ≤ 7 and small matrices, but a guard would be prudent for larger p. | Noted. |

## Session 2 additions
| ID | Sev | Issue | Status |
|---|---|---|---|
| O1 | H | Outer-twist codes are left R-submodules of R^3, R = A_k[z;τ]/(z²−1). Distances, Gray map, and quantum codes for these are not computed. | OPEN |
| O2 | M | Novelty of the combined object (matrix lift of skew quotient over chain ring) not established; search incomplete. | OPEN |
| O3 | M | Euclidean/Hermitian duals for outer-twisted codes not derived. | OPEN |
| O4 | L | Snippet-only citations: arXiv:1504.07831 Thm 4.4; Dinh 2016 (MPE); Dinh et al. DM 2021; arXiv:1408.5445. Need full-text check before use. | OPEN |

## Session 3 additions
| ID | Sev | Issue | Status |
|---|---|---|---|
| S3-1 | H | Quantum codes depend on the coordinate change M (congruence choice); no intrinsic distance. Need a coordinate-free weight (e.g. symbol weight over R with a quantum code over F_{p^{2k}}), which is not constructed. | OPEN |
| S3-2 | H | Quantum novelty: method already in literature (Prakash–Verma–Singh 2023; AIMS 2021; Verma–Prakash–Singh 2020; snippets). | OPEN — likely overlap |
| S3-3 | M | No Gray map constructed for R (Step 4 not performed beyond the F_p-coordinate identification). | OPEN |
| S3-4 | M | No comparison of parameters with any published table (no verified table access). | OPEN |
| S3-5 | M | Standard qudit CSS theorem cited, not re-derived or verified from a source. | OPEN |
| S3-6 | L | Earlier twisted-vs-untwisted quantum difference ([[8,4,2]]_3) was a coordinate artefact; resolved by robustness run. | CLOSED (artefact) |
| S3-7 | L | Local git branch had been reset to the base commit in this session's sandbox; restored to origin e9c0437 (`git reset --mixed`), working tree verified; no content lost (backup in /tmp). | CLOSED |
| S3-8 | L | Virtual environment was missing in this sandbox; recreated (numpy 2.4.6, pytest 9.2.0) at /home/user/.venv-research. | CLOSED |

## Phase 7 additions (session 3)
| ID | Sev | Issue | Status |
|---|---|---|---|
| P7-1 | H | Intrinsic pairing B is not symmetric for c=−1 (k=2); Euclidean CSS needs B_σ. Resolved by σ-form; the intrinsic module duality is still valid (A(N)=N^B). | RESOLVED (proof + computation) |
| P7-2 | H | Homogeneous weight of R^m is not invariant under non-monomial GL_2(R). Distances are invariant only under monomial equivalence. | OPEN as a limitation (computed counterexample) |
| P7-3 | H | No quantum CSS code from an F_3-linear homogeneous Gray isometry (Theorem Q) for t≥2 (all m) and t=1 (m≤6). | Proved (t≥2), computed (t=1); non-additive isometries and non-Euclidean CSS not covered |
| P7-4 | H | Gray isometry R → F_3^18 (scale 12) exists and is verified; its image is not Euclidean-dual compatible (dimension). | RESOLVED (computed + dimension proof) |
| P7-5 | M | Homogeneous H1/H2/subadditivity verified for R only; general Honold-type theorem cited, not re-verified. | OPEN [L-unv] |
| P7-6 | M | Joshi et al. Theorem 15 (φ(C^{R⊥})=φ(C)^{R⊥}) not verified; their proof is terse. | OPEN |
| P7-7 | M | Novelty: all ingredients overlap with cited literature (Joshi 2026; Prakash et al. 2023/2025; Greferath–Schmidt-type Gray maps; MDPI 2026 Frobenius Gray map). Full texts not read except Joshi. | OPEN — gate NOT passed |
| P7-8 | M | CSS theorem (CRSS 1998 Thm 6) cited from memory, not re-checked. | OPEN [L-unv] |
| P7-9 | L | General k ≥ 3 for the asymmetry of B (c=−1) not computed; only k=2 verified. | OPEN |
| P7-10 | L | Hermitian dual of the twisted family not treated. | OPEN |
| P7-11 | L | Submodule generators not saved; only (dim, d_h) statistics. | OPEN |
| P7-12 | L | Bugs caught in this phase: H1 check on whole ideals (fixed); verify script convention v·T vs T·v (fixed); earlier intrinsic double-annihilator 13/959 (superseded). | CLOSED |
