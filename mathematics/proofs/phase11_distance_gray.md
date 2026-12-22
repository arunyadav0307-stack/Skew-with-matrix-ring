# Phase 11 — Distance discrepancy, metric/Gray compatibility, frame search

Labels: **PROVED**, **COMPUTED** (exact; script named), **SAMPLED**, **CONJECTURE**, **LITERATURE** (read in part; stated as such).
Earlier phases are unchanged. Corrections to earlier notes are in `audit/phase11_corrections.md`.

## 1. Resolution of the distance discrepancy (Task 1)

### 1.1 The two codes
Setting: n = 2km, F_p^n with the standard dot product; B_σ(x,y) = x G y^T (s=+1), with G blockwise the Gram of B_σ. Computed (Phase 10): G is a permutation matrix Π (involution). Let N be a left ideal with N^B ⊆ N, where N^B = {y : N G y^T = 0}.

* **Phase 6 code** (`outer_twist_quantum.py`, `results/outer_twist/quantum_css.json`): choose a **frame** M with MᵀM = G (found by greedy orthogonal-basis search from `diagonalize_symmetric`). The code is **C = M N** (columns M v, v ∈ N). PROVED: (MN)^{⊥,std} = M N^B, so C^⊥ ⊆ C, and the CSS code [[n, 2dim N − n, d]] has d = min wt(Mv) over v ∈ N \ N^B.
* **Phase 10 code** (`phase10_css_search.py`): C₁ = N, C₂ = ΠN in the **standard** coordinates; PROVED: C₂^{⊥,std} = Π N^{⊥,std} = N^B, so the condition is N^B ⊆ N, and d = min wt(v) over v ∈ N \ N^B (no frame M).

### 1.2 Relation (PROVED)
M is an isometry from (F_p^n, B_Π) to (F_p^n, std): M^T M = Π. Hence **C_Phase6 = M · C_Phase10** (with C_Phase10 = N and M acting on the standard basis). M is **not monomial**: a monomial M has MᵀM diagonal up to scaling, and Π is not diagonal for k ≥ 2. So the two codes are related by an F_p-linear isometry that is not a monomial map. The Hamming weight is preserved by monomial maps only. Therefore the two codes can have different distances; the discrepancy is exactly this.

### 1.3 Which transformation does what (PROVED)
* Ring-module isomorphism of the ideal N: preserves the module but not the coordinate weights.
* F_p-linear isometry M (any M with MᵀM = G): preserves the form and the CSS dual relation; changes weights in general.
* Monomial maps: preserve Hamming weight and the dual relation.
* The set of frames {M : MᵀM = G} is a torsor for O_n(F_p) (standard orthogonal group): M' = QM with Q ∈ O_n(F_p). So the admissible quantum codes from the ring data are {Q·M N : Q ∈ O_n(F_p)}.

**Consequence.** The quantum distance is **not** a ring-level invariant. It is a function of the frame M modulo monomial maps. The physically meaningful statement is: the best distance achievable over admissible frames, and the distance in a stated frame. The earlier single-number claim "d = 1" (Phase 10) is a statement about the standard-coordinate code (no frame), not about all admissible codes.

