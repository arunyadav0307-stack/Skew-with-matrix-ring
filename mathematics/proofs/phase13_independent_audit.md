# Phase 13 — Independent audit of Phase 12 (Task 1) and exact-versus-sampled status (Task 3)

Labels used: **PROVED** (hand proof), **EXACT COMPUTATION** (exhaustive, exact arithmetic),
**SAMPLED COMPUTATION** (random subset, not an optimum), **CONJECTURE**, **OPEN**, **DISCREPANCY** (error or
overstatement found in Phase 12).

Scope: Phase 12 commits 508c4f0 and 406b141. Phases 6–11 are unchanged. Nothing here is a manuscript.

## 0. Method

* `computations/python/phase13_ring_independent.py` re-implements R = A_k[z;τ]/(z²−1), τ(u)=cu, from the defining
  product rule (a1+b1 z)(a2+b2 z) = (a1a2 + b1τ(b2)) + (a1b2 + b1τ(a2)) z. It does **not** import the Phase 9–12
  code. Left ideals are enumerated **exhaustively** by closure under left multiplication by u and z (for m=2 the
  action is diagonal on R²). The σ-form is computed from σ(u)=u, σ(z)=z (anti-automorphism checked on random
  pairs), ε = coefficient of u^{k−1}z⁰. Splitting is tested convention-free as N·e ⊆ N with e=(1+z)/2.
* Frames are taken from `phase11_frames.py`; the frame condition MᵀM=G was re-checked for every frame used.
* Isotropic families and exact distances: `phase13_isotropic.py` (independent of Phase 11/12).

Results: `results/outer_twist/phase13_ring_independent.json`, `phase13_isotropic.json`, `phase13_orbit_check.json`.
Tests: `computations/tests/test_phase13.py`.

## 1. Item-by-item audit of Phase 12

