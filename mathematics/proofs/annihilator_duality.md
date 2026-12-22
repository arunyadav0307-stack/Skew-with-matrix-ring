# Phase 7 Step 1: annihilator duality for left submodules of R^m

Setting. p odd, k ≥ 2, A_k = F_p[u]/(u^k), c ∈ {1, −1} (c² = 1), τ(u) = cu,
R = A_k[z;τ]/(z² − 1), so z u = c u z, z² = 1, and dim_{F_p} R = 2k.
Basis of R: u^t z^i (0 ≤ t < k, i ∈ {0,1}). Write a = α_0(u) + α_1(u) z with α_i ∈ A_k.
Multiplication rule: (α z^i)(β z^j) = α τ^i(β) z^{i+j}, with z^{i+j} read mod z² = 1.
Status labels: [P] proved here; [C] computed (exact integer arithmetic, scripts named); [L] literature, not re-checked.

Notation. ε(a) := coefficient of u^{k−1} z^0 in a (a linear functional R → F_p).
For x, y ∈ R^m write x·y := Σ_j x_j y_j ∈ R (product order as written: x_j first).
B(x,y) := ε(x·y) ∈ F_p, a bilinear form on F_p^{2km} = R^m.
For a left submodule N ⊆ R^m:  A(N) := {y : x·y = 0 in R for all x ∈ N}  (the Joshi et al. "=0" dual).
N^B := {y : B(x,y) = 0 for all x ∈ N}.

## Lemma 1 (Frobenius property of ε) [P]
For a ∈ R:
(a) if ε(s a) = 0 for all s ∈ R, then a = 0;
(b) if ε(a s) = 0 for all s ∈ R, then a = 0.

