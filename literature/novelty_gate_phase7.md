# Phase 7 Steps 6–7: comparison with Joshi–Patel–Prakash (2026) and the novelty gate

Labels: [P] proved here; [C] computed; [L-read] read in full text from the uploaded PDF (`/tmp/arena-coding-uploads/s11128-026-05230-0 (3).pdf`, 30 pages, QIP 25:207, DOI 10.1007/s11128-026-05230-0); [L-snip] search-snippet metadata only, not read in full; [L-unv] cited from memory or from a reference list, not verified.

## Step 6: comparison with Joshi, Patel, Prakash (2026) [L-read]

What the paper does (from the full text read in this phase):
- Ring: S = M_3(F_p + uF_p + … + u^{k−1}F_p), u^k = 0; examples p = 3 with F_27 and p = 5 with F_125, and p = 2 with F_8 for other parts.
- Classical structure: cyclic codes of length n over S via ideals ⟨u⟩f, ⟨v⟩f, ⟨u+vη_1+v²η_2⟩f (Theorems 5–11), Euclidean dual (§4.2) and Hermitian dual (§4.3), with the dual-size formula for |C^⊥| (Theorems 8, 12).
- Lee-type Gray map θ: R → F_{p^3}^{3k} (§2.1, Theorem 1), F_{p^3}-linear, distance-preserving for their Lee-type weight; the paper states that θ does not satisfy θ(C^{R⊥}) = θ(C)^{R⊥} (Remark 2), which is why they introduce a second map.
- New inner product (§6.1, Remark 2): ⟨a,b⟩_R = Σ_i a_i b_{n−1−i} on S^n, dual C^{R⊥} = {b : ⟨a,b⟩_R = 0 in S for all a ∈ C}. Lemma 1: nondegeneracy (for each nonzero x one finds y with ⟨x,y⟩_R ≠ 0, taking y = unit at the mirror position).
- Dual-containing conditions via self-reciprocal factorization (Theorem 13, Theorem 16).
- Gray maps φ_1 (k = 3, S → F_27^9) and φ_2 (k = 2, S → F_27^6) (§6.2), with Theorem 14 (φ(C) linear over F_27, length 3kn, distance-preserving for their weight) and Theorem 15 (φ(C^{R⊥}) = φ(C)^{R⊥}).
- CSS: Lemma 3 [12, Thm 3]: C_2^⊥ ⊆ C_1 gives [[n, K_1+K_2−n, d]] with d = min wt(C_1 \ C_2^⊥ ∪ C_2 \ C_1^⊥).
- Tables of AMDS/best-known classical codes and quantum codes (Table 4 and §7).

Our assessment of Theorem 15 (not independently verified): the proof is case-by-case on the Gray-image coordinates, with the claim that every summand r_i w_j is nonzero when d_i c_j ≠ 0. As written it is terse and does not visibly establish the equality for all codes; we did not check it in full. We treat their CSS claims as **[L-read], unverified**.

### Overlap table

