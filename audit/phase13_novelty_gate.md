# Phase 13 — Literature gap closure (Task 5) and final novelty gate / research decision (Task 6)

## A. Literature status (what was actually read)

Verification levels: FULLTEXT = full text read in this project; SNIPPET = passage read in a search result or preview;
ABSTRACT = abstract and reference list only; SEARCH = metadata only; NOT READ = not opened.

| Work | Identifier | Level | What it contributes to the comparison |
|---|---|---|---|
| Joshi, Patel, Prakash, *Quantum codes construction from cyclic codes over matrix rings*, QIP 25:207 (2026) | DOI 10.1007/s11128-026-05230-0 | FULLTEXT (earlier phase) | Untwisted cyclic codes over M₃(A_k); Lee-type Gray map θ into F_{p³}^{3k}; their dimension-preserving map. Theorem 15 is an outline for k=2 and "similar" for k=3 (unverified). Their metric is Lee-type, not Hamming. |
| Jitman, Ling, Udomkavanich, *Skew constacyclic codes over finite chain rings* | arXiv:1008.0327 | FULLTEXT (earlier phase) | Skew constacyclic codes as left ideals of R[x;Θ]/⟨x^n−λ⟩; Prop 2.2 needs λ central for non-commutative S. Chain rings only. |
| Calderbank, Rains, Shor, Sloane, *Quantum error correction via codes over GF(4)* | IEEE TIT 44(4):1369–1387 (1998); DOI 10.1109/18.681315 (as listed in the Joshi reference list); arXiv:quant-ph/9608006 | SNIPPET (abstract, Theorems 1–2, remark that the Clifford group acts transitively on additive codes via transitivity of Sp on isotropic subspaces; qubit case) | Establishes the CSS/additive framework that Theorem W uses. Our Theorem W is the odd-p, Hamming-metric analogue for the frame-CSS family. |
| Pandey, Pathak, Shukla, Mishra, Upadhyay, *A study of QECCs and EAQECCs construction from cyclic codes over F_q+v_1F_q+…+v_sF_q*, QIP 23:31 (2024) | DOI 10.1007/s11128-023-04240-6 | ABSTRACT + REFERENCE LIST ONLY. The body is paywalled; the fetched preview contained no body text. **NOT READ IN FULL.** | Euclidean hulls and sums of cyclic codes over R_s; claims improved parameters. Cannot be assessed beyond the abstract. Its codes are over a different ring (R_s with orthogonal idempotents); any F_q-linear CSS codes it produces with the Hamming metric are covered by Corollary W2 (upper bound). |
| Entropy 25(3):525 (2023), skew constacyclic codes over F_q[v]/(v²+1) | MDPI Entropy | PARTIAL (introduction and preliminaries only) | Overlap in method (Hermitian/Euclidean duals, Gray-type maps, EAQECCs); different ring. |
| Prakash, Verma, Singh, QIP 2023 (quantum/LCD from skew constacyclic over non-chain ring) | DOI 10.1007/s11128-023-03951-0 | SEARCH | Same ring family as Entropy 2023; not read. |
| Boucher–Geiselmann–Ulmer (AAECC 2007); Boucher–Ulmer (JSC 2009); Boucher–Ulmer (IMACC 2009); Boucher–Solé–Ulmer (2008); Oggier–Solé–Belfiore (IEEE TIT 2011/2012); Islam–Prakash–Bhunia (JDMSC 2024) | as in `literature/verified_references.bib` | SEARCH | Skew-cyclic and matrix-ring code background. Not read in full in this phase. |
| Other search-only items in `literature/search_log.md` | — | SEARCH | Not read; not cited for any claim in this phase. |

**Gap status.** The Euclidean-hull QIP 2024 paper, which the Phase 12 note left unread, is **still unread in full**
(only its abstract and reference list were accessible). This gap cannot be closed in this environment and is
recorded as an open limitation. Nothing in the decision below depends on its specific claims: the decision rests on
Theorem W, which applies to any Hamming-metric CSS family built from a frame of a nondegenerate form.

## B. Comparison along the required axes

* **Ring and module structure.** Our ring R = A_k[z;τ]/(z²−1) with τ(u)=cu is not a chain ring and not the
  Joshi M₃(A_k) setting for c=−1. The untwisted c=+1 ring is R_{+}, which splits as a product of two local rings.
  Jitman et al. and the chain-ring literature do not cover this ring. Joshi et al. treat cyclic codes over
  M₃(A_k). Phase 6 showed that the inner twist gives ordinary cyclic codes over M₃(A_k) (Theorem R). We have NOT
  established a precise relation between our R^m and Joshi's setting, so the comparison is made at the level of
  parameter families only.
* **Duality and hull conditions.** Our duality is the σ-form (Euclidean-type after frame change). Theorem W shows
  that, for CSS codes obtained through any frame, only the standard dual-containing condition survives.
* **CSS or other quantum constructions.** CSS with C₁=C₂=C from a frame. The family equals the standard family
  of CSS codes from Euclidean dual-containing codes over F_p (Corollary W2). CRSS (SNIPPET) gives the framework.
