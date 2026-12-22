# Literature search log

Date of searches: 2026-12-21 (sandbox). Tool: `web_search` (depth 1–2). Each query, what it returned, and what was kept.
**Limitation:** this is a first-pass search (about 7 logged queries). It is NOT exhaustive. Databases such as MathSciNet, zbMATH, Scopus/WoS and Google Scholar were not queried directly (no access from the sandbox beyond general web search). A complete search is an open task (see `audit/unresolved_issues.md`).

| # | Query | Kept results (see `literature/verified_references.bib`) |
|---|---|---|
| 1 | "skew constacyclic codes over matrix rings quantum codes" | No direct hit on skew codes over M_n(A) found. Returned skew constacyclic codes over non-chain *commutative* rings (Prakash–Verma–Singh 2023; Bag et al. 2020; Bhardwaj–Raka) and F_{p^m}+vF_{p^m}+v²F_{p^m} (Verma–Prakash–Singh 2020 arXiv). |
| 2 | "skew cyclic codes over matrix ring M_n(F_q) skew polynomial ring codes" | Returned general skew-code theory (Boucher–Geiselmann–Ulmer; (M,σ,δ)-skew codes 2023). No matrix-ring hit. |
| 3 | "Boucher Ulmer coding with skew polynomial rings JSC 2009 skew cyclic codes quantum" | Confirmed Boucher–Ulmer 2009 (JSC 44:1644–1656) and Boucher–Geiselmann–Ulmer 2007 (AAECC 18:379–389); Boucher–Solé–Ulmer 2008 (skew constacyclic over Galois rings). |
| 4 | "Oggier Solé Belfiore codes over matrix rings for space-time coded modulations" | Confirmed Oggier–Solé–Belfiore, IEEE TIT 58(2) 2012 (DOI 10.1109/TIT.2011.2173732): codes over M_2(F_2) and matrix rings, coset coding, Bachoc metric. Not about skew twists. |
| 5 | "skew codes over matrix rings M_n(F_q) skew polynomial Gray map quantum CSS dual-containing" | Returned (f,σ,δ)-skew polycyclic codes over F_q+uF_q (IJTP 2022), F_qR-skew cyclic codes (arXiv 2305.10404), and Joshi et al. (our source paper 2). No skew code over a *matrix* ring with a Gray map found. |
| 6 | "Islam Prakash Bhunia algebraic structure of cyclic codes over M3(Fp)" | Confirmed Islam, Prakash, Bhunia, JDMSC 27(1) 2024, pp. 189–201, DOI 10.47974/JDMSC-1730 (isometry M_3(F_p) → F_{p^3}+eF_{p^3}+e²F_{p^3}; F_8 codes). Also listed: "Structure of skew cyclic codes over F_p[u]/(u^k)" (Islam & Prakash, JDMSC 2023) — title only, not opened. |
| 7 | "skew constacyclic codes over matrix rings quantum codes" (second pass, via cited lists) | Joshi et al. 2026 cites the M_3/M_2/M_4 cyclic-code line (Alahmadi et al. 2013; Luo–Udaya 2018; Patel–Prakash–Islam 2022; Islam–Prakash–Bhunia 2024) and skew cyclic codes over mixed alphabets (Prakash–Patel–Islam 2025). |

## Other sources used
- Source paper 1 (arXiv:1008.0327) and its reference list (read in full).
- Source paper 2 (QIP 25:207) and its reference list (read in full).
- For Paper 2's reference list entries (e.g. Calderbank et al. 1998, Calderbank–Shor 1996, Steane 1996, Shor 1995, Gottesman 1997, Alahmadi et al. 2013, Luo–Udaya 2018, Patel–Prakash–Islam 2022, Oggier et al. 2012), the bibliographic data are taken from the source paper's reference list; they were **not** independently checked against publisher pages in this session.

