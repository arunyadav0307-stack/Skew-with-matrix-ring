# Phase 15: exact answer for dimensions 6 and 7, c = −1, (p,k,m) = (3,3,2)

Labels: PROVED / EXACT COMPUTATION (exhaustive, validated) / CONJECTURE / OPEN.

## 1. Exact algebra (Task 1)
- A = F_p[u]/(u^k), p odd, c ∈ {+1,−1}. R_c = A[z;τ_c]/(z²−1), τ_c(u) = c·u, so z u = c u z (zu^t = c^t u^t z).
  Verified (phase15_ring_export.py → phase15_ring_checks): z² = 1, zu = c·uz, associativity on 400 random triples,
  σ anti-automorphism on 400 random pairs, for every (p,k,c) used.
- Module: R_c^m is a LEFT R_c-module with DIAGONAL action r·(x_1,…,x_m) = (r x_1,…,r x_m). Left submodules are subspaces
  closed under the left action of the basis monomials. (This is the object enumerated in Phases 9–14. It was not changed.)
  Note: the componentwise product is NOT the ring structure; only the module action is componentwise.
- Field and dimension: all dimensions are F_p-dimensions. For (3,3,2): R^2 has F_3-dimension 2km = 12.
- Duality: σ-form B(x,y) = Σ_j ε(x_j σ(y_j)), σ(u)=u, σ(z)=z (anti-automorphism), ε(u^t z^i) = [t=k−1][i=0].
  Gram matrix G with B(x,y)=x G yᵀ. Dual N^B = {w : x G wᵀ = 0 ∀x∈N}, dim N^B = 12 − dim N.
- Dual-containing (CSS convention): N^B ⊆ N (i.e. C^⊥ ⊆ C). Consequence (PROVED): dual-containing N has dim N ≥ 6, so
  dimension 6 is the self-dual dimension and dimension 7 is the next possible.
- Basis (a convention, not a ring change). Phase 12/13 use the basis u^t z^i; the export uses z^i u^t. They differ by the
  diagonal ±1 matrix D = diag(c^{ti}). In the u^t z^i basis the Gram matrix is **identical for c=+1 and c=−1 in every
  tested case** (phase15_basis_uz.json, 12 cases; this confirms the Phase 12 claim in its own basis). In the z^i u^t basis it
  is not. Dual-containment counts are basis-independent (checked at (3,3,2), §4).
- det G = 1 mod p in every tested case, so G is isometric to the standard form and frames M with MᵀM = G exist (needed for Theorem W).
- Model caveat (inherited, not re-derived here): the identification of codes over M_m(A_k) with left submodules of R^m
  (Phases 7–14) is kept as a model assumption; this phase does not re-prove it.
- Nothing from the c=+1 decomposition (Phase 14) is used for c=−1. The c=−1 ring is noncommutative (zu = −uz).

## 2. Exhaustive search (Task 2)
Method (phase15_enum.c, C, exhaustive):
1. Cyclic submodules: for each of the 3^12 = 531,441 vectors v, the span of {b·v : b basis monomial of R}; deduplicate
   by RREF. Result for c=−1: 3,336 nonzero cyclic submodules.
2. All submodules: BFS starting from 0, adding each cyclic submodule to each found submodule (sum), deduplicating by RREF.
   Completeness: every submodule is a finite sum of cyclic submodules, and every partial sum is a submodule of smaller or equal
   dimension, so BFS from 0 reaches every submodule. For a dimension cut-off D, all submodules of dimension ≤ D are reached.
3. Dual-containment: N^B ⊆ N, computed as a nullspace of N G and tested by rank.

Run: `/tmp`-built binary from computations/python/phase15_enum.c on results/outer_twist/phase15_input_p3_k3_m2_c{m1,p1}.txt
with cut-off 12 (full lattice). Summaries: results/outer_twist/phase15_enum_summaries/full_p3_k3_m2_c{m1,p1}_summary.txt.

### Results (exact, full lattice; all submodules)
| dim | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c=−1: submodules | 1 | 8 | 90 | 392 | 1347 | 2192 | 3444 | 2192 | 1347 | 392 | 90 | 8 | 1 |
| c=−1: dual-containing | 0 | 0 | 0 | 0 | 0 | 0 | **0** | **0** | 1 | 8 | 18 | 8 | 1 |
| c=+1: submodules | 1 | 8 | 42 | 184 | 515 | 1152 | 1972 | 1152 | 515 | 184 | 42 | 8 | 1 |
| c=+1: dual-containing | 0 | 0 | 0 | 0 | 0 | 0 | **0** | **0** | 1 | 8 | 18 | 8 | 1 |

(dim 0 and dim 12: N=0 is not dual-containing; N = R² is (N^B = 0), counted as the whole module, not proper.)
Total submodules: c=−1: 11,504; c=+1: 5,776.

### Answer
**For c = −1, (p,k,m) = (3,3,2): there is NO dual-containing left submodule of F_3-dimension 6 or 7.**
The proper dual-containing dimensions are {8,9,10,11}, with multiplicities {8:1, 9:8, 10:18, 11:8} (35 proper ideals).

Status: **EXACT COMPUTATION** (exhaustive over all left submodules, validated against Phase 13 counts and by an independent
Python enumerator and a brute-force dual check; §4 of phase15_independent_verification.md). It is NOT a structural proof for
c = −1. No positive dimension-6/7 certificate exists to check, and the non-existence rests on the enumeration being complete.