* **Exact theorems and assumptions.** Theorem W uses Witt's theorem for nondegenerate symmetric bilinear forms in odd
  characteristic (STANDARD). Lemma F uses the determinant classification of forms over F_p (STANDARD).
* **Quantum parameters and equivalence.** Exact tables in `audit/`/`mathematics/proofs/phase13_independent_audit.md`:
  the best parameters from any dual-containing ideal of the twisted or untwisted ring coincide with the best standard
  F_p CSS parameters for the same n and dual dimension, for every case enumerated (n = 4, 6, 8; p = 3, 5).
  Examples verified: [[4,2,2]]_5, [[6,2,2]]_3, [[8,4,2]]_3 are the best values in their families.
* **Novelty of the outer twist and nonsplit ideals.** The outer twist (c=−1) introduces 4 extra nonsplit ideals at
  (3,4,1). They produce codes monomially equivalent to c=+1 codes (exact certificates). The twist therefore gives no new
  quantum code class in the frame-optimised setting.

**Priority.** Theorem W is a short application of Witt's theorem to CSS duals. We did not find it in the sources read,
but the search is incomplete (most sources were SEARCH or NOT READ). **No priority claim is made.**

## C. Novelty gate (final)

| Gate | Question | Result |
|---|---|---|
| G1 | Does the construction give a quantum code family beyond the standard F_p CSS family? | **NO** (Theorem W, Corollary W2). |
| G2 | Does the ring structure change the code family (frame-optimised, Hamming metric)? | **NO** (Corollary W1). Only n and dim N matter. |
| G3 | Do the nonsplit ideals of the twisted ring give new codes? | **NO** (4 ideals at (3,4,1); monomial certificates to c=+1 codes). |
| G4 | Does any tested parameter exceed the standard optimum? | **NO** (exact d-maxima; Section 3 of the audit file). |
| G5 | Does a mathematically new *algebraic* result survive? | **Partly.** Lemma G (Gram identity for both twists), the c=+1 splitting (Theorem B), and the frame-orbit theorem are proved; the splitting classification and unit-splitting are not proved for general (p,k,m). |
| G6 | Is the Q1 quantum-code novelty claim defensible? | **NO.** |

## D. Decision (Task 6): **C — STOP**

The outer-twisted quantum-advantage direction has no defensible novelty on the available evidence. The reasons are
the same single fact: under the frame construction, the Hamming-metric CSS family depends only on (n, dim N), so the
ring, the twist, and the splitting status are invisible to the quantum codes.

* **Strongest verified result.** Theorem W (frame-orbit theorem): for every dual-containing ideal N, the CSS duals
  {M N^B} over all frames are exactly all totally isotropic subspaces of dimension n − dim N. Verified exhaustively
  for n = 4 (p = 3, 5), sampled for n = 6, 8, and the exact d-maxima were computed for all families in Phase 12.
* **Strongest unresolved limitation.** (i) The "frame-optimised" family is the whole isotropic family; a fixed,
  non-optimised frame gives a subfamily whose parameters we did not analyse in general. (ii) Lee-type or Gray-type
  metrics (as in Joshi et al.) are outside Theorem W; Phase 11 showed no homogeneous-weight F_3-linear CSS construction
  in the tested range. (iii) The Euclidean-hull QIP 2024 paper is not read in full. (iv) Unit-splitting and the
  general dimension-existence step in Section 5 of the equivalence file remain open. (v) k ≥ 5 was not tested.
* **Publishable as a mathematics paper independent of Q1 quantum novelty?** Not in its present form. Theorem W is short
  and classical in method, and the algebraic results (Gram identity, c=+1 splitting, the ideal census) are either easy
  or computational. A standalone note could record the negative reduction with the exact tables, and that is the most
  it could honestly claim. No manuscript is drafted, and no submission claim is made.
* **Recommendation.** Stop this quantum-advantage line. Do not extend the census of ideals for this construction; the
  census cannot change the quantum codes (Corollary W1).

## E. One genuinely different alternative (CONJECTURE, not tested)

**R-linear symplectic stabiliser codes.** Instead of CSS codes from a frame, consider stabiliser subspaces of a
symplectic space V = F_p^{2n} that are closed under a ring R acting on V (so that the code is an R-submodule), with the
Heisenberg (symplectic) form rather than a symmetric form. The Witt argument of Theorem W uses the full orthogonal
group O(I). For R-submodules, the relevant group is the centraliser of the R-action in the symplectic group, which is
much smaller, so the family of codes need not be the whole isotropic family and the ring could change the parameters.
Status: **CONJECTURE**. It requires (a) an explicit symplectic model of R^m acting on F_p^{2n}, (b) a check that the
stabiliser condition is R-linear, and (c) an exhaustive test at the smallest size (n = 4, p = 3). It is not a relabelling
of the present construction, because the constraint is on the symplectic action rather than on a CSS frame.

**Caveat.** Option (E) is listed as a direction only; it is not a result, and it is not a recommendation to resume the
current line.
