# Claim–evidence matrix

Each claim used or made in the project, its source, and what supports it. Evidence types: **Proof** (written proof in repo), **Comp** (script + output in repo), **Lit** (cited, not re-checked), **None**.

| # | Claim | Source | Evidence type | Evidence location | Status |
|---|---|---|---|---|---|
| 1 | Example 2.1: x^6−1 = (x+1)^3(x+2)^3 = (x²+ux+2)^3 in (F_3+uF_3)[x;Θ_{id,2}] | Jitman et al. | Comp | `computations/python/paper1_example_check.py`, `results/pilot/paper1_example21_check.json` | Verified |
| 2 | Prop 2.2: x^n−λ central ⇔ n ≡ 0 mod ord Θ and λ Θ-fixed | Jitman et al. | Proof (corrected) | `mathematics/algebraic_framework.md §3` (Lemma C); counterexample Comp | Corrected (needs λ central for non-commutative S) |
| 3 | Thm 2.2: codes ↔ left ideals in R[x;Θ]/(x^n−λ) | Jitman et al. | Lit (commutative R) | — | Accepted for commutative R; for S see Lemma C |
| 4 | Thm 4.1 trichotomy for e = 2 | Jitman et al. | Lit | — | Not re-verified |
| 5 | Dim S^{Ad P} = 5k | this project | Proof + Comp (k ≤ 2) | `proofs/pilot_reduction_proof.md` Lemma 2; `pilot_results.json` P2 | Verified |
| 6 | Ad(P) involution, automorphism of M_3(A_k) | this project | Proof (inner) + Comp | `results/pilot/pilot_results.json` P1 | Verified |
| 7 | Z(S) = A_k·I | standard | Proof (Lemma 1) + Comp (P3) | `proofs/pilot_reduction_proof.md` | Verified |
| 8 | Theorem R: skew (inner Ad Q) quotient ≅ ordinary quotient; codes monomially equivalent | this project | Proof + Comp (ring hom, ideal map, dual transfer) | `algebraic_framework.md §4`; `pilot_results.json` P5–P7 | Verified (computationally on samples; proved) |
| 9 | Corollary R1: pilot adds no new codes | this project | Proof (from 8) | `algebraic_framework.md §4` | Verified |
| 10 | Prop O: outer twist Ad(P)∘τ_c (c≠1) not inner | this project | Proof + Comp (probe) | `algebraic_framework.md §2`; `outer_twist_probe.json` | Verified |
| 11 | Joshi et al. Table 4 parameters (e.g. [[12,4,4]]_27) | Joshi et al. | None (not reproduced) | — | UNVERIFIED (plan: Phase 6–7) |
| 12 | Joshi et al. Thm 15: φ(C^{R⊥}) = φ(C)^{R⊥} | Joshi et al. | None | — | AUDIT ISSUE A2/A3 |
| 13 | Joshi et al. Thm 14: φ(C) is F_27-linear | Joshi et al. | None | — | AUDIT ISSUE A2 |
| 14 | "First quantum-code construction from matrix rings" | Joshi et al. | None (partial search) | `literature/search_log.md` | UNVERIFIED |
| 15 | Joshi et al. defect values δ = 0,2,4 | Joshi et al. | Comp (arithmetic on listed parameters) | `papers/paper2.../SUMMARY.md §5` | Arithmetic consistent |
| 16 | Literature: no prior skew/outer-twisted codes over M_m(A_k) | this project | Search only (7 logged queries) | `literature/novelty_audit.md` | NOT ESTABLISHED |
| 17 | Euclidean-dual transfer ψ'(C^⊥) = ψ(C)^⊥ | this project | Proof (Theorem R(e)) + Comp | `pilot_results.json` P7 | Verified |
| 18 | Hermitian dual transfer | this project | None | — | OPEN (OQ2) |

