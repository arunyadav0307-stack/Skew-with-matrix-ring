# Phase report: Phases 0, 1, 2 (source reading, synthesis, novelty audit)

Date: 2026-12-21. Branch: `arena/6d297603-skew-with-matrix-ring`.

## Phase 0 — read and understand both papers
- Both PDFs were extracted in full (Paper 1: 24 pp., 58.7k characters; Paper 2: 30 pp., 61.9k characters) and read end to end, including references.
- Summaries: `papers/paper1_skew_constacyclic/SUMMARY.md`, `papers/paper2_matrix_ring_quantum/SUMMARY.md`.
- One example in Paper 1 (Example 2.1) was checked exactly by computer (correct).

## Phase 1 — mathematical synthesis and research gap
- Key synthesis: Paper 1 gives the skew framework (Θ-λ-constacyclic codes, dual generators) for **commutative** finite chain rings; Paper 2 gives the **untwisted** cyclic-code and quantum framework for M_3(A_k).
- Gap identified: no skew (twisted) codes over the non-commutative, non-local ring M_3(A_k) were found in the literature (search incomplete).
- Central new mathematical observation: for the proposed inner twist Ad(P), the skew structure **collapses** to ordinary cyclic codes over M_3(A_k) (Theorem R). So the pilot as posed has no novelty.
- Outer twists (Ad(P)∘τ_c) escape this collapse (Prop O). This is the proposed alternative direction C1.

## Phase 2 — novelty audit
- 7 logged web queries (see `literature/search_log.md`); comparison table in `literature/comparison_table.csv` (11 rows; 6 read or partly read, rest metadata only).
- Classification and GO/NO-GO: `literature/novelty_audit.md`. Decision: **NO-GO for the pilot; conditional GO for the outer-twist direction**, pending a complete literature search and a computational test (C2).
- Source-paper issues A2–A4 (Gray-map F_27-linearity; reversed-product dual containment; quantum distance reported as classical distance) are recorded for Phase 11 but could already undermine Paper 2's quantum-table claims. They need to be checked in Phases 4–7.

## Deliverables in this phase
- `papers/`, `literature/`, `mathematics/notation.md`, `mathematics/definitions.md`, `audit/unresolved_issues.md`, `audit/claim_evidence_matrix.md`.

## Not done in this phase (deferred)
- Complete literature search (zbMATH/MathSciNet not accessible).
- Verified bibliographic data for most references (only FULLTEXT for the two source papers; others SEARCH/REFLIST).
