# Algebraic framework: skew codes over S = M_m(A_k)

Status legend: **[P]** proven in `mathematics/proofs/pilot_reduction_proof.md`; **[C]** computationally verified (script + results in `results/pilot/`); **[O]** open / conjectural; **[L]** literature claim, not re-proved here.

## 1. Structure of S
- **[P]** Z(M_m(A)) = A·I for A commutative (standard). Hence Z(S) = A_k·I, dim_{F_p} Z(S) = k.
- **[P]** S is not local; it is an Azumaya algebra over the local ring A_k (not needed in the proofs below, only as context).
- **[C]** For P = diag(1,−1,1): dim_{F_p} S^{Ad P} = 5k (computed for (p,k) ∈ {(3,1),(5,1),(3,2),(5,2)}). Proof for all k: the Ad(P)-fixed matrices are those commuting with P, i.e. zero off-diagonal blocks between index 2 and {1,3}: 9−4 = 5 free entries per u-coefficient.

## 2. Automorphisms
- **[C]** Ad(P) is a ring automorphism of S with Ad(P)² = id (P² = I). Verified on random samples for p ∈ {3,5}, k ∈ {1,2}.
- **[P]** Ad(P) is inner; inner automorphisms fix Z(S) pointwise (Q s Q^{-1} = s for s central).
- **[P]** τ_c : u ↦ c u (entrywise on M_m(A_k)) is a ring automorphism of S for c ∈ F_p^× (well defined since (cu)^k = 0 and bijective).
- **[P] Proposition O (outer twist).** Let k ≥ 2, Q ∈ S^×, c ∈ F_p^× with c ≠ 1, and Θ = Ad(Q) ∘ τ_c. Then Θ is NOT inner. *Proof:* Θ(uI) = Ad(Q)(τ_c(u) I) = Ad(Q)(c u I) = c u I ≠ u I (since c ≠ 1 and u ≠ 0 in A_k for k ≥ 2), whereas inner automorphisms fix every central element, in particular uI. ∎ (For k = 1, A_1 = F_p and τ_c = id, so the statement is void.)
- **[C] outer probe** (`results/pilot/outer_twist_probe.json`): for (p,k,c) ∈ {(3,2,2),(5,2,4),(3,3,2),(7,2,6)}, Θ = Ad(P)∘τ_c is a multiplicative involution and acts non-trivially on Z(S).

## 3. Skew quotient and two-sidedness
**Lemma C [P].** Let Θ ∈ Aut(S), n ≥ 1, λ ∈ S. Then x^n − λ is central in S[x;Θ] iff Θ^n = id_S and λ ∈ Z(S). (Consequently Θ(λ) = λ.)

*Proof.* For a ∈ S: (x^n − λ) a = Θ^n(a) x^n − λ a and a(x^n − λ) = a x^n − a λ. S[x;Θ] is a free left S-module on {x^i}, so equality for all a holds iff Θ^n(a) = a and λa = aλ for all a. Commutation with x: x(x^n−λ) = x^{n+1} − Θ(λ) x and (x^n−λ)x = x^{n+1} − λ x, equal iff Θ(λ) = λ, which follows from λ central together with Θ(λ) = λ. Conversely if the conditions hold, x^n−λ commutes with S and with x, hence is central. ∎

**Correction to Jitman et al. Prop. 2.2 [audit A1].** The source states: "x^n − λ central ⇔ n multiple of ord Θ and λ fixed by Θ". Lemma C shows the correct hypothesis for non-commutative S is **λ ∈ Z(S)** (central), not merely Θ-fixed. Example (computed): for n = 2, λ = P (Θ-fixed unit, not central), x² − P is not central — witness recorded in `results/pilot/pilot_results.json` (key `P4_x^n_minus_P_NOT_central_witness_found`). For commutative R the two statements coincide, so the source's results are not affected.

## 4. Reduction theorem for inner twists (Theorem R)
Let Q ∈ S^× with Q^m = 1 and Θ = Ad(Q); let n be a multiple of m and λ ∈ Z(S). Put z := Q^{-1} x.

