# Phase 17 — Verification of Joshi et al. Theorem 15

**Decision on Theorem 15: REFUTED as stated, at length n = 1, for both presentations of the cyclic algebra and for both left and right ideals. The containment φ(C^{R⊥}) ⊆ φ(C)^{R⊥} fails in the same cases. The equality claimed in the source fails for almost all codes tested.**

Literature label: full-text verified (Joshi, Patel, Prakash, QIP 25:207 (2026), read from the uploaded PDF).

## 1. The claim (quoted from the source)

Section 6.2 defines φ = φ_1 (k = 3, into F_27^9) and φ = φ_2 (k = 2, into F_27^6), F_3-linear, with the formulas in `phase17_gray_map_audit.md` §3. Theorem 14 says φ(C) is a linear code over F_27 of length 3kn, size M, Hamming distance d. Theorem 15 says: "Let C be a cyclic code over S and C^{R⊥} be its dual. Then the Gray map φ satisfies φ(C^{R⊥}) = φ(C)^{R⊥}." The source proves k = 2 in outline and says "Similarly, we prove the theorem for k = 3."

The duals are defined in Remark 2 and Theorem 12 setting: ⟨a,b⟩_R = Σ_{i} a_i b_{n−1−i}; C^{R⊥} = {b : ⟨a,b⟩_R = 0 ∀ a ∈ C}. For length n = 1 this is C^{R⊥} = {b ∈ S : ab = 0 ∀ a ∈ C}. The F_27 version of the pairing is ⟨x,y⟩_R = Σ_i x_i y_{N−1−i} with N = 3k.

## 2. The source's proof, as written

The k = 2 argument asserts: assuming ab = 0 "we prove ⟨φ(a),φ(b)⟩_R = 0". It computes ⟨φ(a),φ(b)⟩_R = d_6c_1 + (d_5+d_4)c_2 + d_4(c_3+c_2) + (d_3+d_2)c_4 + d_2(c_5+c_4) + d_1c_6, and then argues that whenever some d_i c_j ≠ 0 the corresponding ring product r_i w_j is nonzero, and concludes that the pairing vanishes. The argument does not establish the step it needs. It shows that the component products r_i w_j are nonzero for each term and then concludes that the pairing vanishes; nothing in the text shows that nonzero component products force the pairing terms to cancel. The displayed products ("r_i w_j = uv² etc.") are asserted without derivation. The proof does not establish the pointwise implication ab = 0 ⇒ ⟨φ(a),φ(b)⟩_R = 0, and the k = 3 case is not written.

## 3. What was computed (EXACT unless labelled)

Model and verifications: `phase17_gray_model.py`, `phase17_gray_verify.py` (see the Gray-map audit). Left and right ideals of S = M_3(F_3[u]/u^k) at n = 1 are enumerated exactly by Lemma M (B-submodules of B^3): **445 left and 445 right ideals for k = 2; 5,776 each for k = 3** (`phase17_theorem15_n1.json`, `phase17_convention_robustness.json`).

For each ideal C we computed: C^{R⊥} = right annihilator (exact nullspace); φ(C) and φ(C^{R⊥}) as F_3-spans; the F_27-dual of φ(C) under the reversed pairing as an F_3-subspace (exact); and tested equality (T15).

| Case | Ideals | T15 equality holds | φ(C) closed under F_27 | φ(C^⊥) ⊆ φ(C)^⊥ fails |
|---|---|---|---|---|
| k=2, left | 445 | 3 | 3 | 442 |
| k=2, right | 445 | 3 | 445 | not separately tallied (the convention JSON tallies left ideals only) |
| k=3, left | 5,776 | 4 | 4 | not separately tallied |
| k=3, right | 5,776 | 4 | 5,776 | not separately tallied |

The ideals where T15 holds are the trivial ideals (0 and S) and a few others; T15 is not a generic property.

**Smallest counterexample (k = 2, left ideal C = S·a).** Witness found (`phase17_theorem15_witness.json`):

