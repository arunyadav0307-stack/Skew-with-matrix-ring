# Phase 7 Steps 2–5: homogeneous weight, Gray map, classical and quantum consequences

Setting as in `annihilator_duality.md`: R = A_2[z;τ_c]/(z²−1) for k = 2, p = 3 (the computed case), c ∈ {−1, 1}. Labels: [P] proved here, [C] computed (script and JSON named), [L] literature, not re-checked.

## Step 2: homogeneous weight

### Definition
Let U = R^× (units) and χ(a) = exp(2πi ε(a)/p), ε as in `annihilator_duality.md`. Define
  w(x) = 1 − (1/|U|) Σ_{u∈U} χ(xu).
(Honold-type formula; the left version 1 − avg χ(ux) was also computed and gives the same values, [C].)

### Proven properties [P]
1. w(0) = 0.
2. Real-valued: since −1 ∈ U and χ(−a) = conj χ(a), the sum is real.
3. Right unit invariance: w(xg) = w(x) for g ∈ U. Proof: u ↦ ug is a bijection of U, so Σ_u χ(xgu) = Σ_u χ(xu).
4. Symmetry: w(−x) = w(x) (−1 ∈ U and step 2).
5. Positivity: w(x) ≥ 0 since |avg χ| ≤ 1. If w(x) = 0 then χ(xu) = 1 for all u ∈ U, so ε(xu) = 0 for all u ∈ U. U spans R over F_3 (it contains 1 + J with J the radical, and its images span R/J ≅ F_3 × F_3 (proved for n = 2, p odd in the pilot phase)); hence ε(xR) = 0, and Lemma 1(b) of `annihilator_duality.md` gives x = 0. So w(x) > 0 for x ≠ 0.
6. Generating character: ker χ contains no nonzero left or right ideal, because ε is a nondegenerate functional on both sides (Lemma 1). So χ is a generating character and R is a Frobenius F_3-algebra (hence a finite Frobenius ring).

### Computed properties [C] (`computations/python/phase7_weight_gray.py`, `results/outer_twist/phase7_weight_gray.json`)
- Values: {0, 3/4, 1, 3/2}; distribution over R: 0:1, 3/4:4, 1:72, 3/2:4 (identical for c = ±1).
- H1 (Rx = Ry ⇒ w(x) = w(y)): holds on all left ideals (the check groups generators of each ideal; an earlier version that compared all elements of the ideal was a bug and was corrected).
- H2: average of w over every nonzero left ideal Rx is 1 (γ = 1).
- Subadditivity w(x+y) ≤ w(x)+w(y): holds on all 6561 pairs.
- Left and right versions of w agree on all x.

