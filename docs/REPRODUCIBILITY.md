# Reproducibility Guide

Run all commands from the repository root using **Python 3.12** on Linux (and **Node.js 22+** for the supporting browser demonstrator checks). No GPU, paid API, or new human annotation is required for offline archive verification or unit testing.

## 1. Offline Verification of All Archived Studies

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-all.txt
python verify_all.py
```

`verify_all.py` verifies all SHA-256 release manifests, frozen source/selection locks, and all 14 archived research stages covering Sections 4–8 and Supplementary Appendices A–R. Python assertions must remain enabled (do not pass `-O` or set `PYTHONOPTIMIZE`).

## 2. Unit and Component Tests

Run each study's unit suite in a separate Python process (several frozen modules use local top-level imports such as `core` or `method`):

```bash
python round3/verify_freeze.py
python -m unittest discover -s round3 -p 'test_*.py'
python -m unittest discover -s reviewer_audit_2026_10_31 -p 'test_*.py'
python -m unittest discover -s decision_audit_2026_10_31 -p 'test_*.py'
python exact_pool_study/test_method.py
python exact_pool_study/test_fast_factors.py
python pool_study/test_core.py
python -m unittest lazy_cert_study.test_core -v
python -m unittest utk_adapter_study.test_adapter -v
python -m unittest argon_followup_2026_11_01.test_graph argon_followup_2026_11_01.test_multiword -v
python -m unittest claims_consolidation_2026_11_01.test_routing -v
python -m unittest utk_full_domain_2026_11_01.test_algorithms utk_full_domain_2026_11_01.test_archive -v
python -m unittest codex_followup_2026_11_05.test_experiments -v
python -m unittest self_review_2026_11_05.test_graph_review -v
```

Browser demonstrator tests (no npm packages required):

```bash
node webapp/test-engine.mjs
node webapp/test-pool.mjs
```

## 3. Re-Executing Full Corpus Experiments

Use a **separate working copy** when re-executing benchmarks so frozen archival outputs are preserved intact. Raw corpora, compiled indexes, and restricted third-party UTK sources are intentionally excluded from Git and must be restored from their pinned upstream manifests under their respective distribution licenses.

Pin single-threaded BLAS/OpenMP execution where required by the study protocols:

```bash
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
```

Stage-specific reproduction guides:

| Study | Paper / Supplement | Instructions |
| --- | --- | --- |
| Core retention certifier & 970-query replication | Sections 4–6; App. G–H, N.1 | [`round3/REPRODUCE.md`](../round3/REPRODUCE.md) |
| Whole-pipeline runtime, MILP, and numerical-backend bridge | Sections 6.2, 8; App. A.1, E, K, L | [`reviewer_audit_2026_10_31/README.md`](../reviewer_audit_2026_10_31/README.md) |
| Exact decisions, resource profiles, and Mitton pilot | Sections 6.3, 8; App. A.2, D.1 | [`decision_audit_2026_10_31/README.md`](../decision_audit_2026_10_31/README.md) |
| All-query refinement replay & CostCert fixture | Section 6.3; App. C, N.2, N.4 | [`claims_consolidation_2026_11_01/README.md`](../claims_consolidation_2026_11_01/README.md) |
| Component/budget sensitivity & tiny-domain soundness | App. O, P | [`codex_followup_2026_11_05/README.md`](../codex_followup_2026_11_05/README.md) |
| Complete-cohort graph replay, support probe & qrel strata | Section 6.4; App. Q | [`self_review_2026_11_05/README.md`](../self_review_2026_11_05/README.md) |
| WANDS offline unions & session controls | Section 7; App. J, N.5 | [`lazy_cert_study/README.md`](../lazy_cert_study/README.md) |
| Full finite-domain UTK adapters (`RSA-FD`, `JAA-FD`) | Section 7.2; App. M, M.1 | [`utk_full_domain_2026_11_01/README.md`](../utk_full_domain_2026_11_01/README.md) |
| Bounded native NLP score-segment pilot | App. L.1 | [`utk_adapter_study/README.md`](../utk_adapter_study/README.md) |
| Graph audit, JFLEG/GTC panels & neural cascade controls | Section 8; App. B, D.2, F | [`argon_followup_2026_11_01/README.md`](../argon_followup_2026_11_01/README.md) |
| Historical ArguAna/SciDocs pools & browser demonstrator | App. I | [`pool_study/README.md`](../pool_study/README.md), [`exact_pool_study/README.md`](../exact_pool_study/README.md), [`application_study/README.md`](../application_study/README.md) |

Note: Fresh timing measurements, time-limited MILP rank bounds, and compressed archive bytes depend on hardware and solver state; preserve and document any differences when reproducing on another machine. The matched lexical/learned-sparse/dense retrieval comparison (Table 1, Appendix S) is distributed in its separate companion reproduction package.