## 3. What the exact result says about the dimension gap
- The gap at dimensions 6 and 7 is **common to both twists** at (3,3,2). It is not specific to c = −1.
- For c = +1 the gap is explained by the Frobenius reduction (Phase 14): S(3,2) = {4,5,6} (no 3-dimensional Lagrangian
  A_3-submodule of A_3² over F_3), so D_+ = {8,…,12}. Exact enumeration agrees (§2).
- The same multiplicities {8:1,9:8,10:18,11:8} hold for c = −1 and c = +1 at this parameter. This is parameter agreement, not code
  equivalence (see phase15_claim_G_reassessment.md).
- For c = −1 no structural explanation has been derived. Phase 14's Frobenius argument uses commutativity and does not transfer.

## 4. Positive-case check
A dimension-8 certificate (the unique dual-containing submodule of dimension 8, c=−1) was verified by brute force
(phase15_verify_certificate.py): it is a left submodule, and N^B (computed by checking all 531,441 vectors) lies in N.
Output: results/outer_twist/phase15_certificate_check_p3_k3_m2_cm1_dim8.json.

## 5. Failures and limitations recorded
- First C version tested N ⊆ N^B (wrong direction). Its counts disagreed with Phase 13. Corrected to the CSS convention N^B ⊆ N
  before any reported result. The wrong-direction run is not reported.
- A Python enumerator (phase15_enum_python.py) is independent but slow: (3,3,1) took about 7 min per twist; (3,2,2) was still
  running at the time of writing and is not reported unless it finishes.
- The full-lattice run for (3,2,3), c=+1, was terminated without output (process killed; memory suspected). It is NOT
  completed and is not reported as a result.
- (5,3,2) at c=−1 (5¹² vectors) and (3,3,3) (3¹⁸ vectors) were not attempted: naive enumeration is infeasible in this session.

## 6. Generalisation (Task 4): where the gap appears
### 6a. Full-lattice dual-containing dimension sets, both twists (EXACT; phase15_exact_counts.json)
| (p,k,m) | n | dim set c=+1 | dim set c=−1 | multisets equal? |
|---|---|---|---|---|
| (3,2,1), (5,2,1) | 4 | {2,3} | {2,3} | yes |
| (3,3,1), (5,3,1) | 6 | {4,5} | {4,5} | yes |
| (3,4,1) | 8 | {4,5,6,7} | {4,5,6,7} | **no** (8 vs 12 ideals) |
| (3,5,1) | 10 | {6,7,8,9} | {6,7,8,9} | no |
| (3,6,1) | 12 | {6,…,11} | {6,…,11} | no |
| (5,4,1) | 8 | {4,5,6,7} | {4,5,6,7} | no |
| (3,2,2), (5,2,2) | 8 | {4,5,6,7} | {4,5,6,7} | (3,2,2) yes; (5,2,2) **no** (9/36/42/12 vs 25/132/138/12) |
| (3,3,2) | 12 | {8,9,10,11} | {8,9,10,11} | yes (1/8/18/8 both) |
Proper dual-containing only (the whole module is always dual-containing). Full data: results/outer_twist/phase15_enum_summaries/.
Not computed for c=−1: (3,2,3) (process terminated, see §5), (5,3,2), (3,3,3) (infeasible).

### 6b. The c=+1 gap at dimension 3 for S(3,2) (EXACT for the listed primes; CONJECTURE for the pattern)
S(3,2) = {dims of Frobenius-dual-containing submodules of A_3², proper + whole} (Phase 14 reduction; computed by the C enumerator
on the A-module with Frobenius Gram, phase15_frobenius_c.py):
| p | p mod 4 | S(3,2) | dimension 3 present? |
|---|---|---|---|
| 3 | 3 | {4,5,6} | no |
| 7 | 3 | {4,5,6} | no |
| 11 | 3 | {4,5,6} | no |
| 19 | 3 | {4,5,6} | no |
| 5 | 1 | {3,4,5,6} | yes |
| 13 | 1 | {3,4,5,6} | yes |
| 17 | 1 | {3,4,5,6} | yes |
Other (k,m) computed, c=+1 Frobenius sets S(k,m) (proper + whole): (k,m)=(2,1): {1,2}; (k,m)=(3,1): {2,3} (p=3,5,7); (k,m)=(2,2): {2,3,4} (p=3,5);
(k,m)=(2,3): {3,4,5,6} (p=3,5); (k,m)=(3,3) at p=3: {5,6,7,8,9} (Phase 14, Python exact). No gap in any of these.

CONJECTURE (not proved): for (k,m) = (3,2), dimension 3 is absent from S iff p ≡ 3 (mod 4). Evidence: seven primes, no exception.
Not established: the mechanism, the dependence on k and m beyond the computed cases, and any c=−1 analogue (for c=−1 the
commutative splitting is unavailable; the c=−1 gap at (3,3,2) is exact only at p=3).

### 6c. What the generalisation does and does not show
- The gap is common to both twists at (3,3,2). It is not an artifact of c=−1 alone.
- Multisets differ between twists in several cases; dimension sets do not. Dimension sets alone determine the CSS families (see
  phase15_claim_G_reassessment.md). So the multiset difference has no coding consequence.
- No general pattern is claimed beyond the seven-prime CONJECTURE in 6b.
