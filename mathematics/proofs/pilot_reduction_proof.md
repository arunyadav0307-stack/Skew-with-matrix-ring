# Proofs for the pilot (Phase 3)

Each result carries the status used in `mathematics/algebraic_framework.md`. Proofs are written so that every hypothesis is used explicitly.

## Lemma 1 (centre of M_m(A))
Let A be a commutative ring, S = M_m(A). Then Z(S) = {aI : a ∈ A}.
*Proof.* Let X = (x_{ij}) commute with all elementary matrices E_{rs}a (a ∈ A). E_{rs}X = (row s of X moved to row r) and X E_{rs} = (column r of X moved to column s). Comparing entries gives x_{ij} = 0 for i ≠ j and x_{ii} = x_{jj}. Conversely aI is central since A is commutative. ∎ (Standard; included for completeness.)

## Lemma 2 (fixed subring of Ad P)
Let P = diag(1,−1,1) over F_p, p odd, S = M_3(A_k). Then dim_{F_p} {X ∈ S : PXP = X} = 5k.
*Proof.* PXP has entries (PXP)_{ij} = ε_i ε_j X_{ij} with ε = (1,−1,1). Fixed iff X_{ij} = 0 whenever ε_i ε_j = −1, i.e. for (i,j) ∈ {(1,2),(2,1),(2,3),(3,2)}. Each of the 9 entries is a copy of A_k (dim k); so the fixed subspace has dim (9−4)k = 5k. ∎ (Confirmed numerically for k ≤ 2.)

## Lemma 3 (Lemma C in the text)
See `algebraic_framework.md §3`.

## Theorem R (reduction)
See `algebraic_framework.md §4`; the proof is there. Note: the only property of Q used is Q^m = 1 together with Θ = Ad(Q) (so Θ(Q^{-1}) = Q^{-1}, used in (a)); the hypothesis n ≡ 0 mod m ensures Q^n = 1 and x^n = z^n.

## Proposition O (outer twist is not inner)
See `algebraic_framework.md §2`. Requires k ≥ 2 and c ≠ 1 (for k = 1, τ_c is the identity).

## What is NOT yet proved
- The Hermitian version of Theorem R (OQ2).
- Classification of Θ-λ-codes for outer Θ (candidate C1).
- Any statement about minimum distances or Gray images.
