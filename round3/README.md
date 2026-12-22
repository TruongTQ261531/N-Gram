# Discrete Shared-Query Retention Certifier (`round3/`)

Core Python implementation and archived experiments for **Sections 3–6** (Table 2) and **Supplementary Appendices G, H, N.1, and R** of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Summary of Archived Results ($B = 2, K = 10$)

- **Independent replication (970 queries; Table 2):**
  - SciFact (199): Best LP + enum `115 (57.79%)` vs. Discrete `123 (61.81%)` ($\Delta = +4.02$, 95% CI `[+1.51, +7.04]`, $p_{\text{Holm}} = 0.015625$).
  - NFCorpus (223): Best LP + enum `41 (18.39%)` vs. Discrete `45 (20.18%)` ($\Delta = +1.79$, 95% CI `[+0.45, +3.59]`, $p_{\text{Holm}} = 0.125000$).
  - FiQA (548): Best LP + enum `71 (12.96%)` vs. Discrete `91 (16.61%)` ($\Delta = +3.65$, 95% CI `[+2.19, +5.29]`, $p_{\text{Holm}} = 5.72 \times 10^{-6}$).
  - Total: Best LP + enum `227` vs. Discrete `259` (+32 certificates).
- **Primary confirmation (300 queries; Appendix N.1, Table S18):** 100 queries per corpus at $B \in \{1, 2, 3\}, K = 10$ kept strictly separate from the independent replication.
- **Exploratory 10-query B1/B2/B3 timing profile (Appendix G, Table S11)** and **archival combined execution costs (Appendix H, Table S12)**.

## Key Modules

| File | Role |
| --- | --- |
| `core.py` | Character 3-, 4-, 5-gram BM25 (`k1 = 1.2`, `b = 0.75`), `NFC`/casefold normalization (≤ 32 tokens), finite per-token edit channel |
| `screening.py` | Conservative full-corpus candidate screening |
| `rank_bound.py` | Exact pairwise maxima, cutting-plane custom LP, and compact generic LP controls with outward IEEE-754 enclosures |
| `compatibility.py` | Outward support and 2D Pareto DP incompatibility proofs + clique cover (Proposition 1) |
| `enumeration.py` | Bounded exact state enumeration |
| `mip_reference.py` | SciPy/HiGHS numerical MILP control |
| `certify_query.py` | Command-line interface for certifying a single query |
| `verify_freeze.py`, `verify_archive.py` | Offline freeze and archive verifiers |

## Verification & CLI Usage

Verify frozen locks, unit tests, and archived predictions offline:

```bash
python round3/verify_freeze.py
python -m unittest discover -s round3 -p 'test_*.py'
python round3/verify_archive.py
```

Certify a single query on a locally prepared index (see [`REPRODUCE.md`](REPRODUCE.md) and [`DATA_LICENSE.md`](DATA_LICENSE.md)):

```bash
cd round3
python download.py
python run.py prepare --dataset scifact
python certify_query.py --dataset scifact --query "vitamin deficiency affects bone growth" --budget 2 --k 10
```
