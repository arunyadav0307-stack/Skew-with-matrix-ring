# Notation

| Symbol | Meaning |
|---|---|
| p | odd prime (p ≠ 2 is needed for idempotents z = (1±P)/2 type arguments; the pilot uses p ∈ {3,5}) |
| k ≥ 1 | nilpotency index: A_k = F_p[u]/(u^k) |
| A_k | commutative local ring F_p[u]/(u^k), residue field F_p |
| m | matrix size (m = 3 in the project) |
| S | S = M_m(A_k) (non-commutative, not local) |
| Z(S) | centre of S; for S = M_m(A_k): Z(S) = A_k · I_m |
| Θ | automorphism of S (inner, outer, or mixed) |
| S^Θ | Θ-fixed subring |
| S[x;Θ] | skew polynomial ring, rule x a = Θ(a) x |
| λ | element of S (we require λ ∈ Z(S) for two-sidedness; see Lemma C) |
| n | code length; in the pilot n is even |
| R_n := S[x;Θ]/(x^n − λ) | the skew quotient ring; codes = left ideals (Jitman et al. Thm 2.2) |
| S[t]/(t^n − λ) | ordinary quotient (t central) |
| P | P = diag(1,−1,1) ∈ S (pilot); P^2 = I |
| Ad(P) | X ↦ P X P^{-1} |
| τ_c | entrywise automorphism of S induced by u ↦ c u (c ∈ F_p^×) |
| ψ | coefficient map R_n → S[t]/(t^n−λ): Σ a_i x^i ↦ Σ (a_i P^i) t^i (Theorem R) |
| ψ' | dual-transfer map on coefficient vectors: b_i ↦ P^{-i} b_i (left multiplication) |
| ⟨a,b⟩ | Euclidean pairing Σ a_i b_i ∈ S (matrix products; order as written) |
| C^⊥ | Euclidean dual {b ∈ S^n : ⟨a,b⟩ = 0 ∀a ∈ C} |
| wt_H | Hamming weight = number of nonzero coordinates a_i ∈ S |
| F_{p^3}+eF_{p^3}+e^2F_{p^3} | cyclic-algebra model of M_3(F_p) used in Joshi et al. |
| Lee / Gray map φ | map from S-codes to F_{27}-codes used by Joshi et al. (not yet re-analysed) |

Conventions
- Codes are left ideals of R_n (equivalently Θ-λ-constacyclic codes, by Jitman et al. Thm 2.2 for the commutative case; for non-commutative S the correspondence needs Lemma C first).
- Vectors are written as coefficient tuples (c_0, …, c_{n−1}) ↔ Σ c_i x^i.
- "Proper" left ideal = not equal to the whole ring.
