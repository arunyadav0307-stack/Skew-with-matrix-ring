# Skew-with-matrix-ring

Research record for **skew-constacyclic codes over noncommutative matrix rings S = M_3(A_k), A_k = F_p[u]/(u^k)**, and their possible quantum-code applications.

**Status (2026-12-21):** early phases. The proposed inner-twist pilot has been analysed and **reduces to ordinary cyclic codes over M_3(A_k)**, so it is not a novel construction. An outer-twist direction is identified as a candidate, but is not yet established. See `PROGRESS.md` and `literature/novelty_audit.md`.

## Start here
- `PROGRESS.md` — phase status and pending decisions.
- `CHANGELOG.md` — history of the research record.
- `papers/` — summaries of the two source papers.
- `literature/` — search log, novelty audit, comparison table, bibliography (with verification status).
- `mathematics/` — notation, definitions, algebraic framework (incl. Lemma C, Theorem R, Prop O), theorem candidates, proofs.
- `computations/` — exact Python code over F_p (no Magma/Sage yet); `computations/tests/` for unit tests.
- `results/pilot/` — machine-generated outputs (JSON) with software versions.
- `audit/` — unresolved issues, claim–evidence matrix, phase reports.
- `tables/verification_report.md` — what has been computed and what has not.

## Reproduce the pilot
```bash
python3 -m venv .venv && . .venv/bin/activate && pip install numpy pytest
python -m pytest computations/tests -q
python computations/python/paper1_example_check.py
python computations/python/pilot_skew_matrix_ring.py
python computations/python/outer_twist_probe.py
```
Tested with Python 3.11.2, numpy 2.4.6.

## Conventions and honesty rules
- Claims are labelled PROVEN, COMP (computed, not proved), CONJ, OBS, or LIT (from literature, not re-checked).
- Computations are never presented as proofs.
- Literature entries show their verification level; SEARCH and REFLIST entries are not yet checked against publisher pages.

## Not included (yet)
- Classical and quantum code tables (need Gray-image constructions; Phases 4–7).
- Manuscript drafts (deliberately not started; see the research prompt, Part IX).