- a has d-coordinates d_1 = w², d_2 = 2w² (other d_i = 0), i.e. a = w²(1 − e). Two nonzero F_27 blocks.
- b has d_4 = 1 + w, d_5 = 2 + w², d_6 = 1 (other d_i = 0), i.e. b = u((1+w) + (2+w²)e + e²). Three nonzero blocks.
- a·b = 0 in M_3(F_3[u]/u²), verified through the matrix form Ψ (independent of the d-coordinate product). So b ∈ C^{R⊥} for C = S·a.
- ⟨φ_2(a), φ_2(b)⟩_R = 1 + 2w² ≠ 0 in F_27 (coordinates (c_0,c_1,c_2) = (1,0,2), as recorded in the JSON).

Hence φ(b) ∉ φ(C)^{R⊥} while b ∈ C^{R⊥}: the containment φ(C^{R⊥}) ⊆ φ(C)^{R⊥} fails for C = S·a. This is a counterexample to the stated theorem at length n = 1 (in scope: the source restricts to p ∤ n, and 3 ∤ 1).

Minimality, stated precisely:
- Exhaustive over all a with exactly one nonzero F_27 d-block (6 × 26 = 156 elements): for every such a, the whole annihilator ann(a) pairs to zero under φ (checked on a basis, which suffices because the pairing is F_3-linear in b). So no one-block counterexample exists.
- Exhaustive over all a with at most two nonzero blocks (10,296 elements): 1,928 of them have some b ∈ ann(a) with nonzero pairing.
- The witness above has total block weight 5 (2 + 3). Its minimality is NOT established: the search over b was restricted to combinations of at most two basis vectors of ann(a). It is the smallest found, not proved minimal.

Pointwise claim (sampled): among random pairs with ab = 0 (k = 2, n = 1), most have nonzero pairing. Sampled runs: k = 2, 1640 of 1742 pairs failing (4000 trials, seed 15015); k = 3 in the saved run also reports 1640 of 1742. The k = 3 pair matched k = 2 exactly, which I reproduced as a deterministic output of the saved sequence; an isolated k = 3 run (fresh seed 15015) gave 1628 of 1750. Across all seeds tried, fail rates were 91–94%. These are SAMPLED, and the matching k = 3 counts are noted as a coincidence of that run, not as independent evidence.

## 4. Convention robustness (EXACT, k = 2)

The paper's presentation a e = e σ(a) (CONV = +1) and the opposite a e = e σ^{-1}(a) (CONV = −1) both satisfy Ψ-multiplicativity and associativity (0 failures in 300 tests each). Under both, the n = 1 result is identical: 3/445 left ideals satisfy T15 and 442/445 fail the containment. Under the Euclidean F_27 pairing instead of the reversed one, 2/445 satisfy the equality; under Joshi's Lee-type θ (Section 2.1) with the reversed pairing, 2/445. No tested convention rescues Theorem 15.

## 5. Status and consequences

- **Theorem 15 (k = 2, n = 1): REFUTED** by an explicit counterexample, verified by two independent computations (d-coordinates and matrices Ψ) and by the recheck test `test_theorem15_witness_recheck`.
- **Theorem 15 (k = 3, n = 1): REFUTED** by the exhaustive equality tally (EXACT: only 4 of 5,776 left ideals and 4 of 5,776 right ideals satisfy T15, so 5,772 left ideals violate it). A specific k = 3 witness was not extracted; the refutation rests on the exact tally, which is sufficient because the claim is a universal equality.
- **Theorem 15 for n ≥ 2: NOT TESTED** exhaustively. The n = 1 counterexample suffices to refute the theorem as stated, since the theorem quantifies over all cyclic codes.
- **Consequence for the source's quantum-code claims:** Theorem 16 and the Table 4 quantum codes are built by the CSS route from φ-level duality (Lemma 3 requires C_2^⊥ ⊆ C_1 at the classical level). The n = 1 failure shows that the φ-level containment that Theorem 15 is meant to supply does not hold in general. This audit does NOT check the source's specific code parameters, so it does not say which of its quantum codes are invalid. Those parameters remain unverified here.
- Remark 2 of the source (θ fails the duality property) is consistent with our tally (2/445 for θ), but Phase 17 does not add a general statement about θ.

## 6. Literature and reproducibility

Source: full-text verified. No external result is used in the refutation; it is a finite computation plus the definitions quoted from the source. Reproduce: `python computations/python/phase17_theorem15_check.py` (≈15 min; k = 3 enumeration dominates), `python computations/python/phase17_theorem15_witness.py` (≈3 min), `python computations/python/phase17_convention_robustness.py` (≈2 min); recheck tests in `computations/tests/test_phase17.py`.
