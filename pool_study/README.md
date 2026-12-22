# Historical Candidate Pool Study (`pool_study/`)

Historical 16-token candidate-pool archive on ArguAna (8,674 documents) and SciDocs (25,657 documents) accompanying **Supplementary Appendix I** (Table S13) of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Summary (Table S13; 64 Queries/Corpus, $B = 2, k = 10$, 16 Retained Tokens)

| Corpus | Independent | Coupled | Fixed Split | Adaptive | Exact Union | Projected Median Edits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ArguAna | 285.91 | 139.16 | 108.69 | 72.97 | 27.77 | 45 |
| SciDocs | 632.73 | 305.75 | 212.41 | 135.08 | 37.16 | 35 |

Projected break-even edit counts are historical model-based calculations, not observed session speedups. See Section 7 of the main article (`lazy_cert_study/`) for the untruncated full-query WANDS evaluation.

## Verification

```bash
python pool_study/test_core.py
python pool_study/check_archive.py
```

See [`PROTOCOL.md`](PROTOCOL.md), [`THEORY.md`](THEORY.md), and [`DATA_LICENSE.md`](DATA_LICENSE.md) for locked configuration and upstream dataset terms.