**Theorem R [P].**
(a) z is central in S[x;Θ] and z^n = x^n. Hence x^n − λ = z^n − λ.
(b) Φ : S[t] → S[x;Θ], Σ b_j t^j ↦ Σ b_j Q^{-j} x^j (t central) is a ring isomorphism.
(c) Φ restricts to S[t]/(t^n − λ) ≅ S[x;Θ]/(x^n − λ), so left ideals (= skew codes) correspond to left ideals (= ordinary λ-constacyclic codes over S).
(d) On coefficient vectors the correspondence is ψ(c)_j = c_j Q^j (right multiplication); ψ preserves Hamming weight.
(e) Euclidean duals: with ψ'(b)_j = Q^{-j} b_j, ψ'(C^⊥) = ψ(C)^⊥.

*Proof.* (a) z a = Q^{-1} x a = Q^{-1} Θ(a) x = Q^{-1} Q a Q^{-1} x = a z. Also Θ(Q^{-1}) = Q^{-1}, so induction gives z^j = Q^{-j} x^j (z^{j+1} = Q^{-j}x^j Q^{-1} x = Q^{-j} Θ^j(Q^{-1}) x^{j+1} = Q^{-j-1} x^{j+1}). Then z^n = Q^{-n} x^n = x^n. Commutation with x: x z = x Q^{-1} x = Θ(Q^{-1}) x² = Q^{-1} x² = z x. So z is central.
(b) Multiplicativity: Φ(b t^j)Φ(c t^l) = b Q^{-j} Θ^j(c Q^{-l}) x^{j+l} = b Q^{-j} Q^{j} c Q^{-j} Q^{-l} x^{j+l} = b c Q^{-(j+l)} x^{j+l} = Φ(bc t^{j+l}). Bijectivity: Φ sends the free left S-basis {t^j} to the basis {Q^{-j} x^j} of S[x;Θ] (Q^{-j} is a unit).
(c) Φ(t^n − λ) = Q^{-n} x^n − λ = x^n − λ, using Q^n = 1; Φ(t^n−λ) generates the same two-sided ideal.
(d) Σ c_j x^j = Φ(Σ c_j Q^j t^j) since Φ(c_j Q^j t^j) = c_j Q^j Q^{-j} x^j = c_j x^j.
(e) Σ_j a'_j b'_j = Σ_j (a_j Q^j)(Q^{-j} b_j) = Σ_j a_j b_j. Hence the pairing is transported exactly, and C^⊥ ↦ ψ'(C^⊥) = ψ(C)^⊥. ∎

**Corollary R1 (pilot).** For P = diag(1,−1,1), λ = 1, n even: skew (Ad P)-1-constacyclic codes of length n over M_3(A_k) are monomially equivalent to ordinary cyclic codes of length n over M_3(A_k), with the same Hamming weights, and their Euclidean duals correspond. Hence the proposed inner twist adds **no new code** beyond ordinary cyclic codes over M_3(A_k). Ordinary cyclic codes over M_3(A_k) with p ∤ n are the object of Joshi et al. (2026) and, for k = 1, Islam–Prakash–Bhunia (2024).

**[C]** Confirmed numerically: ψ is a ring homomorphism, ψ maps left ideals generated by random *proper* generators onto the corresponding ordinary left ideals, preserves dimensions, and the dual transfer ψ'(C^⊥) = ψ(C)^⊥ holds (`results/pilot/pilot_results.json`, cases (p,k,n) ∈ {(3,1,2),(5,1,2),(3,2,2),(5,2,2),(3,1,4)}).

## 5. What the reduction does NOT cover
- **Outer twists** (Prop O): Theorem R needs Q inner. With Θ = Ad(Q)∘τ_c (c ≠ 1) no such Q exists, so the reduction and Corollary R1 do not apply. This is the natural candidate direction (see `mathematics/theorem_candidates.md`, candidate C1).
- **Hermitian duals** (order-2 Θ): Theorem R(e) was proved only for the Euclidean pairing. The Hermitian pairing Σ a_i Θ(b_i) has not been transformed or computed; **open** (OQ2).
- **Gray maps and CSS**: not touched by Theorem R; open.

## 6. Structure of the quotient in the outer case (what must be proved next)
For Θ = τ_c (or Ad(Q)∘τ_c) with Θ^n = id and λ ∈ Z(S)^Θ: λ = sI with s ∈ A_k, τ_c(s) = s, i.e. s_t(c^t − 1) = 0 for all t. So the admissible λ are restricted to the τ_c-fixed part of A_k; for c^t ≠ 1 for all 1 ≤ t < k this is F_p·I.
