# Architecture

This repository implements two complementary pre-deployment verification workflows for frozen character $n$-gram BM25 retrieval under shared finite query edits, together with all archived experimental audits and a local browser demonstrator.

## 1. Discrete Shared-Query Retention Certifier (`round3/`)

1. **`download.py` & `run.py prepare`** download pinned BEIR collections (`scifact`, `nfcorpus`, `fiqa`), verify source hashes, normalize text (`NFC`, casefolding, whitespace), and build a character 3-, 4-, and 5-gram BM25 index (`k1 = 1.2`, `b = 0.75`).
2. **`core.py`** constructs the finite per-token edit alternatives (raw, single deletion, adjacent swap, repetition, QWERTY-neighbor substitution) up to 32 retained tokens and evaluates shared query states.
3. **`screening.py`** computes safe document upper bounds and a reference lower bound across the full corpus, discarding only documents that strictly cannot reach the reference under budget $B$.
4. **`rank_bound.py`** computes exact pairwise maximum margins and solves the matched affine LP relaxation (both cutting-plane custom LP and compact generic LP controls) with outward IEEE-754 error enclosures.
5. **`compatibility.py`** proves pairwise competitor incompatibilities via outward equal-weight support and 2D Pareto dynamic programming, then partitions competitors into cliques in the proved-incompatibility graph (Proposition 1).
6. **`enumeration.py`** performs exact state enumeration whenever the state and state-candidate cell budgets permit.
7. **`mip_reference.py`** provides the SciPy/HiGHS numerical MILP control on the same outward-enclosed margin inputs.
8. **`certify_query.py`** exposes single-query certification from the command line.

## 2. Pre-Deployment Exact Candidate Pools (`lazy_cert_study/`, `utk_full_domain_2026_11_01/`)

1. **`lazy_cert_study/core.py`** implements the integerized character BM25 scorer (scale $10^6$, `NFC`/lowercase) and the compact full-query edit channel on WANDS (42,994 products), constructing the safe feature/anchor envelope $P = \{j : H_j \ge \tau\}$ (Proposition 2) followed by exact batched enumeration to recover $\mathcal{U}_k$.
2. **`utk_full_domain_2026_11_01/algorithms.py`** adapts uncertain top-$k$ algorithms (`RSA-FD`, `JAA-FD`) to the complete correlated finite domain with exact integer dominance checks and explicit boundary-tie equality sets.

## 3. Verification and Retrospective Audit Packages

- **`reviewer_audit_2026_10_31/`** — Warm-index whole-pipeline runtime, full-cohort MILP control, matched numerical-backend bridge (integer/lowercase vs. float/lowercase vs. float/casefold), and native UTK conformance checks.
- **`decision_audit_2026_10_31/`** — Exact dyadic witness and exhaustive upper-enclosure decision audit on all 970 queries, independent resource-profile diagnostics, and the Mitton misspelling pilot.
- **`claims_consolidation_2026_11_01/`** — Label-free all-query refinement replay (full-pair proofs + DSATUR coloring) and the CostCert correlated-choice finite fixture.
- **`argon_followup_2026_11_01/`** — Graph optimality/coloring audit, multiword correction panels (JFLEG, archived GitHub Typo Corpus), and fixed-depth / coarse-pool neural reranking diagnostics (`cross-encoder/ms-marco-MiniLM-L-6-v2`).
- **`codex_followup_2026_11_05/` & `self_review_2026_11_05/`** — 36-query sensitivity/ablation panel, tiny-domain exact-dyadic arithmetic soundness audit, complete-cohort 970-query graph replay, 21-weight support diagnostic, and original-qrel stratification.
- **`utk_adapter_study/`** — Bounded native NLP score-segment pilot on 128 WANDS queries.
- **`pool_study/` & `exact_pool_study/`** — Historical candidate-pool studies on ArguAna and SciDocs.

## 4. Supporting Browser Demonstrator (`webapp/`, `application_study/`)

`webapp/dist/index.html` is a static entry point backed by a Web Worker (`worker.mjs`), a fixed-point integer character BM25 certifier (`engine.mjs`), and a finite possible-result pool module (`pool.mjs`). All computation runs locally in the browser under smaller input caps (500 documents, 500,000 characters, 16 query tokens). `application_study/` contains the 288-case authored audit and independent Python integer oracle.
