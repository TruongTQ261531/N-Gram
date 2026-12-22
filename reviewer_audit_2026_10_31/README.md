# Whole-Pipeline Runtime, MILP Control, Backend Bridge, and Native UTK Conformance

Retrospective evaluation package accompanying **Sections 6.2, 6.4, and 8** and **Supplementary Appendices A.1, E, K, and L** of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Included Evidence

- **All-query warm-index runtime & MILP control (`retention.py`, Appendices A.1 & K, Tables S1 & S15):** Executes Best LP + enum, Discrete, and MILP + enum on all 970 independent replication queries (`199 / 223 / 548`) in hash-rotated order with one numerical thread. MILP + enum certifies `260` queries (`123 / 47 / 90`) vs. `259` for Discrete (`123 / 45 / 91`) and `227` for Best LP (`115 / 41 / 71`). Paired geometric ratios of MILP time to Discrete time are `1.50` (SciFact), `3.92` (NFCorpus), and `1.56` (FiQA).
- **Discordant-query verification (`verify_discordant.py`, Appendix A.1):** Exhaustive larger-cap audit confirming upper rank enclosures ≤ 10 on all 34 coverage-discordant queries across LP, Discrete, and MILP.
- **Matched numerical-backend bridge (`bridge.py`, `bridge_refinement.py`, Appendix E, Table S9):** Compares `integer/lowercase`, `float64/lowercase`, and `float64/casefold` across all 128 WANDS queries (6,684 compact states). Both float backends agree on `128/128` exact unions and `128/128` $K = 10$ retention decisions; 1 state top-$k$ set and 1 worst rank differ under casefolding.
- **Native UTK conformance fixture (`native_utk.py`, Appendix L):** Exact three-record continuous-versus-finite conformance fixture demonstrating continuous-region union slack (`{1, 2}` vs. `{1, 2, 3}`). Third-party UTK sources and binaries are not redistributed.

## Verification

```bash
python -m unittest discover -s reviewer_audit_2026_10_31 -p 'test_*.py' -v
python -m reviewer_audit_2026_10_31.check_archive
sha256sum --quiet -c reviewer_audit_2026_10_31/checksums.sha256
```

All original source files, model fingerprints, and locked query IDs are recorded in `scope.json`. For full reruns, restore pinned corpora/indexes into an external cache directory with `restore_data.py` and run datasets sequentially using one numerical thread without overwriting archived results.