## Additions (session 2)
| 19 | Theorem O1: S[x;Θ]/(x^n−1) ≅ M_3(A_k[z;τ_c]/(z^n−1)) for n even, c^n=1 | this project | Proof + Comp (7 cases, negative control) | `mathematics/proofs/outer_twist_reduction.md`; `results/outer_twist/outer_twist_reduction.json` | Verified |
| 20 | Corollary O2: left ideals of M_m(N) ↔ left N-submodules of N^{1×m} | this project | Proof (standard) | `outer_twist_reduction.md` | Verified (standard fact; proof sketch) |
| 21 | Lemma R-structure: J(R)=uR, R/J ≅ F_p×F_p for n=2, p odd; R not local | this project | Proof + Comp (dims, commutativity, centre) | `outer_twist_reduction.md`; JSON `structure` | Verified |
| 22 | Outer-twisted codes are not reducible to commutative coefficient rings (k≥2, c≠1) | this project | Comp (centre/commutativity) + Proof | same | Verified for the coefficient ring; equivalence of codes not addressed |
| 23 | Odd-n collapse in skew cyclic codes over F_q+uF_q+vF_q (Thm 4.4) | arXiv:1504.07831 | Snippet only | — | UNVERIFIED (snippet) |

## Additions (session 3)
| 24 | Structure of R: idempotents e=(1+z)/2, f=(1−z)/2; Peirce dims (k=2: 1,1,1,1; k=3: eRe=2, eRf=1, fRe=1, fRf=2); e u^t = u^t·(e if c^t=1, else f) | this project | Comp + Proof | `computations/python/outer_twist_audit_and_codes.py` → `results/outer_twist/audit_and_codes.json` | Verified |
| 25 | Left-submodule counts of R (m=1): skew 13 vs untwisted 9 (p=3,k=2); 17 vs 9 (p=5,k=2); R^2 (p=3,k=2): 961 vs 529 | this project | Comp (exhaustive lattice closure); commutative counts checked by hand (9 = 3·3) | `audit_and_codes.json` | Verified (computational) |
| 26 | Anti-automorphism σ(u)=du, σ(z)=sz with d^{k−1}=1, s²=1 | this project | Proof (Lemma 1) + Comp | `outer_twist_duality.md`; `form_test.json` | Verified |
| 27 | Socle functional ε nondegenerate: ε(Ra)=0 ⇒ a=0 | this project | Proof (Lemma 2) | `outer_twist_duality.md` | Verified |
| 28 | Proposition D: N^B is a left submodule, dim n−dimN, (N^B)^B=N | this project | Proof + Comp (dual is submodule for all nontrivial N in 6 families) | `outer_twist_duality.md`; `quantum_css.json` | Verified |
| 29 | CSS quantum codes [[n,2dimN−n,d]]_p from dual-containing submodules (coordinate-dependent) | this project | Comp (exact enumeration) | `results/outer_twist/quantum_css.json`, `quantum_css_robustness.json` | Computed; coordinate-dependent |
| 30 | No twist effect on CSS parameter multisets (skew = untwisted for each seed) | this project | Comp | `quantum_css_robustness.json` | Computed (small sizes) |
| 31 | Euclidean-coordinate dual-containment: no nontrivial submodule | this project | Comp | `results/outer_twist/css_parameters.json` | Computed (superseded method, kept) |
| 32 | Constant-term form degenerate (rank 2 of 2k) | this project | Comp | `form_test.json` | Computed (superseded) |
| 33 | Qudit CSS theorem (standard, used not re-derived) | literature standard | Lit | — | Not re-verified against a source |

