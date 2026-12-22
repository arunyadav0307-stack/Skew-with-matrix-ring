# Phase 17 — Gray-map audit (Joshi et al., QIP 25:207 (2026))

Status: computation-backed audit. Labels: PROVED (argument given below), EXACT (exhaustive or exact linear algebra over F_3), SAMPLED (random trials, not exhaustive).

Source: Joshi, Patel, Prakash, *Quantum Information Processing* 25:207 (2026), DOI 10.1007/s11128-026-05230-0. Literature label: **full-text verified** (the uploaded PDF was extracted and read in full; the extracted text is `/tmp/p17/joshi.txt`, not persisted). The paper is the only source for the maps and the theorem statements below.

Implementation: `computations/python/phase17_gray_model.py` (model), `computations/python/phase17_gray_verify.py` (checks), output `results/outer_twist/phase17_gray_verify.json`.

## 1. Objects as stated in the source

- F_27 = F_3[w]/(w^3 − w − 1) (irreducible: no roots in F_3; verified by exhaustive field check, EXACT).
- Cyclic algebra A = F_27 ⊕ eF_27 ⊕ e²F_27 with e³ = 1 and a e = e σ(a), σ(a) = a³ (Joshi eq. (1); the source writes the generator as e and, in Section 6, as v).
- R = M_3(F_3[u]/u^k) ≅ A[u]/u^k with u central, u^k = 0.
- Coordinates: x = Σ_{t<k} u^t (d_{3t+1} + e d_{3t+2} + e² d_{3t+3}), d_i ∈ F_27. Each x is an F_3-vector of length 9k (EXACT model).

## 2. Isomorphism to matrices (verified, EXACT)

Let E = σ² = σ^{-1}. Then E∘M_b = M_{σ^{-1}(b)}∘E as operators on F_27 (direct check), which is the relation e b = σ^{-1}(b) e forced by a e = e σ(a). Therefore e^j a ↦ E^j M_a (as 3×3 F_3-matrices on the F_3-basis 1, w, w²) is a homomorphism A → M_3(F_3). Since the image is faithful (A is 9-dimensional and the map is injective on a basis) it is an isomorphism. Numerically:

- Ψ : S_k → M_3(F_3[u]/u^k) is an F_3-linear bijection (rank 9k) for k = 2, 3 (EXACT, `G1_psi_bijective`).
- Ψ(xy) = Ψ(x)Ψ(y) on all 3,324 (k=2) and 3,729 (k=3) tests: basis pairs plus random pairs (EXACT, 0 failures).
- The d-coordinate product is associative on 3,000 random triples per k (EXACT, 0 failures).

PROVED remark: the claim "A ≅ M_3(F_3)" used in the source is therefore correct and is also a standard fact (a central simple algebra of dimension 9 over F_3 is M_3(F_3); the cyclic algebra with trivial cocycle splits). No citation is needed beyond the verified computation.

## 3. Gray maps

Definitions copied from the source (Section 2.1 and Section 6.2):

- θ (Lee-type, Sect. 2.1): θ(x) = (d_{3k}, d_{3k−1}+d_{3k}, …, d_2+d_{3k}, d_1+…+d_{3k}) ∈ F_27^{3k}.
- φ_1 (k = 3): (d_9, d_8+d_7, d_7, d_6, d_5, d_4, d_3+d_2, d_2, d_1).
- φ_2 (k = 2): (d_6, d_5+d_4, d_4, d_3+d_2, d_2, d_1).

Verified (EXACT):

- θ and φ are F_3-linear bijections of S_k onto F_27^{3k} (rank 9k for k = 2, 3). Hence Hamming distance of images is a well-defined translation-invariant metric on S_k and "distance preserving" in the source's sense holds by definition (the Lee-type weight is defined as the Hamming weight of the image; the source's Theorem 1 and Theorem 14 are then formal).
- θ and φ are F_3-linear, but NOT F_27-linear as maps S_k → F_27^{3k} (the F_27 structure of S_k is not preserved by these coordinate formulas). This is the reason the F_27-closure of φ(C) must be tested separately (see `phase17_theorem15_verification.md`).

Section 2.1 remark (source, Remark 2): θ(C^{R⊥}) ≠ θ(C)^{R⊥} in general. Phase 17 tested θ only in the n = 1 convention tally (`phase17_theorem15_witness.py`, V_paper_theta: 2 of 445 left ideals satisfy the equality, consistent with the remark). No separate general proof is given.

## 4. Twist compatibility (EXACT, k = 2, 3)

Outer twist Θ_c = Ad(P) ∘ τ_c, P = diag(1, −1, 1), τ_c(u) = c u, c = ±1: Θ_c is multiplicative (3,000 random pairs per k, 0 failures) and an involution, Θ_c² = id (0 failures).

## 5. Morita lemma for left and right ideals (PROVED, checked by sampling)

Let B = F_3[u]/u^k and S = M_3(B). Then:

**Lemma M.** The map L ↦ N_L = (F_3-span of the row vectors of elements of L) is a bijection from left ideals of S onto B-submodules of B^{1×3}, with inverse N ↦ L_N = {X ∈ S : every row of X lies in N}.

*Proof.* (i) For X ∈ L_N, write X = Σ_i E_ii X, where E_ii X keeps row i of X. Choose Z_i ∈ L with row i of Z_i equal to row i of X (possible because row i of X lies in N_L). Then E_ii Z_i ∈ L (left ideal) and E_ii Z_i = E_ii X, so X = Σ_i E_ii Z_i ∈ L. (ii) If L is a left ideal, every X ∈ L has rows in N_L, so L ⊆ L_{N_L}. (iii) N_L is a B-submodule because bI_3 is central in M_3(B) and b·(row) is the row of (bI_3)Y. (iv) For a B-submodule N, L_N is a left ideal: the rows of (SX) are B-combinations of rows of X. ∎

Consequence: at length n = 1, the number of left ideals of M_3(F_3[u]/u^k) equals the number of B-submodules of B^3. Counts (EXACT, enumerated): **445 for k = 2**, **5,776 for k = 3**. The sampled check L = L_{N_L} on 300 random cyclic left ideals per k gave 300/300 matches (SAMPLED confirmation of Lemma M's consequence; the proof is the argument above).

## 6. What this audit establishes, and what it does not

Established (EXACT or PROVED): the algebra model, the isomorphism Ψ, the F_3-linearity and bijectivity of θ and φ, the twist's involutivity and multiplicativity, and the Morita count at n = 1.

Not established: any statement about cyclic codes of length n ≥ 2 beyond the sampled runs in `phase17_outer_twist.md`; any Gray-metric classification of m = 3 codes (see `phase17_m3_classification.md`); the correctness of Theorem 15 (see `phase17_theorem15_verification.md`, which records a refutation at n = 1 under both cyclic-algebra presentations).

Convention note (EXACT, `phase17_convention_robustness.json`): the source's relation a e = e σ(a) is used throughout. The opposite presentation a e = e σ^{-1}(a) also satisfies the multiplicativity and associativity checks of §2 (checked for k = 2 only, `phase17_convention_robustness.json`), and the k = 2, n = 1 Theorem 15 counts are identical under both (3/445 left ideals satisfy the equality in each case).
