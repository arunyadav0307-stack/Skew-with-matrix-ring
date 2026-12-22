# Phase 13 corrections to Phase 12 (no earlier file is overwritten; this file records the corrections)

Phase 12 commits: 508c4f0 (initial), 406b141 (corrections after JSON check). Phase 13 audit: `mathematics/proofs/phase13_independent_audit.md`.

1. **Sampling pairing (D1).** `computations/python/phase12_compare.py` draws sampled frames for c=−1 and c=+1 from one
   shared RNG, so the sampled frame sets are different. The d_max table is therefore not a paired comparison. Phase 12
   described the twists as compared "on the same frames" in the note; that is true only for `phase12_extra_classes.py`
   and `phase12_m2_split.py`. The equality of d_max is nevertheless established exactly by Theorem W
   (`mathematics/proofs/phase13_equivalence_analysis.md`).
2. **Test strength (D2).** The Phase 12 tests reproduce the implementation (e.g. `test_gram_identical...` compares the
   script's output with itself; the counts 4 and 35 are hard-coded). They are regression checks, not independent
   mathematical checks. The Phase 13 tests (`computations/tests/test_phase13.py`) check the Gram identity by a hand
   derivation, the split/count data with an independent ring model, and the orbit identity exhaustively for n = 4.
3. **Missing explanation (D4).** Phase 12 reported "no new keys" for the four extra nonsplit ideals without an
   explanation. The explanation is Theorem W: the codes depend only on (n, dim N), and the four extra ideals have the
   same dimension (6) as ideals whose codes are already in the family.
4. **Docstring (D3).** `phase12_split_compare.py` says its distances use "the same rng/seed as Phase 12". Its RNG is used
   only for the c=−1 extra ideals; no c=+1 distances are computed there.
5. **Phase 12 "STOP recommended" status.** Confirmed by Phase 13 (decision C in `audit/phase13_novelty_gate.md`).
   Phase 12's conclusion "no intrinsic advantage" is correct; its evidence is now exact rather than sampled for every
   parameter set in the table of `phase13_independent_audit.md` §3.
6. **Sampled d-maxima.** The Phase 12 sampled maxima (2, 2, 2, 2, 1 for the cases with dual dimensions r) coincide with
   the exact maxima from the exhaustive isotropic enumeration. Phase 12 did not claim exactness for these; the claim
   "sampled" remains the correct label for those runs.
7. **Monomial vs. weight-enumerator equivalence.** Phase 12 used matching weight enumerators as an inequivalence
   invariant and speaks of "invariant keys". Phase 13 shows that the tuple is not complete in general: for (5,6,r=2)
   there are 6 monomial classes but 5 tuples (`phase13_tuple_separation.json`). The tuple must not be read as an
   equivalence test.

No numerical value in the Phase 12 JSON files was found to be inconsistent with the independent Phase 13 enumeration.