| # | Phase 12 claim | Independent check | Verdict |
|---|---|---|---|
| 1 | Gram identical for c=±1 (permutation matrix) | Hand derivation: σ(u^{t'}z^{i'}) = z^{i'}u^{t'}; u^t z^i z^{i'} u^{t'} = c^{(i+i')t'} u^{t+t'} z^{i+i'}; ε picks t+t'=k−1 and i+i' even, where c^{even}=1 since c²=1. So B((t,i),(t',i')) = [t+t'=k−1][i=i'] per block, c-free. Independent code agrees for (p,k) ∈ {(3,2),(3,3),(5,2),(3,4)} and both c (`test_gram_matches_hand_derivation_for_both_twists`). | **PROVED and confirmed**. The Phase 12 test that checks this (`test_gram_identical...`) compares implementation output with itself and is weaker than the hand proof. |
| 2 | c=+1 ring splits; every left ideal split | For c=+1, z is central, so e=(1+z)/2 and f are central idempotents; N·e = e·N ⊆ N for every left ideal N. | **PROVED**. Independent code: all 8 dual-containing c=+1 ideals at (3,4,1) are split. |
| 3 | Parameter sets and counts | Independent enumeration (`phase13_ring_independent.json`): see Table 3.1. | **Confirmed** for all counts listed in Phase 12 (3,4,1: 12 vs 8; nonsplit 4 vs 0; (3,2,2): 35 vs 35 with 0 nonsplit; (3,2,1),(5,2,1),(3,3,1),(5,3,1): 3 each). |
| 4 | Four extra nonsplit ideals at (3,4,1) | Independent split test: nonsplit dual-containing ideals for c=−1 at (3,4,1) are exactly 4, each of dim 6; none coincides with a c=+1 ideal (test `test_split_convention_free_and_counts_3_4_1`). | **Confirmed**. |
| 5 | 400-frame comparison and key matching | `phase12_extra_classes.py` uses one frame list for both twists (correct). `phase12_compare.py` uses **one shared `random.Random` object** for the c=−1 and c=+1 runs, so the sampled frame lists for the two twists are different draws. | **DISCREPANCY (D1)**: the paired-sample claim holds only for `phase12_extra_classes` and `phase12_m2_split`, not for the d_max table in `phase12_compare.json`. The d_max equality is nevertheless exact by Theorem W (Section 3 below). |
| 6 | Equal d_max in all tested cases | Exact values (Section 4): every Phase 12 case has the same exact d_max for c=±1 because the families of codes coincide as sets (Theorem W). | **Conclusion confirmed; evidence was weaker than stated** (D1). Phase 12 labelled sampled results as sampled, which is correct. |
| 7 | 41 tests genuinely test mathematics | Full suite run: 41 passed. Audit of `test_phase12.py`: (a) `test_gram_identical...` compares implementation output with itself, plus a permutation check; it does not derive the Gram. (b) `test_c_plus_ideals_all_split_and_match_c_minus_split_part` uses the same `split_flag` helper as the script it tests, and hard-codes "4". (c) `test_m2_sigma_dual_all_split_small` hard-codes 35 and uses the Phase 9 `Setup`. Its checks are regression checks, not independent tests. | **DISCREPANCY (D2)**: the Phase 12 tests reproduce the implementation. Phase 13 adds independent tests (`test_phase13.py`). |

### Table 3.1 — independent enumeration (EXACT COMPUTATION)

| (p,k,m) | c | n | #left ideals | #dual-containing | dims of dual-containing ideals | #nonsplit |
|---|---|---|---|---|---|---|
| (3,2,1) | +1 | 4 | 9 | 3 | 2,3,3 | 0 |
| (3,2,1) | −1 | 4 | 13 | 3 | 2,3,3 | 0 |
| (5,2,1) | +1 | 4 | 9 | 3 | 2,3,3 | 0 |
| (5,2,1) | −1 | 4 | 17 | 3 | 2,3,3 | 0 |
| (3,3,1) | +1 | 6 | 16 | 3 | 4,5,5 | 0 |
| (3,3,1) | −1 | 6 | 28 | 3 | 4,5,5 | 0 |
| (5,3,1) | +1 | 6 | 16 | 3 | 4,5,5 | 0 |
| (5,3,1) | −1 | 6 | 40 | 3 | 4,5,5 | 0 |
| (3,4,1) | +1 | 8 | 25 | 8 | 4,5,5,6,6,6,7,7 | 0 |
| (3,4,1) | −1 | 8 | 61 | 12 | 4,5,5,6,6,6,6,6,6,6,7,7 | 4 (all dim 6) |
| (3,2,2) | +1 | 8 | 529 | 35 | (see JSON) | 0 |
| (3,2,2) | −1 | 8 | 961 | 35 | (see JSON) | 0 |

The dimension multiset of dual-containing ideals is the same for c=+1 and c=−1 in every case tested (for (3,4,1)
the c=−1 list has the four extra ideals of dimension 6).
**[CORRECTED in Phase 16 — the sentence above is wrong as to multisets.]** The dimension SETS agree in every tested
case; the multisets differ in (3,4,1), (5,2,2), (3,5,1), (3,6,1), (5,4,1). See `phase15_exact_counts.json` and
`audit/session3_final_report.md`, section 8.

### Discrepancy log (Phase 12)

* **D1 (sampling pairing).** `phase12_compare.py` draws frames for c=−1 and c=+1 from one shared RNG. The d_max and
  "frame-achiever" counts for the two twists are therefore from different samples. The table in
  `phase12_compare.json` and the note's §3 should not be read as paired. The "frame-achiever" counts are counts
  over the sampled frames, not global counts.
* **D2 (test strength).** As described in row 7. Phase 12 tests are regression checks; the independent Phase 13 tests
  supersede them as evidence of mathematical correctness, but the Phase 12 tests are retained unchanged.
* **D3 (script docstring).** `phase12_split_compare.py` says its distances use "same rng/seed as Phase 12". Its RNG
  is used only for the c=−1 extra ideals; no c=+1 distances are computed there.
* **D4 (explanation missing).** Phase 12 observed "no new keys" for the four extra ideals but did not identify why.
  Theorem W (Section 3) gives the reason: codes depend on the ideal only through its dimension.
* No numerical value in `phase12_compare.json`, `phase12_split_compare.json`, `phase12_extra_classes.json`,
  `phase12_m2_split.json` was found to be inconsistent with the independent enumeration.

## 2. What is exact and what is sampled in Phase 12

| Phase 12 case | Frame set in Phase 12 | Status | Exact d_max (Section 4) |
|---|---|---|---|
| (3,2,1) | all 1152 frames | EXACT COMPUTATION (1152 = |O_4^+(3)|) | 1 for r=1 |
| (5,2,1) | all 28800 frames | EXACT COMPUTATION (28800 = |O_4^+(5)|) | 2 for r=1 |
| (3,3,1) | 400 random | SAMPLED | 2 (r=2 and r=1) |
| (5,3,1) | 300 random | SAMPLED | 2 (r=2 and r=1) |
| (3,4,1) | 200 random | SAMPLED | 2 (r=3, r=2), 1 (r=1) |
| (3,2,2) | 200 random | SAMPLED | 2 (r=3, r=2), 1 (r=1) |

Here r = n − dim N is the dimension of the CSS dual D = C^⊥, and k = n − 2r. The Phase 12 sampled maxima coincide with
the exact maxima in every case. This is a fact about the exact family, proved in Section 3; it does not make the
sampled runs exhaustive.

## 3. Exact optimisation (Task 3)

Theorem W (PROVED; `phase13_equivalence_analysis.md`) says that for each dual-containing ideal N with dim N = δ,
the set of CSS duals {M N^B : M a frame} is the set of all totally isotropic r-subspaces of (F_p^n, standard form),
r = n − δ. Hence the exact maximum d over frames equals the maximum over all such subspaces, and that maximum is
computed by exhaustive enumeration of isotropic subspaces (EXACT COMPUTATION, `phase13_isotropic.json`):

| p, n | r | k = n−2r | #isotropic r-subspaces | exact d_max | #subspaces attaining d_max | #monomial classes (all / attaining) |
|---|---|---|---|---|---|---|
| 3,4 | 1 | 2 | 16 | 1 | 16 | 1 / 1 |
| 3,4 | 2 | 0 | 8 | undefined (no logical operators) | – | – |
| 5,4 | 1 | 2 | 36 | 2 | 24 | 2 / 1 |
| 3,6 | 1 | 4 | 112 | 2 | 32 | 2 / 1 |
| 3,6 | 2 | 2 | 280 | 2 | 160 | 2 / 1 |
| 5,6 | 1 | 4 | 806 | 2 | 320 | 4 / 1 |
| 5,6 | 2 | 2 | 4836 | 2 | 4080 | 6 / 4 |
| 5,6 | 3 | 0 | 312 | undefined | – | not classified |
| 3,8 | 1 | 6 | 1120 | 1 | 1120 | 2 / 2 |
| 3,8 | 2 | 4 | 36400 | 2 | 13440 | 4 / 1 |
| 3,8 | 3 | 2 | 44800 | 2 | 35840 | 2 / 1 |
| 3,8 | 4 | 0 | 2240 | undefined | – | not classified |

"Monomial classes" were computed for r ≤ 3 when p^{r²} ≤ 20000 (canonical form, Lemma E1 in the equivalence file);
(5,6, r=3) and (3,8, r=4) are not classified and k=0 there anyway. Counts of isotropic subspaces agree with the
standard formulas for orthogonal groups over F_3 and F_5 (e.g. 16 singular points and 8 maximal totally singular lines
for the plus-type form in dimension 4 over F_3; 112 singular points for the minus type in dimension 6 over F_3); these
are sanity checks, not part of the proof.

**Answers to the Phase 12 optimisation question.**
* Exact d_max is now known for every Phase 12 parameter set, for every dimension r that occurs (table above and
  Section 2). The Phase 12 values are the exact values.
* "Number of inequivalent codes": computed exactly for the families in the table (monomial classes of D, equal to the
  number of classes of C = D^⊥ by Lemma E0 in the equivalence file). Not computed for (5,6,r=3), (3,8,r=4) or for the
  full frame torsor of any n ≥ 6 in its own right.
* Frame count: exact for n=4 (1152 and 28800). For n = 6, 8 the torsor size |O_n(F_p)| is given by the standard
  order formula (not enumerated); it is about 2.6×10^7 for n=6, p=3 and about 4×10^13 for n=8, p=3. These numbers were
  not computed by enumeration.

## 4. Status summary

* Phase 12 numbers are reproduced by independent code, with one methodological discrepancy (D1) and one test-strength
  discrepancy (D2).
* The sampled comparisons of Phase 12 are now superseded by exact results for every parameter set listed above.
* The four extra nonsplit ideals are genuine (independent check), but they do not change the family of codes
  (Section 3 and equivalence file).
