# Definitions used in the project

**D1 (matrix ring).** S = M_m(A_k), A_k = F_p[u]/(u^k), m = 3 in the project.

**D2 (skew polynomial ring).** For Θ ∈ Aut(S): S[x;Θ] = {Σ a_i x^i}, with x a = Θ(a) x, multiplication (a x^i)(b x^j) = a Θ^i(b) x^{i+j}.

**D3 (Θ-λ-constacyclic code).** Let Θ ∈ Aut(S), λ ∈ S^×. A (left-S-)submodule C ⊆ S^n is Θ-λ-constacyclic if closed under ρ(a_0,…,a_{n−1}) = (Θ(λ a_{n−1}), Θ(a_0), …, Θ(a_{n−2})). (Jitman et al. Sec. 2.3; this is the definition used in the source papers. Note: for non-commutative S the "module" notion must be fixed: we use left S-submodules, i.e. closure under left multiplication by S coefficientwise.)

**D4 (polynomial representation).** c ↦ Σ c_i x^i identifies S^n with S[x;Θ]/(x^n − λ) as left S-modules when x^n − λ is central (Lemma C). Under this identification D3-codes are left ideals of R_n.

**D5 (Euclidean dual).** C^⊥ = {b ∈ S^n : Σ_i a_i b_i = 0 for all a ∈ C}. Hermitian dual (only when Θ² = id): C^{⊥H} = {b : Σ_i a_i Θ(b_i) = 0 ∀a ∈ C}.

**D6 (proper quotient).** The quotient S[x;Θ]/⟨x^n − λ⟩ is a ring iff ⟨x^n−λ⟩ is two-sided (Lemma C).

**D7 (inner / outer automorphism).** Θ is inner if Θ = Ad(Q) for a unit Q ∈ S. Outer otherwise.

**D8 (CSS).** For a classical [n,K_1] code C_1 and [n,K_2] code C_2 with C_1^⊥ ⊆ C_2 over F_q, CSS gives [[n, K_1+K_2−n, d]]_q with d ≥ min(d_1,d_2) (Calderbank–Shor / Steane; see Joshi et al. Lemma 3). With C_1 = C_2 = C and C^⊥ ⊆ C this gives [[n, 2K−n, d]] with d = min wt(C ∖ C^⊥) ≥ d(C).

**D9 (quantum Singleton defect).** For [[n,K,d]]: δ = n − K − 2d + 2 (Joshi et al.).