| Aspect | Joshi et al. 2026 | This project (Phase 6–7) | Overlap |
|---|---|---|---|
| Ring | S = M_3(A_k), A_k = F_p[u]/u^k | R = A_k[z;τ_c]/(z²−1) (coefficient ring of the outer twist; Theorem O1 reduction) | Exact for c = 1 (untwisted), since Theorem R (Ad(P) inner) gives ordinary cyclic codes over M_3(A_k). The twisted c = −1 family is not in their paper. |
| Module setting | cyclic codes of length n over S; ideal decomposition | left R-submodules of R^m (m = 1, 2; n = 2) | Same kind of object; different parameter ranges |
| Gray map | Lee-type θ into F_{p^3}^{3k}, plus φ_1, φ_2 into F_27 | F_3-linear isometry R → F_3^{18} for the homogeneous weight scaled by 12 (computed) | Same genre (Gray map to a finite field); different ring and different weight. Our map is not theirs. |
| Inner product | ⟨a,b⟩_R = Σ a_i b_{n−1−i} (S-valued) | A(N) = {y : Σ x_j y_j = 0 in R}; reversal is a relabeling | The same S-valued (= 0) annihilator up to coordinate reversal (c = 1). Our nondegeneracy statement is stronger: B = ε(·) and Lemma 1 (Frobenius property of ε) giving double annihilator and dimension count. |
| Duality | Euclidean, Hermitian, and the reversed ⟨·,·⟩_R | Frobenius duality via ε and B; Euclidean CSS via B_σ (congruent to I) | Partial. Hermitian not treated here. |
| Classical parameters | tables (Table 1, 2, 3...) | homogeneous (dim, d_h) supports; no table comparison | Not compared numerically |
| Quantum | CSS over F_27 from φ_1, φ_2 images | CSS over F_3 in M-coordinates (Phase 5); Gray route impossible (Theorem Q) | Different. Our no-go concerns only F_3-linear homogeneous isometries on R^m. |

Exact overlaps found: (1) the untwisted ring and cyclic-code setting (c = 1), which is their setting; (2) the S-valued annihilator with reversed index; (3) the general pattern "non-degenerate inner product + Gray map + CSS" (also in Prakash–Patel–Islam, arXiv:2305.10404, for F_qR-skew codes). We have not reproduced their tables or Theorem 15.

## Step 7: literature novelty assessment

