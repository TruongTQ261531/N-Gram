# Supporting Browser Demonstrator Audit (`application_study/`)

Offline audit and independent Python integer-score oracle accompanying the supporting browser demonstrator in **Supplementary Appendix I** of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Summary

- **Authored fixture:** 48 sample documents, 48 query seeds across 12 topic families, and 288 English/Vietnamese cases spanning 334,815 exhaustive states under the fixed-point integer character BM25 scorer (scale $10^6$, 16-token limit).
- **Independent verification:** `verify_oracle.py` and `check_archive.py` re-verify every stored integer score, pairwise/cover bound, and exhaustive oracle rank offline.
- **Browser application:** See [`webapp/README.md`](../webapp/README.md) to run the static local demonstrator and [`DATA_LICENSE.md`](DATA_LICENSE.md) for source terms.

## Verification

```bash
node webapp/test-engine.mjs
node webapp/test-pool.mjs
python application_study/check_archive.py
```
