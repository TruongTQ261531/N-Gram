# Results and Scope

This document summarizes the experimental evidence, numerical contracts, and claim boundaries corresponding to *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits* (Main Article, Sections 3–9) and its *Supplementary Information* (Appendices A–S).

## 1. Two Complementary Tasks and Numerical Contracts

1. **Shared-query retention certification (Sections 3–6, `round3/`):**
   - **Scorer:** Character 3-, 4-, and 5-gram BM25 (`k1 = 1.2`, `b = 0.75`) with one boundary space, `NFC` + casefold + whitespace normalization, at most 32 retained query tokens, and `float64` weights treated as exact real parameters under declared IEEE-754 outward error enclosures.
   - **Edit channel:** Each original token stays unchanged or takes one deletion, adjacent transposition, repetition, or QWERTY-neighbor substitution (deduplicated). Budget $B$ counts changed original token positions.
   - **Objective:** Bound the worst-case unfavorable-tie rank $R_r^* = \max_{a \in \mathcal{A}_B} R_r(a)$ of the clean-query winner $r$. A sound bound $U_r \le K$ certifies retention; a checked state $a \in \mathcal{A}_B$ with $R_r(a) > K$ proves a violation.

2. **Pre-deployment exact candidate pools (Sections 7–8, `lazy_cert_study/`, `utk_full_domain_2026_11_01/`):**
   - **Scorer:** Character 3-, 4-, and 5-gram BM25 weights scaled by $10^6$ and rounded to exact integers, `NFC` + lowercase normalization, untruncated queries, and a compact per-token channel (at most one hash-selected deletion, swap, and keyboard alternative per token).
   - **Objective:** Compute the exact tie-inclusive top-$k$ union $\mathcal{U}_k = \bigcup_{a \in \mathcal{A}_B} T_k(a)$ or return a safe superset marked `unknown` under resource caps.

The matched numerical-backend audit ([`reviewer_audit_2026_10_31/`](../reviewer_audit_2026_10_31/), Appendix E) compares integer/lowercase, float64/lowercase, and float64/casefold on all 128 WANDS queries (6,684 states). Both float backends agree with integer/lowercase on all 128 exact unions and $K = 10$ retention decisions, while 1 state's top-$k$ set and 1 query's worst rank differ under casefolding. This establishes structural alignment under distinct numerical contracts rather than scorer identity or timing transfer.

---

## 2. Retention Certification Evidence (Sections 5–6, Appendices A–C, G–H, K, N–S)

### Independent 970-Query Replication and Decision Audit ($B = 2, K = 10$)

The initial 300-query primary confirmation (Appendix N.1, Table S18) and the locked 970-query independent replication (Table 2) are strictly separate stages and are never pooled.

| Corpus | $n$ | Verified Robust | Nonrobust | Best LP + enum | Discrete (Default) | MILP + enum | $\Delta$ (Discrete − LP) [95% CI] | $p_{\text{Holm}}$ | Refined (Retrospective) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SciFact | 199 | 123 | 76 | 115 (57.79%) | 123 (61.81%) | 123 (61.81%) | +4.02 [+1.51, +7.04] | 0.015625 | 123 |
| NFCorpus | 223 | 47 | 176 | 41 (18.39%) | 45 (20.18%) | 47 (21.08%) | +1.79 [+0.45, +3.59] | 0.125000 | 47 |
| FiQA | 548 | 96 | 452 | 71 (12.96%) | 91 (16.61%) | 90 (16.42%) | +3.65 [+2.19, +5.29] | $5.72 \times 10^{-6}$ | 96 |
| **Total** | **970** | **266** | **704** | **227** | **259** | **260** | — | — | **266** |

- **Matched retrieval comparison (Table 1, Appendix S):** Across the same 970 queries with 30 shared sampled perturbations per query, clean nDCG@10 / worst-of-sample top-10 retention are: Word BM25 `0.33353` / `283 (29.18%)`, SPLADE `0.41955` / `395 (40.72%)`, BGE-base `0.46688` / `370 (38.14%)`, BGE-Typo `0.45708` / `415 (42.78%)`, and Certified char-$n$-gram BM25 `0.32429` / `604 (62.27%)`. Among the 604 sampled passes for character BM25, 338 (`55.96%`) admit a verified counterexample elsewhere in $\mathcal{A}_2$.
- **Retrospective refinement (Table 4, Appendix C):** Label-free all-query replay (`claims_consolidation_2026_11_01/`) certifies `266/266` robust queries and `0/704` nonrobust queries with `121.792 s` additional runtime (`120.198 s` on nonrobust queries).
- **Controlled warm-index runtime (Appendix A.1, Table S1):** Paired geometric ratios of MILP time to Discrete time are **1.50** `[1.37, 1.64]` on SciFact, **3.92** `[3.43, 4.53]` on NFCorpus, and **1.56** `[1.52, 1.60]` on FiQA. On the 144-query repeated subset, MILP rank bounds vary on 21 queries with 0 changes in $K = 10$ decisions.
- **Resource profiles and boundary recovery (Appendix A.2, Tables S2–S4):** On the 8-case robust boundary set $R \setminus (C_D \cap C_M)$, extended Discrete `(160, 480)` recovers `7/8`, while 5-second MILP and wide enumeration recover `8/8`.
- **Component and edit-budget analyses (Appendices O–Q):**
  - Complete-cohort 970-query graph replay (`self_review_2026_11_05/`): Full support/Pareto certifies `259` vs. `250` for equal-weight support under the same frozen prefix; a 21-weight diagnostic recovers `155/285` positive Pareto checks.
  - 36-query sensitivity panel (`codex_followup_2026_11_05/`): 684 fresh pipelines and 2,736 thresholded decisions; at $K = 10$, Pair/LP/Discrete/MILP certify `28/28/28/28` at $B = 1$, `11/13/15/14` at $B = 2$, and `10/10/11/12` at $B = 3$. At $B = 2, K = 20$, support-only certifies `19` vs. `18` for full Discrete due to nonmonotone greedy first-fit scheduling (also illustrated on abstract 4-vertex oracles in Appendix Q.2).
  - Independent tiny-domain arithmetic audit (`codex_followup_2026_11_05/`, Appendix P): `396` exact-dyadic checks across 12 synthetic corpora (`185` nonvacuous positive decisions) with zero unsound bounds.
  - Original-qrel stratification (Section 6.4, Appendix Q.4): Among 311 queries whose clean winner has a positive original judgment, Best LP / Discrete / MILP certify `145 / 158 / 160` (`13` of the `32` Discrete gains over LP); among the 659 remaining queries (unjudged or judged nonpositive), they certify `82 / 101 / 100`.