## Phase 7 claims (session 3, Steps 1–7)
| # | Claim | Source | Label | Evidence | Status |
|---|---|---|---|---|---|
| 34 | ε is a Frobenius functional: a↦ε(·a) and a↦ε(a·) injective on R (k=2, both c) | `mathematics/proofs/annihilator_duality.md` Lemma 1 | Proved (and computed, F1) | `results/outer_twist/phase7_weight_gray.json` | Proved |
| 35 | B(x,y)=ε(x·y) nondegenerate on R^m, both slots | annihilator Lemma 2 | Proved | — | Proved |
| 36 | A(N)=N^B (=0 annihilator equals character/B annihilator) for left submodules; right submodule; dim A(N)=n−dim N | annihilator Lemma 3, Prop A(1) | Proved | `intrinsic.json` (dim check) | Proved |
| 37 | Double annihilator A(A(N))=N for all left submodules | annihilator Prop A(2) | Proved; computed for all tested N (11/7/959/527) | `intrinsic.json` | Proved; computed confirmation |
| 38 | Intrinsic B not symmetric for c=−1 (k=2): B(z,uz)=−1, B(uz,z)=1 | annihilator Cor. C(i) | Proved | Gram in `phase7_weight_gray.json` (non-symmetric) | Proved |
| 39 | σ(u)=u, σ(z)=sz is an anti-automorphism with ε∘σ=ε; B_σ symmetric; det G_σ square ⇒ congruent to I | annihilator Cor. C(ii)–(iii) | Proved (anti-automorphism, symmetry); computed (Gram, det) | `phase7_weight_gray.json` | Proved + computed |
| 40 | Euclidean dual of MN equals M N^{B_σ} (CSS-compatible coordinates) | annihilator Cor. C(iv) | Proved | — | Proved |
| 41 | Homogeneous weight w: w(0)=0, w(xg)=w(x) for units g, w real, symmetric, w>0 off 0 | `homogeneous_weight_gray.md` Step 2 | Proved | `phase7_weight_gray.json` (values) | Proved |
| 42 | H1, H2 (γ=1), subadditivity, values {0,3/4,1,3/2} on R | Step 2 | Computed (general theorem [L]) | `phase7_weight_gray.json` | Computed |
| 43 | Homogeneous weight of R^m not invariant under g=[[1,a],[0,1]] ∈ GL_2(R) | Step 2 invariance | Computed | `phase7_gray_verify.json` | Computed (counterexample) |
| 44 | F_3-linear Gray isometry R → F_3^18 with wt_H = 12·w (exact on all 81 elements) | Step 3 | Computed, exact | `phase7_gray_iso_t3.json`, `phase7_gray_verify.json`, `phase7_gray_search_t3.py` | Computed |
| 45 | Averaging identity: additive isometry (R^m, D·w) → F_3^L forces D=4t and L=6tm | `homogeneous_weight_gray.md` Step 3 | Proved | — | Proved |
| 46 | No F_3-linear isometry at t=1 (L=6) for m=1..6 (MacWilliams infeasible) and t=2 for m=1 | `phase7_gray_obstruction.json`, `phase7_gray_macwilliams_Rm.json`, `phase7_gray_verify.json` | Computed (necessary-condition failure) | MacWilliams identities | Computed (rigorous as MacWilliams is a theorem for linear codes) |
| 47 | Gray image dimension obstruction: φ(A(N)) ≠ φ(N)^{⊥E} for every N (dims 4m−dimN vs 18m−dimN) | Step 3 duality | Proved | `phase7_gray_verify.json` (dual dim 14) | Proved |
| 48 | No quantum CSS code from an F_3-linear homogeneous Gray isometry (Theorem Q), for t≥2 all m and t=1 for m ≤ 6 | `homogeneous_weight_gray.md` Step 5 | Proved (dimension) + Computed (MacWilliams) | `phase7_gray_macwilliams_Rm.json` | Proved for t≥2; computed for t=1, m≤6 |
| 49 | Classical (dim, d_h) supports identical for c=−1 and c=1 at m=1,2; counts differ | Step 4 | Computed | `phase7_weight_gray.json` | Computed; no invariant advantage (metric not GL-invariant) |
| 50 | Joshi et al. untwisted setting coincides with c=1 family (Theorem R) | `literature/novelty_gate_phase7.md` | Proved (Theorem R) + read (Joshi) | `mathematics/algebraic_framework.md` (Theorem R) | Proved |
| 51 | Joshi et al. Theorem 15 (φ(C^{R⊥})=φ(C)^{R⊥}) | Joshi §6.2 | Read, not verified | — | Unverified |
| 52 | Novelty gate not passed; direction A recommended | `literature/novelty_gate_phase7.md` | Judgement from computations + snippet literature | — | Provisional |
