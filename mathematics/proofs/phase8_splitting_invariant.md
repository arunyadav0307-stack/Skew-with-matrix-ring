# Phase 8 — Splitting defect: status note (Task 2)

Status labels: PROVED / COMPUTED / CONJECTURE. Nothing here is a manuscript claim.

## Setting
S = M_3(A_k), A_k = F_p[u]/(u^k), R = A_k[z;τ_c]/(z^2−1), c ∈ {1, −1} (p odd), e=(1+z)/2, f=(1−z)/2.
Left submodules N ⊆ R^m, m ∈ {1,2}; the census is over R^m with n = 2km.

## Defect (definition)
δ(N) := dim N − dim(N ∩ Re^m) − dim(N ∩ Rf^m).
N ∩ Re^m and N ∩ Rf^m intersect trivially (Re ∩ Rf = 0), so δ(N) ≥ 0, with δ(N)=0 iff N = (N∩Re^m) ⊕ (N∩Rf^m).
Generator independence: δ is a function of the submodule N only, so it does not depend on any generator. PROVED (by definition).

## Results
- PROVED: for c = 1, R ≅ Re × Rf with central idempotents e, f, so every left submodule splits and δ ≡ 0. (Consistent with Theorem R.)
- COMPUTED (`results/outer_twist/phase8_split.json`, exit 0): for c = −1 the ring has no nontrivial central idempotent; nonsplit submodules occur: (p,k,m)=(3,2,2) 736/959; (5,2,1) 8/15; (3,3,1) 12/26; (3,2,1) 4/13.
- COMPUTED (`computations/python/phase8_duality_split.py`, `results/outer_twist/phase8_duality_split.json`, exit 0):
  - With the correct RIGHT pieces eR^m, fR^m for the right module A(N), split(N) ⇔ split(A(N)) in all 1 + 959 + 11 + 7 cases tested (p=3, k=2, m∈{1,2}, c∈{±1}).
  - NEGATIVE: every dual-containing code (A(N) ⊆ N) is split. Counts: c=−1,m=1: 3/3; c=−1,m=2: 35/35; c=1 same. So δ does not separate any dual-containing family in the tested cases; it does not single out codes relevant for CSS-type quantum constructions here.
- PROVED (adjointness, sketch): for an idempotent e, B(xe, y) = B(x, ey) with B the nondegenerate pairing of Phase 7, so Ne ⊆ N ⇔ eN^B ⊆ N^B. This is the mechanism behind split(N) ⇔ split(N^B); a full write-up is still pending.
- UNVERIFIED on paper: the explicit generator x = e(1+u) gives nonsplit ideals for c=−1 for all k ≥ 2 and odd p. Computed for (p,k) ∈ {(3,2),(5,2),(3,3),(5,3),(3,4)} (`/tmp` check, not saved to repo). Needs a saved script before citing.

## Verdict on Task 2 so far
The splitting defect is a genuine, generator-independent invariant of submodules and distinguishes twisted (c=−1) from untwisted (c=1) submodule lattices. However, it does NOT distinguish dual-containing codes in the tested range, so it does not yet give a quantum-relevant invariant. The candidate is therefore NOT yet a distinguishing theorem for the codes that matter.

## Open
- Equivalence invariance of δ under the correct equivalence (monomial / Aut(S, Θ)) not yet proved.
- Check whether δ separates dual-containing codes for k=3 or p=5 (not computed).
- Save a script for the explicit generator x = e(1+u).
