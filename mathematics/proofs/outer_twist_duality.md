# Duality for left R-submodules of R^m, R = A_k[z;τ_c]/(z²−1)

Status labels: **[P]** proved here; **[C]** computed; **[L]** literature (not re-checked).

## Setting
- A_k = F_p[u]/(u^k), p odd, k ≥ 2; c ∈ F_p^× with c² = 1, c ≠ 1 (so c = −1 in practice).
- τ(u) = cu; R = A_k[z;τ]/(z² − 1), so z u = c u z, z² = 1.  Basis of R over F_p: u^t z^i, 0 ≤ t < k, i ∈ {0,1}; dim_{F_p} R = 2k.
- Elements of R^m are m-tuples; F_p^n with n = 2mk via the basis.

## Lemma 1 (anti-automorphism) [P]
Fix d, s ∈ F_p^× with d^{k−1} = 1 and s² = 1. Define σ on the generators by σ(u) = d u, σ(z) = s z, σ|_{F_p} = id. Then σ extends to an **anti-automorphism** of R (σ(ab) = σ(b)σ(a)), and σ is bijective.

*Proof.* R is presented by generators u, z and relations u^k = 0, z² = 1, zu = c uz. An anti-homomorphism is determined by images of generators satisfying the reversed relations: σ(u)^k = d^k u^k = 0 ✓; σ(z)² = s² z² = 1 ✓; reversed commutation: σ(zu) = σ(u)σ(z) = ds uz, and σ(cuz) = c σ(z)σ(u) = c s d zu = c² s d uz = s d uz ✓ (using c² = 1). So the relations are respected, the map extends, and it is bijective since d, s ≠ 0 (inverse from d^{-1}, s^{-1} = s). ∎
(The diagonal anti-automorphisms found by brute force in `outer_twist_form.py` are of the form β_{i,t} = c^{−it} d^t s^i, consistent with this.)

## Lemma 2 (socle functional is nondegenerate) [P]
Let ε: R → F_p, ε(a) = coefficient of u^{k−1} z^0 in a. Then for a ∈ R: if ε(s a) = 0 for all s ∈ R, then a = 0.

*Proof.* Write a = a_0 + a_1 z with a_0, a_1 ∈ A_k, not both zero. Let s_0 = min over i of the u-adic valuation of a_i over those i with a_i ≠ 0; choose i' attaining it. Put r = u^{k−1−s_0} z^{i'}. Then r a = Σ_{i''} u^{k−1−s_0} τ^{i'}(a_{i''}) z^{i'+i''}. The z^0 part comes only from i'' = i' (since i'+i'' ≡ 0 mod 2 with i'' ∈ {0,1}); its u^{k−1} coefficient equals the u^{s_0} coefficient of τ^{i'}(a_{i'}) = c^{i' s_0} · (u^{s_0}-coefficient of a_{i'}) ≠ 0, because all other contributions have u-degree > k−1. So ε(ra) ≠ 0. ∎

## Lemma 3 (symmetry) [P]
If d^{k−1} = 1 then ε(σ(a)) = ε(a) (since σ multiplies the u^{k−1} z^0 coefficient by d^{k−1} = 1). ∎

## Definition
For x = (x_j), y = (y_j) ∈ R^m let ⟨x,y⟩ := Σ_j x_j σ(y_j) ∈ R and B(x,y) := ε(⟨x,y⟩) ∈ F_p.

**Properties [P].**
- B is F_p-bilinear and symmetric: B(y,x) = ε(σ(⟨x,y⟩)) = ε(⟨x,y⟩) (since σ(⟨x,y⟩) = Σ y_j σ(x_j) = ⟨y,x⟩ by anti-multiplicativity of σ ... more precisely σ(x_j σ(y_j)) = y_j σ(x_j), and ε∘σ = ε by Lemma 3).
- B is nondegenerate on F_p^n (= R^m): if B(x,y) = 0 for all x, take x = s·e_j (left multiplication by s in coordinate j): B(s e_j, y) = ε(s σ(y_j)); Lemma 2 gives σ(y_j) = 0, hence y_j = 0.

## Proposition D (duality of submodules) [P]
For a left R-submodule N ⊆ R^m put N^B := {y : B(x,y) = 0 ∀ x ∈ N}. Then:
1. N^B is a left R-submodule.
2. dim_{F_p} N^B = n − dim_{F_p} N.
3. (N^B)^B = N.

*Proof.* (1) Let y ∈ N^B and s ∈ R. For x ∈ N we have sx ∈ N, so 0 = B(sx, y) = ε(Σ s x_j σ(y_j)) = ε(s⟨x,y⟩). Since this holds for all s, Lemma 2 gives ⟨x,y⟩ = 0. Hence ⟨x, sy⟩ = Σ x_j σ(s y_j) = Σ x_j σ(y_j) σ(s) = ⟨x,y⟩σ(s) = 0, so B(x, sy) = 0 for all x ∈ N, i.e. sy ∈ N^B.
(2) B is nondegenerate, so the annihilator of an m-dimensional subspace has dimension n − dim N.
(3) N ⊆ (N^B)^B by definition; both sides have dimension dim N by (2). ∎

## Corollary (CSS compatibility) [P, with a standard step]
If G is the Gram matrix of B and M is invertible with M^T M = G (possible over F_p iff G is congruent to I; by the classification of nondegenerate symmetric bilinear forms over F_p, p odd, this holds iff det G is a square), then the Euclidean dual of M N equals M N^B. Hence for a left submodule N with N^B ⊆ N, the F_p-linear code C = MN satisfies C^⊥ ⊆ C and the standard qudit CSS construction gives [[n, 2 dim N − n, d_q]]_p with d_q = min{wt(Mv): v ∈ N \ N^B}.
- The standard qudit CSS theorem is used but **not re-derived here** [L].
- The coordinate change M is not canonical; weights are measured in M-coordinates. Different choices of M can change the distance (see computed robustness data).

## Computational status [C]
- `computations/python/outer_twist_quantum.py`, output `results/outer_twist/quantum_css.json`; robustness over shuffled congruence choices in `outer_twist_quantum_robustness.py` → `results/outer_twist/quantum_css_robustness.json`.
- For dual-containing submodules, the computed parameter multisets are **identical** for the twisted (c = −1) and untwisted (c = 1) families in every seed tested (m = 1: p = 3, 5, k = 2, 3; m = 2: p = 3, k = 2, two seeds). Earlier single-run differences (e.g. [[8,4,2]]_3 appearing only in one family) disappeared under other coordinate choices and are therefore **not** evidence of a twist effect.
- The earlier Euclidean-coordinate scan (`outer_twist_css.py`) and the constant-term form (`outer_twist_duality.py`, `outer_twist_form.py`) are superseded: the Euclidean dual is not compatible with the R-action, and the constant-term functional is degenerate (rank 2 of 2k). They are kept for the record.

## What is and is not established
- Established [P,C]: duality of submodules via a nondegenerate form (Proposition D); CSS parameters for dual-containing submodules in computed coordinates.
- Not established: that the parameters are better than known tables (no table comparison done); any intrinsic (coordinate-free) quantum distance; that the twist changes anything (computed evidence points the other way at these sizes).