### Search log (this phase)
- web_search (homogeneous weight, Gray map, Frobenius non-chain rings): results include arXiv:1708.05333 [L-snip] (Z_4+uZ_4 and Z_8+uZ_8: homogeneous weight, isometries to binary Hamming, some non-linear); Filomat 31:4 (2017) 885–897, DOI 10.2298/FIL1704885Y [L-snip] (R_k = F_2+uF_2+vF_2+uvF_2-type rings, homogeneous weights, binary Gray isometries); arXiv:2512.02149 [L-snip] (chain ring homogeneous weights; cites Greferath–Schmidt 1999 for Gray maps on chain rings; isometry statement); MDPI Mathematics 14(17):3150 (2026) [L-snip] (codes over a Frobenius ring T = R + rR + sR + rsR via idempotent decomposition; Gray map Φ: T → R^4 with bijectivity and distance preservation; binary, p = 2 only).
- web_search (quantum codes from skew/matrix-ring codes): Joshi et al. 2026 (Springer page) [L-snip]; arXiv:2305.10404 Prakash–Patel–Islam (F_qR-skew cyclic codes, non-degenerate inner product, Gray map, CSS) [L-snip]; Tang–Zhu–Kai et al. QIP 15 (2016) 4489–4500 (dual-containing cyclic codes over finite rings; Gray map, CSS) [L-snip]; Prakash–Patel–Islam IJTP 2022 (f,σ,δ)-skew polycyclic codes over F_q+uF_q (quantum codes via Gray images) [L-snip].
- Earlier phases: Prakash–Verma–Singh QIP 2023 (skew constacyclic codes over a non-chain ring; quantum and LCD codes) [L-snip]; Islam–Prakash–Bhunia JDMSC 2024 (cyclic codes over M_3(F_p)) [L-snip]; Patel–Joshi–Prakash IWSDA 2025 (codes over F_{p^3} from cyclic codes over M_3(F_p+uF_p+u²F_p)) [L-snip, from Joshi's reference list].

No source was read in full apart from Joshi et al. The snippets are metadata-level. Our novelty judgement is therefore provisional and must be re-checked with full texts before any claim.

### Gate decision

**Novelty gate: NOT PASSED.** Reasons, each separately:
1. The untwisted family (c = 1) is the setting of Joshi et al. (2026) (Theorem R), so it is not new.
2. The twisted family (c = −1) shows no classical parameter advantage over the untwisted one in the homogeneous metric at m ≤ 2 (identical (dim, d_h) supports; counts depend on the number of submodules, which differs). The metric is not invariant under GL_m(R), so no invariant advantage can be claimed.
3. The quantum route via a homogeneous Gray image is impossible for F_3-linear isometries (Theorem Q; t = 1 excluded by MacWilliams for m ≤ 6, and t ≥ 2 excluded by dimension). Quantum codes in the M-coordinates (Phase 5) are valid CSS codes but are not intrinsic, because their weights depend on the coordinates.
4. The duality framework (Frobenius form, A(N), reversed index, Gray plus CSS) is a recognized pattern in the cited literature. The contribution beyond it (Prop A, Theorem Q) is a small, self-contained obstruction, not a new construction.

Status label per the brief's rubric: **POTENTIAL NOVELTY NOT ESTABLISHED** (from the four allowed labels: MATHEMATICALLY VERIFIED AND PROMISING; VERIFIED WITH LIMITATIONS; POTENTIAL NOVELTY NOT ESTABLISHED; NO VIABLE CONSTRUCTION FOUND). The verified results are real but do not yet form a novel construction. A narrower label, VERIFIED WITH LIMITATIONS, applies to the verified facts (annihilator duality, Gray isometry at scale 12, the Theorem Q no-go); the novelty question is open.

Stop: no manuscript is written. The brief says not to write a polished manuscript until the novelty gate passes.

### Research directions (ranked)

| # | Direction | Mathematical feasibility | Likely novelty | Computational tractability | Notes |
|---|---|---|---|---|---|
| A | General no-go/characterization: when does a finite Frobenius (non-local) ring admit an F_p-linear homogeneous Gray isometry whose image supports a Euclidean CSS pair? Prove the averaging and dimension constraints for all R^m and classify scales; test on R and Joshi's S. | High (the averaging and dimension arguments are elementary; Theorem Q generalizes) | Medium; must check against Honold/Greferath literature, which may already contain parts | High (exact MacWilliams and averaging checks are cheap) | Recommended next step: it tests the central claim of the Joshi-type approach with a clean exact criterion. |
| B | Enumerate and classify left submodules of the outer-twisted ring R_n = A_k[z;τ_c]/(z^n−1) for n = 2, 4 and small p, k; prove a count formula distinguishing c = ±1 (observed 959 vs 527 for m = 2, k = 2, p = 3) | Medium–high | Medium (classification for the outer twist appears not to be in the literature found) | Medium (enumeration grows quickly with m, k) | Pure algebra; low coding payoff unless tied to parameters. |
| C | Non-additive isometries and alternative qudit alphabets (e.g. residue-field or trace-Hermitian duals over F_9 or F_{p^{2k}}) | Low–medium (no established framework here) | Unknown | Medium | Speculative; would need a new weight and a Hermitian-type CSS theorem. |
| D | Stop the twist-based program; document the negative results as a short note | High | Low as a standalone | Trivial | Fallback if A does not yield a new theorem. |

Recommendation: direction A. It produces a precise, checkable criterion (averaging, dimension, MacWilliams) that is self-contained for R and transfers to Joshi's S as a test case. Its novelty is open and must be checked against the Honold/Greferath theory of homogeneous weights and Gray maps for Frobenius rings before any further claim. The twist itself does not currently show an invariant advantage.

## Items to verify before any further claim
- Full text of arXiv:1708.05333, Filomat 2017, MDPI 2026 (idempotent Gray map), and Honold's characterization of homogeneous weights (not yet read).
- Joshi et al. Theorem 15 (φ(C^{R⊥}) = φ(C)^{R⊥}) and Lemma 3 reference [12, Theorem 3] (not verified).
- The CSS theorem source (Calderbank–Rains–Shor–Sloane 1998, Thm. 6) [L-unv].
- Whether the Joshi et al. classical tables (Table 1–3) contain any of our computed codes (no table comparison done).