### 1.4 Is [[4,2,2]]_5 valid? (COMPUTED + PROVED)
Yes. `computations/python/phase11_verify.py` recomputes it from scratch: frame M found by random search (seed 1), code C = MN, stabilizer S = {X(c)Z(c') : c,c' ∈ C^⊥} with C^⊥ computed by nullspace of the generator matrix (not by the N^B formula), and distance by full enumeration of the symplectic normalizer N(S) over all 5^8 Paulis. Result: dim C = 3, dim C^⊥ = 1, C^⊥ ⊆ C, k = 2, d = 2. So the Phase 6 value **[[4,2,2]]_5 is correct** for that frame. It is not an artifact. [[4,2,2]]_5 meets the quantum Singleton bound d ≤ (n−k)/2 + 1 = 2, so it is quantum MDS (known family; not novel).

### 1.5 Frame dependence (COMPUTED)
`phase11_frames.py` (`results/outer_twist/phase11_frames.json`):
| (p,k,m) | dim N | frames | distance over frames |
|---|---|---|---|
| (3,2,1) | 3 | all 1152 | max 1 |
| (5,2,1) | 3 | all 28800 | min 1, **max 2**; 19200 frames give d=2 |
| (3,3,1) | 4,5 | 400 sampled | max 2 |
| (5,3,1) | 4,5 | 400 sampled | max 2 |
| (3,2,2) | 4..7 | 400 sampled | max 2 for dim 5 and 6; max 1 for dim 7 |
The identity-frame (Phase 10 standard coordinates) gives d = 1 in every case.

## 2. Metric and Gray compatibility (Task 2)

### 2.1 Metrics in play
* **Hamming weight** on F_p^n: the metric of the qudit CSS code (preserved by monomial maps).
* **Homogeneous weight** on R (Phase 7): w(x) = 1 − avg_{u∈U} χ(xu), values {0, 3/4, 1, 3/2}; PROVED properties 1–6; computed.
* **Lee-type**: not applicable (p odd, no Z_4-type structure; no separate Lee weight was defined).

### 2.2 Gray map (Phase 7)
An F_3-linear map φ : R → F_3^{18} (generator G_Gray in `phase7_gray_verify.json`) satisfies wt_H(φ(x)) = 12 · w(x) on all 81 elements (COMPUTED, exact). It is an isometry up to scale for the homogeneous weight.

### 2.3 Obstruction (PROVED, coordinate-free)
Let φ : R^m → F_p^L be an injective F_p-linear map with wt_H(φ(x)) = D·w(x). Phase 7 proved the averaging identity: D = 4t and L = 6tm for some integer t ≥ 1.
For any CSS code built from the Gray image of left submodules C_1, C_2 ⊆ R^m, dim_{F_p} φ(C_i) ≤ dim_{F_p} R^m = 4m. The quantum dimension is k = dim C_1 + dim C_2 − L ≤ 8m − L.
* For t ≥ 2: L = 6tm ≥ 12m, so k ≤ −4m < 0. **Impossible.** (PROVED.)
* For t = 1: L = 6m, k ≤ 2m. Phase 7 MacWilliams computation shows t = 1 is infeasible for m ≤ 6 (COMPUTED, not a proof for all m).
So **no homogeneous-Gray CSS construction from R-ideals gives a stabilizer code** with t ≥ 2, and none is known for t = 1 (computed for m ≤ 6). This recovers Phase 7 Theorem Q by a counting argument.

**Scope of this obstruction.** It applies to the homogeneous isometry on R. It does **not** apply to Joshi–Patel–Prakash's Lee-type map, which is dimension-preserving (F_{27}^{3k} has F_3-dimension 9k = dim_{F_3} S per symbol) and therefore has no length expansion. Their map is not an isometry for the homogeneous weight of R (their own Remark 2 notes θ(C^⊥) ≠ θ(C)^⊥ in general).

### 2.4 Does the Gray image preserve dual containment? (PROVED: no, for the ring-level annihilator)
Phase 7 proved φ(A(N)) ≠ φ(N)^{⊥E} for A = intrinsic annihilator. Combined with 2.3, the image of an R-dual-containing pair is not a Euclidean dual pair in F_3^{18m}. **The Gray image is not a stabilizer code in the claimed alphabet**: the counting above shows the image has too small dimension for any quantum parameter.

## 3. Nontrivial quantum-code search (Task 3)
Scripts: `phase11_frames.py` (exhaustive n=4, sampled n≥6), `phase11_search_k4.py` (p=3, k=4, sampled), `phase11_verify.py` (independent recomputation).

Verified codes (recomputed by independent method; see `results/outer_twist/phase11_verify.json`):

| code | source | verification | status |
|---|---|---|---|
| [[4,2,2]]_5 | (5,2,1), dim N = 3, frame M | full symplectic enumeration over 5^8 Paulis | **verified, d=2, quantum MDS** |
| [[6,2,2]]_3 | (3,3,1), dim N = 4, frame M | full symplectic enumeration over 3^12 Paulis | **verified, d=2** |
| [[8,4,2]]_3 | (3,2,2), dim N = 6, frame M | normalizer X(a)Z(b), a,b ∈ C (exact) | **verified, d=2** |

Additional sampled d=2 candidates (from `phase11_search_k4.json`, frames SAMPLED, not individually re-verified in an independent run): (3,4,1), dim N = 6 → [[8,4,2]]_3 (ideals 1–7; up to 60 of 150 frames give d ≥ 2), dim N = 5 → [[8,2,2]]_3 (ideals 8,9). Dim N = 7 (k = 6): best distance 1 in all sampled frames.

**No d ≥ 3 code was found** (best distance 2 in every search). These are not exhaustive searches over all Euclidean frames for n ≥ 6, so d ≥ 3 is not excluded.

**Comparison.** [[4,2,2]]_5 is MDS and therefore optimal for its parameters. For [[6,2,2]]_3 and [[8,4,2]]_3 no comparison with published tables was made in this phase, so no optimality claim is made.

**Parameters do not depend on arbitrary choices?** They depend on the frame M, as shown in 1.5. A parameter is reported only for a specified frame, and the frame-set maximum is reported separately.

## 4. Classification theorem and unit-splitting (Task 4)
* The m=1 unit-splitting conjecture (Phase 10, Conjecture U) remains **OPEN**. I did not find a proof in this phase. No new computation was run for it; the Phase 10 evidence stands: exhaustive for (p,k) ∈ {(3,2),(5,2),(7,2),(3,3),(5,3),(3,4)}.
* Orbit classification completeness: the invariant (radical dims and z-eigendims per layer) separates the computed orbits exactly, so it is a complete invariant in those cases. Completeness in general depends on Conjecture U (Phase 10 conditional theorem).

## 5. Novelty (Task 5)
* **Joshi, Patel, Prakash (QIP 2026)**: full text read in an earlier phase (Phase 7). Cyclic (untwisted) codes over M_3(F_p[u]/(u^k)); Lee-type Gray map dimension-preserving; quantum codes via the Gray image. Overlap: the untwisted case is their setting (Theorem R in this project). Not covered by them: the twisted c = −1 σ-form, the frame-dependence analysis, and the homogeneous-weight obstruction in 2.3 (which concerns a different Gray map).
* **Skew constacyclic codes over non-chain rings (Entropy 2023, DOI 10.3390/e25030525)**: read in part (introduction and preliminaries of the MDPI page). Ring F_q[v]/(v²+1) (commutative, non-local); Euclidean and Hermitian LCD codes; EAQECCs with maximal entanglement from Hermitian LCD codes via a Gray-type map Φ. Overlap in method (LCD/hull duals and Gray images), not in ring or matrix structure. Its LCD-to-EAQECC route is not used here.
* **Quantum codes from Euclidean hulls (Springer QIP 2024, DOI 10.1007/s11128-023-04240-6)**: search snippet only; not read in full. Overlap in general method: hull-based CSS constructions over non-chain rings. The frame-optimisation over O_n(F_p) is not, to my knowledge in what I read, part of that literature, but this is not verified.
* **Gray maps and homogeneous-weight duality (Honold, Greferath et al.)**: referenced in earlier phases; not re-read in this phase. The counting obstruction in 2.3 is elementary and appears to be standard (dimension counting for CSS), so it is not claimed as new.

**What the current framework adds (provisional):** (i) an explicit description of the frame ambiguity for CSS codes from σ-dual-containing ideals of the outer-skew matrix ring, with the quantum distance as a function of the frame; (ii) verified d=2 CSS codes from these ideals ([[4,2,2]]_5, [[6,2,2]]_3, [[8,4,2]]_3) and sampled d=2 at (3,4,1). **These are standard parameter sets, not new codes**, and the construction does not beat untwisted codes in this data.

## 6. Final decision
1. **Resolution**: the Phase 6 [[4,2,2]]_5 is valid. The Phase 10 d=1 is the identity-frame (standard-coordinate, Π-form) code. The two codes are related by a non-monomial F_p-isometry M with M^TM = Π. Distance depends on the frame, not only on the ring data.
2. **Metric framework**: qudit Hamming weight in an orthonormal frame, modulo monomial maps. Frames form an O_n(F_p)-torsor.
3. **Quantum candidates**: [[4,2,2]]_5, [[6,2,2]]_3, [[8,4,2]]_3 verified; [[8,2,2]]_3 and [[8,4,2]]_3 sampled. No d ≥ 3 found.
4. **Gray map**: no stabilizer code from the homogeneous Gray map for t ≥ 2 (PROVED by dimension counting); t = 1 computationally infeasible for m ≤ 6.
5. **Novelty**: low. The verified codes are standard CSS parameters. The construction is a valid but not superior route.
6. **Decision: MODIFY.** Keep the frame-based CSS framework as a tool. Do not present the parameters as new.
7. **Next phase (mathematically justified)**: determine whether the frame-optimised distance can exceed the untwisted (c=+1) value at the same (p,k,m). The comparison is fair only if both use the same frame optimisation (max over O_n(F_p)-frames), which has not been computed for c=+1. If the twisted maximum does not exceed the untwisted maximum, STOP the quantum line and report it.

## Honesty notes
* Sampled frame searches are labelled SAMPLED; no optimality over frames is claimed for n ≥ 6.
* No manuscript drafted. No Q1 claim. No new literature claims beyond what was read.
