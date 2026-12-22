# Historical Full-Query Exact Pool Audit (`exact_pool_study/`)

Historical full-query exact-pool audit on 16 ArguAna and 16 SciDocs queries accompanying **Supplementary Appendix I** of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Summary

All 32 full-query exact unions match their independent full-corpus oracles across every finite edit state. However, none of the measured 5- or 20-request distinct/repeated sessions beat ordinary memoized scoring on either dataset, showing that state-count compression alone does not establish interactive session speedup.

## Verification

```bash
python exact_pool_study/test_method.py
python exact_pool_study/test_fast_factors.py
python exact_pool_study/check_archive.py
```

See [`PROTOCOL.md`](PROTOCOL.md), [`THEORY.md`](THEORY.md), [`FACTOR_ADDENDUM.md`](FACTOR_ADDENDUM.md), and [`SESSION_ADDENDUM.md`](SESSION_ADDENDUM.md) for the locked experimental specification.
