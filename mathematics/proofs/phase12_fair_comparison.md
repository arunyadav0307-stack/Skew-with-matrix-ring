# Phase 12 — Fair comparison of twisted (c=−1) and untwisted (c=+1) sigma-dual CSS codes

Labels: **PROVED**, **COMPUTED** (exact), **SAMPLED** (random frames), **LITERATURE** (read in part).
Phase 6–11 artifacts are unchanged.

## 1. Audit of the Phase 11 frame construction (Task 1)

**1.1 Sigma-Gram (PROVED, c-independent).** Take s=+1, σ(u)=u, σ(z)=z. Then σ(u^{t'}z^{i'}) = c^{i't'} u^{t'} z^{i'} (since z^{i'}u^{t'} = c^{i't'}u^{t'}z^{i'}). For basis elements,
u^t z^i · σ(u^{t'} z^{i'}) = c^{(i+i')t'} u^{t+t'} z^{i+i'}, and ε picks the coefficient of u^{k−1}z^0. Hence
B_σ(u^t z^i, u^{t'} z^{i'}) = c^{(i+i')t'} · [t+t' = k−1] · [i+i' even].
Since c² = 1 and i+i' even forces c^{(i+i')t'} = 1, the Gram matrix is **the same for c = ±1**: the permutation matrix Π with (i,t) ↔ (i, k−1−t). Verified computationally (`phase10_sigma_audit.py`, `test_phase12.py`).

**1.2 Frame condition (PROVED).** A frame is M ∈ GL_n(F_p) with MᵀM = G. Any two frames satisfy M' = QM with Q = M'M^{−1} ∈ O_n(F_p) (since Qᵀ Q = I). Conversely every such Q gives a frame. So the frame set is an O_n(F_p)-torsor, and the codes {MN} are exactly the images under O_n(F_p).

**1.3 Sigma-dual containment (PROVED).** N^B := {y : N G yᵀ = 0}. Dual containment N^B ⊆ N is the stated condition; it depends only on G and N.

**1.4 CSS construction (PROVED).** For C = MN (columns Mv, v ∈ N): (MN)^{⊥,std} = M N^B. So C^⊥ ⊆ C, the CSS code has k_Q = 2 dim N − n and d = min wt(Mv), v ∈ N∖N^B.

**1.5 Quantum dimension and distance (COMPUTED, independent).** Phase 11 `phase11_verify.py` recomputed [[4,2,2]]₅, [[6,2,2]]₃, [[8,4,2]]₃ independently (full symplectic normalizer for n ≤ 6; exact X(a)Z(b) enumeration for n = 8). All agreed.

**1.6 Monomial versus non-monomial (remark, consistent with Phase 11 §1).** Monomial maps (permutations times diagonal units) preserve Hamming weight. A frame change Q ∈ O_n(F_p) preserves the standard form but generally not the weight, so frame choice can change d. Equivalence used for classes is monomial equivalence; the O_n(F_p)-orbit is a coarser grouping and is not claimed to be a monomial-equivalence invariant.

## 2. Fair comparison (Task 2)
Fixed for both c: F_p, n = 2km, the same form G (identical, §1.1), CSS convention C₁ = C₂ = MN, Hamming metric, monomial equivalence for classes, and the same frame-search procedure (exhaustive for n = 4; SAMPLED for n ≥ 6, using the same random seed for both c — valid because G is identical).

## 3. Exact maximum-distance search (Task 3)
Script `phase12_compare.py`, results `results/outer_twist/phase12_compare.json`.

| p | k | m | n | frames | ideals (σ-dual) c=+1 / c=−1 | d_max c=+1 | d_max c=−1 | frame-achievers at d_max (c=+1 / c=−1) |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | 1 | 4 | all 1152 (exh.) | 3 / 3 | 1 | 1 | 2304 / 2304 |
| 5 | 2 | 1 | 4 | all 28800 (exh.) | 3 / 3 | 2 | 2 | 38400 / 38400 |
| 3 | 3 | 1 | 6 | 400 (SAMPLED) | 3 / 3 | 2 | 2 | 444 / 451 |
| 5 | 3 | 1 | 6 | 300 (SAMPLED) | 3 / 3 | 2 | 2 | 494 / 502 |
| 3 | 4 | 1 | 8 | 200 (SAMPLED) | 8 / 12 | 2 | 2 | 546 / 820 |
| 3 | 2 | 2 | 8 | 200 (SAMPLED) | 35 / 35 | 2 | 2 | 2606 / 2710 |

Quantum dimensions and distance distributions per ideal are in the JSON (`per_ideal`, `distance_histogram`). The achiever counts are over the frames tested, so for SAMPLED rows they are not global counts.

"Number of inequivalent quantum codes": **not determined.** The available invariant is the tuple (k_Q, d, weight enumerator of C, weight enumerator of C^⊥). It is monomial-invariant and necessary for equivalence, not sufficient. Counts of distinct invariant tuples per (k,d) are recorded in the JSON (`weight_classes_by_dk`); these are upper bounds on classes only in the sense that equal tuples do not prove equivalence.

## 4. Intrinsic advantage test (Task 4)

**Proposition A (COMPUTED for tested cases; general proof NOT established).** For m = 1, the split sigma-dual-containing ideals of R₊ and R₋ coincide as subsets of F_p^{2k}, with identical Gram G (`phase12_split_compare.json`: common_ideals_as_subsets = c_plus count for (3,2),(5,2),(3,3),(5,3),(3,4)). Plausible mechanism (not proved here): split ideals are sums of u^a A e and u^b A f, and the Gram and ideal conditions are checked through the same coordinates for both c. A general proof must be given before this is stated as a theorem.

**Theorem B (PROVED).** For c=+1 every left submodule of R₊^m is split: e and f are central in R₊ (z commutes with A), so N = eN ⊕ fN. Hence the twisted construction can differ from the untwisted one only through nonsplit ideals. Corollary (PROVED from the above): an intrinsic advantage requires a nonsplit σ-dual-containing ideal for c=−1.

**COMPUTED consequences.**
* Nonsplit σ-dual-containing ideals for c=−1 occur only in the computed range at (p,k,m)=(3,4,1): 4 ideals of dimension 6 (`phase12_split_compare.py`). None for (3,2,1), (5,2,1), (3,3,1), (5,3,1), (3,2,2) (exhaustive over ideals).
* For those 4 ideals, and for all c=−1 dual-containing ideals at (3,4,1), the invariant keys over the SAMPLED frame set (same seed for both c) equal the c=+1 keys exactly: 8 keys each, none new (`phase12_extra_classes.json`).
* At (3,2,2) (m=2, exhaustive over ideals): all 35 σ-dual-containing ideals are split for both c; the key sets coincide (`phase12_m2_split.json`).

**Verdict (Task 4).** No intrinsic advantage is observed: the d_max values agree in every case, the invariant key sets coincide, and the only candidates that could differ (nonsplit σ-dual ideals) occur only at (3,4,1) and yield the same keys. The frame optimisation changes the embedding but, in the tested cases, does not create a new invariant class.

*Caveat:* the (3,4,1) and m = 2 comparisons are SAMPLED over frames. An advantage realised only by an unsampled frame cannot be excluded there.

## 5. Literature (Task 5)
* **Joshi, Patel, Prakash (QIP 2026)** — full text read in an earlier phase. They work with untwisted cyclic codes over M₃(A_k), a Lee-type dimension-preserving Gray map, and quantum codes from the Gray image. Their untwisted setting coincides with R₊ here. Their code parameters are not compared class-by-class in this phase; the present comparison is on the CSS side without a Gray map.
* **Euclidean-hull / LCD quantum codes** and **skew-constacyclic over non-chain rings (Entropy 2023)** — partially read (Entropy: introduction and preliminaries) in Phase 11; the Euclidean-hull QIP 2024 paper was not read in full in this phase. No equivalence-class comparison with those papers was made, so no claim of overlap at the level of codes is made.
* Overlap at the level of method: frame-based CSS (dual-containing codes with a Euclidean structure) is standard CSS theory.

## 6. Decision (Task 6)
1. **Comparative results:** Theorem B (PROVED): c=+1 has only split ideals, so differences can come only from nonsplit c=−1 ideals. Proposition A (COMPUTED in tested cases, not proved in general): split codes coincide for c=±1.
2. **Computed tables:** §3 and the JSON files.
3. **Strongest counterexample to an advantage:** none. The only candidate advantage (nonsplit c=−1 ideals at (3,4,1)) gives no new invariant key on the sampled frames.
4. **Inequivalent codes:** not classified; invariant tuples recorded.
5. **Literature:** no evidence that the twisted case gives a new code family; novelty of the framework is low.
6. **Decision: STOP the quantum-advantage line** (recommended), keeping the structural results (splitting = gluing; Gram identity; Theorems A, B) as a documented negative result. The "CONTINUE" option would require an invariant that separates nonsplit c=−1 ideals from every split c=+1 ideal under O_n(F_p)-orbits; none was found.
7. **If CONTINUE were chosen:** the precise needed invariant is the O_n(F_p)-orbit of the pair (N, G) — equivalently the isometry class of (N, B_σ|_N) together with the position of N^B — for nonsplit ideals of R₋^m with m ≥ 2 (not yet computed beyond m=2, k=2).

## Honesty notes
* SAMPLED frame sets are labelled; no optimality over all frames is claimed for n ≥ 6.
* No manuscript drafted. No Q1 claim. No new quantum-code parameters claimed beyond those verified in Phase 11.