## Queries still to run (Phase 2 continuation)
- zbMATH / MathSciNet: "skew constacyclic" AND "matrix ring"; "skew polynomial" AND "M_n(F_q)"; "twisted codes" over M_n(R).
- "Hermitian self-dual skew codes over matrix rings"; "codes over noncommutative rings Gray map quantum" (Gursoy / Boucher-type skew codes over non-commutative alphabets).
- Literature on Aut(M_n(A)) for local A (Skolem–Noether-type statement used in `mathematics/algebraic_framework.md`): needs a textbook/paper reference before it is cited as established.
- Full texts of Prakash–Patel–Islam 2023 (arXiv:2305.10404), Prakash–Verma–Singh 2023 (QIP 22:200), Verma et al. 2020 (arXiv), Prakash et al. 2022 (IJTP 61:47).

## Additional queries (session 2, 2026-12-21)
| # | Query | Kept results |
|---|---|---|
| 8 | skew cyclic codes over matrix ring M_n(F_q[u]/(u^k)) automorphism Morita equivalence quantum codes | arXiv:2305.10404 (Prakash, Patel, Islam: F_qR-skew cyclic codes; mixed alphabets, CSS) — snippet only; Dinh et al., Discrete Math. 344(2) (2021) 112189 (skew cyclic codes over F_q[u]/<u^{k+1}-u>, quantum codes; snippet only); arXiv:1504.07831 (skew cyclic over F_q+uF_q+vF_q; Thm 4.4: n odd ⇒ equivalent to cyclic) — snippet only |
| 9 | skew constacyclic codes over matrix rings over finite chain rings | arXiv:1008.0327 (Jitman et al.; chain-ring skew constacyclic, two-sided iff ord Θ | n and λ Θ-fixed) — snippet; Dinh, Mathematical Problems in Engineering (2016), Wiley, "Skew Constacyclic Codes over Finite Fields and Finite Chain Rings" — snippet only; arXiv:1408.5445 (circulant approach to skew-constacyclic codes) — snippet only |

Findings: no search result so far treats codes over M_m(R) with R a skew-polynomial quotient over a chain ring. Matrix-ring + skew-twist combinations appear only in the sense of the untwisted Joshi et al. (2026). Still NOT exhaustive (no zbMATH/MathSciNet access).

## Query 10 (session 3, quantum-code novelty)
"quantum codes from skew codes over matrix rings CSS construction Gray map F_p[u]/(u^k)". Snippets only (not full-text verified):
- Islam/Prakash/Verma-type AIMS paper, "New quantum codes from skew constacyclic codes", Adv. Math. Commun. (doi 10.3934/amc.2021028): skew (σ,γ)-constacyclic codes over F_{p^m}[v_1]/<v_1^2-1> and over R_{ℓ,m} = F_{p^m}[v_1..v_ℓ]/<v_i^2-1, v_i v_j - v_j v_i> (commutative non-chain); duality-preserving Gray map; CSS; MDS-type codes. URL: https://www.aimsciences.org//article/doi/10.3934/amc.2021028
- Verma, Prakash, Singh, arXiv 2020 / ACCT 2020: skew constacyclic codes over F_{p^m}+vF_{p^m}+v²F_{p^m} (v³=v); distance-preserving Gray map; CSS. URL: https://lacuna.tiptreesystems.com (listing; snippet)
- Prakash, Verma, Singh, Quantum Inf. Process. 22 (2023) 200, doi 10.1007/s11128-023-03951-0: quantum and LCD codes from skew constacyclic codes over a finite non-chain ring. URL: https://link.springer.com/article/10.1007/s11128-023-03951-0
- Dinh et al. / Prakash et al. Euclidean and Hermitian duals of skew constacyclic codes over F_{p^e}[u,v]/<f(u),g(v),uv-vu>, CSS and Hermitian CSS quantum codes: snippet from Springer page (no DOI verified here).
Conclusion from snippets: skew-twisted CSS quantum codes over commutative non-chain rings of the type F_q[v]/(v²−1) and F_q+vF_q+v²F_q are already in the literature. The present R = A_k[z;τ]/(z²−1) is noncommutative and sits inside M_3(R)-codes, so a quantum result for it would be a *different* ring, not a new mechanism. Novelty of the quantum direction: NOT established; likely overlap in method.