*Proof.* Let a ≠ 0, a = α_0 + α_1 z. Let s_0 be the minimal u-adic valuation of the nonzero α_i (i ∈ {0,1}); let i' be an index attaining it, and put q = k − 1 − s_0 ∈ {0,…,k−1}.
(a) Take r = u^q z^{i'}. Then r a = Σ_i u^q τ^{i'}(α_i) z^{i'+i}. The z^0-component arises only when i + i' ≡ 0 (mod 2), i.e. i = i' (since i, i' ∈ {0,1}). Its u^{k−1}-coefficient is the u^{s_0}-coefficient of τ^{i'}(α_{i'}) = c^{i' s_0}·[u^{s_0}]α_{i'} ≠ 0 (all other terms of α_{i'} have valuation > s_0 and therefore contribute only to degrees > k−1 after multiplication by u^q, which vanish in A_k). So ε(ra) ≠ 0.
(b) Take r = u^q z^{i'}. Then a r = Σ_i α_i τ^i(u^q) z^{i+i'}, the z^0-component again forces i = i', and its u^{k−1}-coefficient is c^{i' q}·[u^{s_0}]α_{i'} ≠ 0. So ε(a r) ≠ 0. ∎

## Lemma 2 (pairing is nondegenerate on both sides) [P]
For y ∈ R^m: if B(x,y) = 0 for all x ∈ R^m then y = 0; and if B(x,y) = 0 for all y ∈ R^m then x = 0.

*Proof.* Take x = s e_j (s ∈ R, e_j the j-th unit vector): B(s e_j, y) = ε(s y_j). By Lemma 1(a), y_j = 0. Symmetrically, y = t e_j gives ε(x_j t) = 0 for all t, so x_j = 0 by Lemma 1(b). ∎
Hence B is nondegenerate, so its Gram matrix G (in any F_p-basis) is invertible, and dim W^{⊥B} = dim V − dim W for every subspace W (left or right).

## Lemma 3 (ring-level annihilators) [P]
(a) A(N) is a right R-submodule of R^m for every left submodule N (and of course an F_p-subspace).
(b) For a left submodule N: A(N) = N^B.
(c) For a right submodule Y: {x : x·y = 0 for all y ∈ Y} = {x : B(x,y) = 0 for all y ∈ Y}.

*Proof.* (a) If y ∈ A(N), r ∈ R, then x·(yr) = (x·y) r = 0 for x ∈ N, so yr ∈ A(N).
(b) "⊆": x·y = 0 gives B(x,y) = ε(0) = 0. "⊇": let y ∈ N^B, x ∈ N, s ∈ R. Since N is a left submodule, sx ∈ N, so 0 = B(sx, y) = ε(s (x·y)). This holds for all s, so Lemma 1(a) gives x·y = 0.
(c) Let Y be a right submodule and y ∈ Y. Then yr ∈ Y for all r, so for x with B(x,y') = 0 for all y' ∈ Y, we get 0 = B(x, yr) = ε((x·y) r) for all r, and Lemma 1(b) gives x·y = 0. The converse "⊆" is as in (b). ∎

## Proposition A (annihilator properties) [P]
Let N ⊆ R^m be a left R-submodule, n = 2km = dim_{F_p} R^m. Then:
1. A(N) is a right R-submodule and dim_{F_p} A(N) = n − dim_{F_p} N, hence |A(N)| · |N| = |R^m| = p^n.
2. A(A(N)) = N, where A(A(N)) := {x : x·y = 0 for all y ∈ A(N)}.
3. N ⊆ M ⇔ A(M) ⊆ A(N) (order reversal).
4. A(N) ⊆ N is the CSS dual-containment condition for the intrinsic pairing (see Corollary C).

*Proof.* (1) Lemma 3(b) and Lemma 2: the annihilator of N in the nondegenerate form B has dimension n − dim N.
(2) By Lemma 3(c), A(A(N)) = {x : B(x,y) = 0 ∀ y ∈ A(N)}; the latter has dimension n − dim A(N) = dim N by Lemma 2 (A(N) is a subspace, B nondegenerate in the y-slot). It contains N because for x ∈ N and y ∈ A(N) we have x·y = 0 by definition, hence B(x,y) = 0. Equal dimensions and inclusion give equality.
(3) Immediate from the definition.
∎

Remark (non-commutativity). The order of factors matters: A(N) uses x_j y_j (x from N on the left), so A(N) is a right submodule, not a left one. The reversed product y_j x_j would give a left submodule. Lemma 3(c) uses both one-sided Frobenius properties; Lemma 1(a),(b) are both needed, and both hold (verified in [C], phase7_weight_gray.json: F1 true for c = 1 and c = −1).

## Corollary C (symmetry and CSS) [P, with a standard step cited]
(i) Intrinsic B is not symmetric for c = −1 when k = 2. Take m = 1, x = z, y = uz. Then x·y = z u z = c u z² = c u, so B(x,y) = ε(cu) = c (u^{k−1} = u for k = 2). Also y·x = u z z = u, so B(y,x) = 1. Since c = −1 ≠ 1 (p odd), B is not symmetric. For c = 1 (commutative R) B is symmetric. The k = 2 case is the one computed (phase7_weight_gray.json: Gram not symmetric). General k ≥ 3 with c = −1 is not settled here [C only for k = 2].
(ii) σ-twisted pairing. Define σ on R by σ(u) = u, σ(z) = s z (s = ±1, c² = 1). σ is an anti-automorphism: R is presented by u, z with u^k = 0, z² = 1, zu = c uz. Reversed relations: σ(u)^k = 0; σ(z)² = s² z² = 1; σ(zu) = σ(u)σ(z) = s uz and σ(c uz) = c σ(z)σ(u) = c s z u = c² s uz = s uz. Hence σ extends to an anti-automorphism with σ² = id. Also ε∘σ = ε, because σ fixes u^{k−1} z^0 (σ multiplies only z-terms by s, and z^0-terms are fixed). Put B_σ(x,y) := ε(x·σ(y)). Then B_σ is symmetric: B_σ(y,x) = ε(y·σ(x)) = ε(σ(y·σ(x))) = ε(σ(σ(x))·σ(y)) = ε(x·σ(y)) = B_σ(x,y), by anti-multiplicativity, σ² = id, and ε∘σ = ε. [P]
(iii) Congruence. The Gram matrix G_σ of B_σ satisfies G_σ = G_σ^T and det G_σ is a square in F_p (computed: det = 1, both c, s = ±1, `phase7_weight_gray.json`). For p odd, a nondegenerate symmetric form is congruent to I iff its discriminant is a square; hence there is an invertible M with M^T M = G_σ. [P, using the classical classification of quadratic forms over F_p]
(iv) With M as in (iii), the Euclidean dual of the image code M N in F_p^n equals M N^{B_σ}: indeed u = M x, v = M y give u·v = x^T M^T M y = x^T G_σ y = B_σ(x,y). So (MN)^{⊥E} = M N^{B_σ}.
(v) Hence if N^{B_σ} ⊆ N, then C := M N is a Euclidean dual-containing F_p-linear code and the standard qudit CSS construction (Calderbank–Rains–Shor–Sloane 1998, Thm. 6 [L, cited from memory, not re-checked against the source]) gives a quantum code [[n, 2 dim N − n, d]]_p with d = min{wt(Mv) : v ∈ N \ N^{B_σ}} in the M-coordinates. The distance depends on M and is not an invariant of R^m (see homogeneous_weight_gray.md, S3-1).
(vi) The intrinsic A(N) is therefore not directly usable for CSS when c = −1: the required Euclidean symmetric form is B_σ, not B.

## What is established
- [P] Lemmas 1–3, Proposition A (annihilator duality with exact dimension and double annihilator), Corollary C (i)–(v). 
- [C] phase7_weight_gray.json: F1 Frobenius both sides (c = 1, −1), F2 σ anti-automorphism (s = ±1), Gram: B not symmetric for c = −1 (det 2, not square), B_σ symmetric with square determinant (c = ±1). Double annihilator equals N for all tested submodules (results/outer_twist/intrinsic.json, 11/11, 7/7, 959/959, 527/527), consistent with Proposition A(2).

## Errors caught in this phase
- The earlier double-annihilator failure (13/959) was a coding error (wrong slot) and is superseded (see PROGRESS.md, Phase 6 correction).
- The outer-twist draft (`outer_twist_duality.md`) implicitly used the σ-form; that dependency is now explicit (Corollary C(ii)) and the intrinsic B is not symmetric for c = −1 (Corollary C(i)).