### Existence, uniqueness, normalization
- Existence for this R: H1, H2 verified above. A general existence and uniqueness theorem for homogeneous weights on finite Frobenius rings (Honold's characterization via a generating character; the snippet of arXiv:0905.1313 states the characterization) is **[L], not re-verified here**. Uniqueness up to normalization is not proved for R in this phase.
- Normalization: γ = 1 (average 1 on each nonzero left ideal); integer form w·4 ∈ {0,3,4,6}. Integrality of D·w forces 4 | D.

### Module weight and metric
- On R^m: w(v) = Σ_j w(v_j) (additive). Distance d(x,y) = w(x−y). Metric axioms: nonnegativity, separation, symmetry [P] (from steps 4–5), triangle [P] from subadditivity on R, which is computed here, not proved for all R.
- Distinguish: (a) ring-element homogeneous weight w on R; (b) module homogeneous weight on R^m (sum over coordinates); (c) symbol (block) weight = number of nonzero R-coordinates (used in Phase 6); (d) F_3-Hamming weight of a Gray image. These are different metrics.

### Invariance [P/C]
- Under right multiplication of single coordinates by units (monomial diagonal units): w is preserved [P, item 3]. So homogeneous distances of submodules are invariant under diagonal-unit rescaling of coordinates.
- Under the non-monomial element g = [[1,a],[0,1]] ∈ GL_2(R) with a ∈ {z, u, uz}: the weight is **not** preserved on R² (6561 pairs checked for each a, c = ±1) [C, phase7_gray_verify.json]. So homogeneous distance is **not** invariant under GL_m(R), hence not under module isomorphism of submodules. Any code-equivalence claim must specify the monomial group.
- Symbol (block) weight is not GL_2-invariant either (Phase 6, I3).

### Compatibility with the annihilator [P]
For a left submodule N, A(N) = {y : χ(x·y) = 1 for all x ∈ N}. Proof: for a = x·y, the set {s a : s ∈ R} is a left ideal; χ(sa) = 1 for all s gives ε(sa) = 0 for all s, so a = 0 by Lemma 1(a) of `annihilator_duality.md`. Hence A(N) is exactly the character dual of N, and |A(N)| |N| = |R^m|. The MacWilliams identities for the homogeneous weight of N and A(N) are the general Honold/Greferath results **[L]**; they are not re-derived here.

## Step 3: Gray map

### Construction and verification [C] (`phase7_gray_iso_t3.py`, `phase7_gray_verify.py`, `results/outer_twist/phase7_gray_iso_t3.json`, `phase7_gray_verify.json`)
- Search: projective multisets of PG(3,3) with hyperplane masses in {0, 6, 9} (`phase7_gray_search_t3.py`): 780 solutions. The first one gave an F_3-linear code [18,4]_3 with the weight distribution A_9 = 4, A_12 = 72, A_18 = 4 (scale t = 3: weights 12·{3/4, 1, 3/2}).
- Matching: an invertible F_3-linear T with wt_H((Tv)G) = 12·w(v) for all v ∈ R (4 coordinates in the basis z^i u^t) was found for c = −1 and for c = 1.
- Verified exactly: T rank 4 mod 3; G rank 4 mod 3; image size 81; all 81 weights equal 12·w; minimum nonzero Hamming weight 9 = 12·(3/4).
- Domain: R (F_3-dimension 4). Codomain: F_3^{18}. Additive: yes, φ(v) = (Tv)G is F_3-linear by construction. Injective: rank 4. Image size 81. Image length 18. Weight: wt_H(φ(x)) = 12 w(x) for all x.
- Module extension: applying φ coordinatewise to R^m gives an F_3-linear isometry R^m → F_3^{18m} from (d_h) scaled by 12. For a submodule N, the Gray image φ(N) is a linear [18m, dim_{F_3} N] code with minimum distance 12·d_h(N) [P, from linearity and bijectivity].

### Duality compatibility of this Gray map [P]
- Dimension obstruction: for every left submodule N ⊆ R^m, dim_{F_3} φ(A(N)) = 4m − dim N, while dim_{F_3} φ(N)^{⊥E} = 18m − dim N. These differ, so φ(A(N)) ≠ φ(N)^{⊥E} for every N. Thus the Gray map is not compatible with the annihilator in the Euclidean sense. (Computed for m = 1, c = 1 and c = −1 in `phase7_gray_verify.json`: Euclidean dual dimension of the image is 14.)
- Any compatibility of the Joshi et al. form φ(C^{R⊥}) = φ(C)^{R⊥} (their Remark 2 and Theorem 15) concerns their ring S and their Gray map, not this R; we did not transfer or check it.

### Obstruction for other scales [P + C]
- Averaging identity (proved): let φ: R^m → F_3^L be F_3-linear with wt_H(φx) = D·w(x) for all x, where D is a positive integer. Then D ∈ 4Z (since w = 3/4 occurs), and L_eff·2·3^{4m−1} = Σ_x wt_H(φx) = D·m·3^{4m}, so L_eff = (3/2) D m = 6 t m with D = 4t. Here L_eff is the number of coordinates not identically zero on φ(R^m).
- Scale t = 1 (L = 6m) and t = 2 (L = 12m) per symbol: MacWilliams identities (exact) give nonnegative integer dual distributions only for t ≥ 3 at m = 1. Computed: t = 1 and t = 2 infeasible at m = 1 (`phase7_gray_obstruction.json`); t = 1 infeasible for m = 1..6 (`phase7_gray_verify.json`). Since MacWilliams identities are necessary conditions for linear codes, these prove nonexistence of F_3-linear isometries at those (t, m).
- The verified isometry is at t = 3 only. Scales t ≥ 3 are not excluded by MacWilliams.

## Step 4: explicit classical codes

Data: `results/outer_twist/phase7_weight_gray.json` (submodule list via `enumerate_submodules`, homogeneous minimum distance over nonzero codewords).

Left submodules of R (m = 1), homogeneous (dim, d_h) counts:
- c = −1 (11 nontrivial submodules): dim 1: {3/2: 2}; dim 2: {3/4: 1, 1: 6}; dim 3: {3/4: 2}.
- c = 1 (7 nontrivial submodules): identical support and counts pattern (dim 1 {3/2: 2}; dim 2 {3/4: 1, 1: 2}; dim 3 {3/4: 2}).

Left submodules of R² (m = 2), homogeneous (dim, d_h) counts:
- c = −1 (959 nontrivial): dim 1: {3/2: 4, 3: 4}; dim 2: {3/4: 2, 1: 12, 3/2: 40, 2: 36}; dim 3: {3/4: 16, 1: 48, 3/2: 112}; dim 4: {3/4: 71, 1: 204, 3/2: 136}; dim 5: {3/4: 92, 1: 60, 3/2: 24}; dim 6: {3/4: 54, 1: 36}; dim 7: {3/4: 8}.
- c = 1 (527 nontrivial): dim 1: {3/2: 4, 3: 4}; dim 2: {3/4: 2, 1: 4, 3/2: 24, 2: 12}; dim 3: {3/4: 16, 1: 16, 3/2: 80}; dim 4: {3/4: 47, 1: 44, 3/2: 112}; dim 5: {3/4: 60, 1: 28, 3/2: 24}; dim 6: {3/4: 30, 1: 12}; dim 7: {3/4: 8}.

Observations:
- The set of achievable (dim, d_h) pairs is identical for c = −1 and c = 1 at m = 1 and m = 2.
- The counts differ, but the number of submodules differs (959 vs 527; 11 vs 7). Counts are not isomorphism invariants, so they do not show an advantage.
- Gray image parameters (Hamming, scale 12): [18m, dim N, 12 d_h(N)]_3. Example: the whole module R has [18, 4, 9]_3.
- Dual-containing submodules (A(N) ⊆ N) for m = 2: 35 for both c (`intrinsic.json`). Euclidean dual-containment on the Gray image is impossible (dimension count above).
- Generators: each submodule is determined by its RREF key in `enumerate_submodules`; explicit generator lists were not saved in this phase (limitation). Module structure: left R-submodules as stated in the enumeration.

Conclusion for Step 4: no parameter advantage of the twisted family is visible in the homogeneous metric at m ≤ 2, and no invariant advantage is established because the metric is not GL-invariant.

## Step 5: quantum codes from the homogeneous Gray route

### Theorem Q (no-go for F_3-linear homogeneous Gray CSS codes) [P + C]
Let φ: R^m → F_3^L be F_3-linear with wt_H(φx) = D·w(x). Suppose N_1, N_2 are left submodules with C_i := φ(N_i) satisfying C_2^{⊥E} ⊆ C_1 (the CSS condition). Then
(a) no coordinate is identically zero on φ(R^m) (if coordinate j were zero there, e_j ∈ C_2^{⊥E} ⊆ C_1 ⊆ φ(R^m), contradiction);
(b) dim C_1 + dim C_2 ≥ L (from dim C_2^{⊥E} = L − dim C_2 ≤ dim C_1);
(c) dim C_i ≤ 4m, so L ≤ 8m;
(d) by the averaging identity, L = 6 t m with D = 4t, so 6tm ≤ 8m, giving t = 1 and L = 6m;
(e) at t = 1 the MacWilliams identities are infeasible for m = 1, …, 6 [C].
Hence no F_3-linear homogeneous-Gray CSS code exists for m ≤ 6 at all scales, and for all m at scales t ≥ 2.

Scope: additive (F_3-linear) maps and Euclidean CSS only. Non-additive isometries (known for some local Frobenius non-chain rings in the literature, [L]) and non-Euclidean CSS formalisms are not covered.

### Qudit interpretation and CSS theorem
- Qudits: the L coordinates of the F_3-linear image. CSS theorem used: Calderbank–Rains–Shor–Sloane (1998), Thm. 6 [L, from memory, not re-checked]: for C_2^⊥ ⊆ C_1 over F_q, a code [[L, dim C_1 + dim C_2 − L, d]]_q with d = min wt(C_1 \ C_2^⊥ ∪ C_2 \ C_1^⊥) exists.
- The CSS hypothesis in Theorem Q is the Euclidean one in the qudit basis; the stabilizer commutation is Euclidean, so changes of basis that are not monomial change the weights.

### Quantum codes already computed (Phase 5, Corollary C(iv) of `annihilator_duality.md`)
- Valid CSS codes over F_3 with L = 4m qudits (one qutrit per F_3-dimension of R^m), using the symplectic-free Euclidean form B_σ and the congruence M^T M = G_σ. Examples from `results/outer_twist/quantum_css.json`: [[4,2,1]]_3, [[8,4,1]]_3, [[8,4,2]]_3, etc.
- These use Hamming weight in M-coordinates, not the homogeneous weight. Their distances depend on M (`quantum_css_robustness.json`). Theorem Q shows that the homogeneous Gray route cannot produce such codes (L = 4m ≠ 6m), so they are not intrinsic quantum codes for the homogeneous metric.
- Status: valid as coordinate-dependent CSS codes; not an invariant of R; not a Gray-based construction.

## Errors caught and corrected in this phase
- H1 check compared all elements of each ideal, not generators. Corrected; H1 now holds (`phase7_weight_gray.json`).
- Verification script used the wrong matrix convention (v·T instead of T·v) and reported a false failure; corrected, and the verified result stands (`phase7_gray_verify.json`).
- Earlier Phase 6 claim that the intrinsic double annihilator fails was a coding error; corrected in `annihilator_duality.md`.
