# Phase 17 — Literature and novelty gate

Labels used: **full-text verified** (read in full from the source), **partial-text verified** (sections read), **abstract-only** (read from a search snippet or abstract), **citation not verified** (named in project notes but not opened in Phase 17).

## 1. Sources and labels

| Source | Label | Used for | Notes |
|---|---|---|---|
| Joshi, Patel, Prakash, *Quantum Information Processing* 25:207 (2026), DOI 10.1007/s11128-026-05230-0 | **full-text verified** (uploaded PDF, 30 pages, extracted to `/tmp/p17/joshi.txt`, not persisted) | Gray maps θ and φ, Theorem 14, Theorem 15, Remark 2, Lemma 1, Lemma 3, Theorem 16 | The only source for the maps and theorem statements audited here. |
| Jitman, Ling, Udomkavanich, arXiv:1008.0327v2 | **full-text verified** (Phase 1–16 reading, recorded in the project record) | Skew-constacyclic framework; Prop 2.2 on the centrality of λ | Not re-read in Phase 17. |
| Joshi et al. Springer landing page (search result) | **abstract-only** | Scope statement (CSS quantum codes over matrix rings via a Gray map) | Confirms the abstract's description of the paper's aims. |
| arXiv:2602.18255v1 (cyclic codes over a class of matrix rings, M_4(F_2[u]/u^k) and an M_3 section) | **abstract-only** (search snippet) | Possible overlap: related matrix-ring Gray maps | Not read in full. It does not address Theorem 15 in any text seen. A full check of its M_3 section and of any correction to Joshi et al. is OPEN. |
| Prakash, Patel, Islam (IJTP 2022); Islam, Prakash, Bhunia (JDMSC 2024); Patel, Joshi, Prakash (IWSDA 2025); Prakash–Patel–Islam (2025, CAMS) | **citation not verified** | Named as related work; not used | Recorded only as names in the Phase 17 search results. |
| Calderbank–Rains–Shor–Sloane, IEEE TIT 44(4) 1998; arXiv quant-ph/9608006 | **abstract-only** (search snippets, Phase 13–16) | CSS construction and Lemma 3 background; Theorem 1 of CRSS | Used only as the standard CSS background. |
| MDPI Entropy 25(3):525 (2023), skew constacyclic codes over F_q[v]/(v²+1) | **partial-text verified** (introduction and preliminaries) | Background only | Not used for any Phase 17 claim. |
| Oggier–Solé–Belfiore (IEEE TIT 2011); Boucher–Geiselmann–Ulmer (AAECC 2007); Boucher–Ulmer (JSC 2009); Dinh et al. (Discrete Math 344, 2021) | **citation not verified** | Not used | Named in project notes only. Not cited in any Phase 17 document. |
| QIP 2024 hull-based QECC over R_s (DOI 10.1007/s11128-023-04240-6) | **abstract-only** | Not used | — |

Any other entries in the project's earlier search lists stay at **citation not verified** and are not cited in Phase 17.

## 2. Standard mathematics used (no citation needed beyond the stated fact)

- F_27 = F_3[w]/(w³ − w − 1) is a field with Frobenius of order 3 (verified exhaustively in code).
- The cyclic algebra (F_27/F_3, σ, 1) of dimension 9 is isomorphic to M_3(F_3). Here this was verified concretely: the map e^j a ↦ E^j M_a is a multiplicative bijection (Phase 17, EXACT). This is the standard splitting of cyclic algebras with trivial cocycle; no citation is needed for the verified case.
- Morita-type row-module lemma (Lemma M in `mathematics/proofs/phase17_gray_map_audit.md`): PROVED in the document, checked by sampling.
- CSS construction (Lemma 3 of the source is a restatement of the standard CSS theorem; the source cites [12, Theorem 3]; not verified here).

## 3. Novelty status

- **Refutation of Joshi et al. Theorem 15 at n = 1 (k = 2, 3): a computational finding of this audit.** Novelty relative to the literature: **not established.** The Phase 17 literature search found no correction or erratum to Joshi et al. in one search (depth 1), which is not a complete check. A correction could exist. The finding should be described as "our audit finds the stated theorem false at n = 1", not as a claim of priority.
- **Lee/Gray non-isometry of the outer twist Ad(P) and Ad(P)∘τ_{−1}:** EXACT computation. Novelty not established against the literature (not searched beyond the sources above).
- **Structural reduction of matrix-ring cyclic codes to B-submodules of B^{3n}** (Phase 17 `phase17_m3_classification.md` §1): PROVED here. Its novelty relative to the literature is **not checked**. The related arXiv:2602.18255 might contain an equivalent or stronger statement; it was not read in full, so no novelty claim is made.
- **No new quantum code** was constructed in Phase 17. Novelty of quantum codes: **none claimed.**

## 4. Gate decision

- The Phase 17 documents use only full-text verified or EXACT computational sources, plus the abstract-only background items listed above, which are used only for scope and not for any mathematical claim.
- No novelty claim is made on the strength of unverified literature.
- Recommended before any manuscript-level claim: (i) full read of arXiv:2602.18255 and of any Joshi et al. erratum, (ii) a complete literature search for Gray-map duality results over matrix rings, (iii) a check of the Joshi source's k = 3 proof (the source says "similarly") against our computation.