---

## 3. WANDS Candidate Pools, UTK Controls, and Downstream Diagnostics (Sections 7–8, Appendices D–F, I–J, L–M)

- **WANDS offline construction (Table 5, `lazy_cert_study/`):** Across 128 queries and 42,994 products (`B = 2, k = 10`, 6,684 compact states, clean nDCG@10 = `0.63160`), median offline times are: Full-query batched `70.14 ms`, Parent projection/quotient `120.23 ms`, Screen + parent `33.73 ms`, and frozen Screen + batch `24.39 ms` (all `128/128` exact). Screen + batch wins `107/128` queries against the faster per-query original control (paired geometric speedup `2.3474×`, 95% CI `[2.0824, 2.6293]`, Holm $p = 4.48 \times 10^{-15}$). Median pool size drops from `2,613` to `45`.
- **Short-session boundary (Section 7.3, Appendix J):** Over 20 requests (startup-inclusive), Screen + batch yields ratio `0.7472` (`38/128` wins) against the faster memoized/incremental control (`0.4595`, `1/128` wins on repeated-20 sessions). No interactive acceleration is claimed.
- **Full finite-domain UTK adapters (Table 6, Appendix M, `utk_full_domain_2026_11_01/`):** Instrumented Python adapters over all 128 queries (3 repeats) achieve `128/128` (16.74 ms) for Screen + batch, `128/128` (72.87 ms) for Parent projection/quotient, `126/128` (191.22 ms, 6 unknown runs) for Screen + RSA-FD, and `127/128` (173.25 ms, 3 unknown runs) for Screen + JAA-FD. In the supplemental node-uncapped pass (Table S17), both RSA-FD and JAA-FD reach `127/128` exact queries.
- **Native UTK conformance and score-segment pilot (Appendix L, `reviewer_audit_2026_10_31/`, `utk_adapter_study/`):** On 121 resolved WANDS score segments, 55 admit top-10 members absent from endpoint unions and 15 contain 20 memberships absent from the entire finite $B = 2$ lattice union, illustrating continuous-relaxation slack on real NLP scores.
- **Observed-correction membership (Appendix D, `decision_audit_2026_10_31/`, `argon_followup_2026_11_01/`):** At $B = 2$, the full retention channel covers `55/100` preselected Mitton Wikipedia types, `11/200` JFLEG human ref0 pairs, `55/200` JFLEG Enchant pairs, and `91/200` archived GitHub Typo Corpus English edits (`45.5%`).
- **Neural reranking controls (Table 7, Appendix F, `argon_followup_2026_11_01/`):** Using `cross-encoder/ms-marco-MiniLM-L-6-v2` (FP32 ONNX, verified against PyTorch FP32 across all 6,175 raw-union pairs):
  - Full-domain lexical union $U$ preserves exact lexical top-10 inputs to the reranker (`67,571` distinct memoized neural pairs, identical to whole-corpus lexical retrieval).
  - On the 16-query coarse-pool diagnostic ($U$ vs. coarse pool $P$, Table S10), mean neural top-10($P$) containment in $U$ is `65.0%` (`14/16` queries lose neural top-10($P$) items).
  - Against fixed-depth clean pools (Table 7), BM25 top-50 achieves higher raw nDCG@10 (`0.67234` vs. `0.66951`) at lower cost (`0.794×`), while only `7/128` top-50 pools and `14/128` top-100 pools are statically complete across all 6,684 states compared with `128/128` for $U$.
- **Historical pools and supporting browser demonstrator (Appendix I, `pool_study/`, `exact_pool_study/`, `webapp/`, `application_study/`):** Earlier 16-token pool studies on ArguAna/SciDocs (`64` queries/corpus) and the 288-case / 334,815-state browser demonstrator audit remain archived as supplementary evidence with their distinct limits explicitly documented.
