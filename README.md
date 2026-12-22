# Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits

[![Archive verification](https://github.com/TruongTQ261531/N-Gram/actions/workflows/integration.yml/badge.svg)](https://github.com/TruongTQ261531/N-Gram/actions/workflows/integration.yml)
[![Supplemental checks](https://github.com/TruongTQ261531/N-Gram/actions/workflows/reviewer-audit.yml/badge.svg)](https://github.com/TruongTQ261531/N-Gram/actions/workflows/reviewer-audit.yml)
[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)

Reproducibility code, recorded per-query outputs, verification scripts, and supporting browser demonstrator for **Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits** (*Information Processing & Management*, Elsevier) and its **Supplementary Information** (Appendices A–S).

## Overview

Before deploying a frozen lexical candidate generator, an evaluator may ask whether its clean-query winner $r$ remains available within top-$K$ under **every** admissible typing error in a finite shared-query edit domain $\mathcal{A}_B$:

- **Shared-query retention certification (Sections 3–6):** Every admissible query state $a \in \mathcal{A}_B$ scores all documents simultaneously under a fixed character 3-, 4-, and 5-gram BM25 scorer (`k1 = 1.2`, `b = 0.75`, NFC/casefold normalization, up to 32 tokens, with single deletion, adjacent transposition, repetition, or QWERTY-neighbor substitution per original token and unfavorable tie-breaking). The certifier combines whole-corpus screening, exact pairwise margins, a matched affine LP relaxation, discrete pair-incompatibility proofs (outward support and 2D Pareto DP) with clique covers, and bounded exact enumeration to output a sound upper rank bound $U_r \ge R_r^*$ (or a checked violation witness).
- **Pre-deployment exact candidate pools (Sections 7–8):** For product search on WANDS (42,994 products), we compute the exact tie-inclusive union $\mathcal{U}_k = \bigcup_{a \in \mathcal{A}_B} T_k(a)$ under a fixed integer lexical scorer (scale $10^6$, NFC/lowercase, compact full-query edit channel) using a certified feature/anchor envelope before exact enumeration, and evaluate finite-domain UTK adaptations (`RSA-FD`, `JAA-FD`), numerical-backend alignment, observed-correction membership, and fixed-depth neural reranking controls.

---

## Key Experimental Results

### 1. Matched Retrieval Comparison (Section 6.1, Table 1; Appendix S, Table S26)

On 970 queries from SciFact (199), NFCorpus (223), and FiQA (548) at $B = 2, K = 10$ with 30 shared sampled perturbations per query:

| Retriever | Clean nDCG@10 | Worst-of-sample retained (%) | Certified top-10 (Default) | Certified top-10 (Refined) |
| --- | ---: | ---: | ---: | ---: |
| Word BM25 | 0.33353 | 283 (29.18%) | N/A | N/A |
| SPLADE | 0.41955 | 395 (40.72%) | N/A | N/A |
| BGE-base | 0.46688 | 370 (38.14%) | N/A | N/A |
| BGE-Typo | 0.45708 | 415 (42.78%) | N/A | N/A |
| Certified char-$n$-gram BM25 | 0.32429 | 604 (62.27%) | 26.70% (259) | 27.42% (266) |

Among the 604 sampled passes for character $n$-gram BM25, independent exact verification finds a valid counterexample elsewhere in $\mathcal{A}_2$ on **338 queries (55.96%)** (58 on SciFact, 43 on NFCorpus, 237 on FiQA). *Note: As documented in Supplementary Appendix N.6 and Appendix S, the matched neural/learned-sparse comparison package (`SPLADE`, `BGE-base`, `BGE-Typo`, `join.py`) is maintained in its companion reproduction package; all character $n$-gram certification, decision-audit, refinement, and ablation artifacts are archived in this repository.*

### 2. Independent-Query Certification and Decision-Level Audit (Sections 6.2–6.3, Tables 2–4)

On the locked 970-query independent replication ($B = 2, K = 10$):

| Corpus | $n$ | Verified Robust | Nonrobust | Best LP + enum | Discrete (Default) | MILP + enum | $\Delta$ Discrete − LP [95% CI] | $p_{\text{Holm}}$ | Refined (Retrospective) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SciFact | 199 | 123 | 76 | 115 (57.79%) | 123 (61.81%) | 123 (61.81%) | +4.02 [+1.51, +7.04] | `0.015625` | 123 (61.81%) |
| NFCorpus | 223 | 47 | 176 | 41 (18.39%) | 45 (20.18%) | 47 (21.08%) | +1.79 [+0.45, +3.59] | `0.125000` | 47 (21.08%) |
| FiQA | 548 | 96 | 452 | 71 (12.96%) | 91 (16.61%) | 90 (16.42%) | +3.65 [+2.19, +5.29] | `5.72e-6` | 96 (17.52%) |
| **Total** | **970** | **266** | **704** | **227 (23.40%)** | **259 (26.70%)** | **260 (26.80%)** | — | — | **266 (27.42%)** |

- Default Discrete certifies **259/266 (97.37%)** of all verified robust queries versus **227/266 (85.34%)** for Best LP, closing **32/39 (82.05%)** of the gap.
- Retrospective label-free refinement certifies **266/266** robust queries and **0/704** nonrobust queries, using **121.792 s** of additional runtime (**120.198 s** on nonrobust queries).
- In matched warm-index runs (Appendix A.1), paired geometric ratios of MILP time to Discrete time are **1.50** (SciFact), **3.92** (NFCorpus), and **1.56** (FiQA).
- In the complete-cohort graph replay (Section 6.4, Appendix Q), replacing Pareto proofs by equal-weight support reduces coverage from **259** to **250**.

### 3. Pre-Deployment Candidate Pools on WANDS (Sections 7–8, Tables 5–7)

On 128 WANDS product-search queries over all 42,994 products ($B = 2, k = 10$, 6,684 compact query states, clean nDCG@10 = `0.63160`):

| Method | Offline Construction Median (ms) | Exact Queries |
| --- | ---: | ---: |
| Full-query batched enumeration | 70.14 | 128/128 |
| Parent projection / quotient | 120.23 | 128/128 |
| Screen + parent | 33.73 | 128/128 |
| **Screen + batch (frozen)** | **24.39** | **128/128** |

- **Offline construction speedup:** Screen + batch wins on **107/128** queries against the faster per-query original control, with paired geometric speedup **2.3474×** (95% bootstrap CI `[2.0824, 2.6293]`, Holm-adjusted one-sided sign-test $p = 4.48 \times 10^{-15}$). Median pool size shrinks from **2,613** (after screening) to **45** (exact union).
- **Session reuse boundary (Section 7.3, Appendix J):** Including startup cost over 20 requests yields a control-to-method ratio of **0.7472** (38/128 wins); no interactive acceleration is demonstrated.
- **Full finite-domain UTK adapters (Table 6, Appendix M):** Screen + batch (`128/128`, 16.74 ms) vs. Parent projection (`128/128`, 72.87 ms), Screen + RSA-FD (`126/128`, 191.22 ms, 6 unknown runs), and Screen + JAA-FD (`127/128`, 173.25 ms, 3 unknown runs).
- **Neural reranking controls (Table 7, Appendix F):** Reranking with `cross-encoder/ms-marco-MiniLM-L-6-v2` on raw queries gives nDCG@10 `0.66951` for exact union $U$ (median size 45, `128/128` statically complete), vs. `0.67234` for BM25 top-50 (cost ratio `0.794`, `7/128` statically complete) and `0.67556` for BM25 top-100 (cost ratio `1.501`, `14/128` statically complete).

---

## Quick Start

### 1. Offline Archive Verification (No Downloads Required)

Requires Python **3.12** on Linux. Verifies all release checksums, experimental freezes, and 14 archived study stages offline without downloading raw corpora or rerunning benchmarks:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-all.txt
python verify_all.py
```

### 2. Run Unit Tests

Run each study suite in its own Python process (see [docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md) for the complete command list) and run the browser engine tests with Node.js 22+:

```bash
python -m unittest discover -s round3 -p 'test_*.py'
node webapp/test-engine.mjs
node webapp/test-pool.mjs
```

### 3. Certify a Single Query via CLI

After downloading the pinned BEIR corpora (`scifact`, `nfcorpus`, or `fiqa`) and building a local index:

```bash
cd round3
python download.py
python run.py prepare --dataset scifact
python certify_query.py \
  --dataset scifact \
  --query "vitamin deficiency affects bone growth" \
  --budget 2 \
  --k 10
```

### 4. Supporting Browser Demonstrator (Supplementary Appendix I)

No build step or server backend is required:

```bash
python3 -m http.server 4173 --directory webapp/dist
```

Open `http://localhost:4173` to inspect retention bounds, incompatibility groups, witnesses, and possible-result pools locally in a Web Worker.

---

## Repository Map (Paper & Supplementary Crosswalk)

| Directory | Main Paper / Supplementary Section | Contents |
| --- | --- | --- |
| [`round3/`](round3/) | Sections 3–6, Table 2; App. G, H, N.1, R | Core float64 character $n$-gram BM25 certifier, 300-query primary confirmation, 970-query independent replication, CLI |
| [`reviewer_audit_2026_10_31/`](reviewer_audit_2026_10_31/) | Sections 6.2, 6.4, 8; App. A.1, E, K, L | All-query MILP control & warm-index runtime audit, matched numerical-backend bridge, native UTK conformance fixture |
| [`decision_audit_2026_10_31/`](decision_audit_2026_10_31/) | Sections 6.3, 8, Table 3; App. A.2, D.1 | Exact 970-query robust/nonrobust decision verification, independent resource-profile panels, Mitton observed-type pilot |
| [`claims_consolidation_2026_11_01/`](claims_consolidation_2026_11_01/) | Section 6.3, Table 4; App. C, N.2, N.4 | All-query label-free refinement replay (266/266) and CostCert correlated-choice finite fixture |
| [`codex_followup_2026_11_05/`](codex_followup_2026_11_05/) | App. O, P | 36-query component & edit-budget sensitivity panel, 34-case disagreement export, tiny-domain exact-dyadic soundness audit |
| [`self_review_2026_11_05/`](self_review_2026_11_05/) | Section 6.4; App. Q | Complete-cohort 970-query graph replay (259 vs 250), first-fit counterexample, 21-weight support probe, qrel stratification |
| [`lazy_cert_study/`](lazy_cert_study/) | Section 7, Table 5; App. J, N.5 | WANDS offline exact union construction (`Screen + batch`), clean nDCG@10 context, and 20-request session controls |
| [`utk_full_domain_2026_11_01/`](utk_full_domain_2026_11_01/) | Section 7.2, Table 6; App. M, M.1 | Full finite-domain UTK adapters (`RSA-FD`, `JAA-FD`), source validation, and node-uncapped resource profile |
| [`utk_adapter_study/`](utk_adapter_study/) | App. L.1 | Bounded native NLP score-segment pilot on 128 WANDS queries |
| [`argon_followup_2026_11_01/`](argon_followup_2026_11_01/) | Section 8, Table 7; App. B, D.2, F | Graph construction vs. coloring audit (266 robust + 7 missed cases), JFLEG/GTC multiword panels, neural reranking controls |
| [`pool_study/`](pool_study/), [`exact_pool_study/`](exact_pool_study/) | App. I | Historical candidate-pool studies on ArguAna and SciDocs |
| [`webapp/`](webapp/), [`application_study/`](application_study/) | App. I | Supporting browser demonstrator and independent 288-case / 334,815-state integer oracle |
| [`docs/`](docs/) | — | [Results & scope](docs/RESULTS_AND_SCOPE.md), [Reproducibility](docs/REPRODUCIBILITY.md), [Architecture](docs/ARCHITECTURE.md) |

---

## Scope and Limitations

- **Conditional guarantees:** Every certificate is conditional on the frozen corpus, stored numerical weights, tokenization/normalization, declared finite edit set, budget $B$, depth $K$, and conservative unfavorable tie convention.
- **Not relevance or neural certification:** Certifying lexical rank retention or exact lexical pool completeness does not certify document relevance, semantic preservation under edits, unrestricted spelling errors, neural reranker ordering, or downstream RAG answers.
- **Numerical model:** Retention certificates treat stored `float64` weights as exact real parameters with outward IEEE-754 error enclosures; compiled numerical libraries (`SciPy`, `BLAS`, `HiGHS`) are not formally verified.

## License and Data Terms

Original code in this repository is licensed under the [MIT License](LICENSE). Third-party corpora (`SciFact`, `NFCorpus`, `FiQA`, `WANDS`, `ArguAna`, `SciDocs`), observed-correction datasets (`Mitton`, `JFLEG`, `GitHub Typo Corpus`), dictionary subsets (`codespell`), pretrained model weights, and third-party UTK sources remain subject to their respective upstream terms and are **not** redistributed here. See [`round3/DATA_LICENSE.md`](round3/DATA_LICENSE.md), [`pool_study/DATA_LICENSE.md`](pool_study/DATA_LICENSE.md), [`application_study/DATA_LICENSE.md`](application_study/DATA_LICENSE.md), and [`webapp/DATA_LICENSE.md`](webapp/DATA_LICENSE.md).
