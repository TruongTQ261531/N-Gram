# Exact Decision-Level Audit, Independent Resource Profiles, and Observed-Type Pilot

Retrospective verification package accompanying **Sections 6.3 and 8** (Table 3) and **Supplementary Appendices A.2 and D.1** (Tables S2–S4 and S7) of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Included Evidence

- **Exact 970-query decision audit (`decisions.py`, Table 3, Appendix N.3):** Resolves all 970 independent replication queries at $B = 2, K = 10$ into **266 robust** (`123 / 47 / 96`) and **704 nonrobust** (`76 / 176 / 452`) cases with zero unknown outcomes. Negative witnesses are verified using exact dyadic arithmetic (693 point witnesses + 11 zero-reference cases); positive labels use exhaustive upward-rounded margin enclosures (2M states / 500M state-candidate cells).
- **Independent resource-profile diagnostics (`budgets.py`, `wide_enum.py`, Appendix A.2, Tables S2–S3):** Evaluates six resource profiles (Discrete `(10,30)`, `(40,120)`, `(160,480)` and MILP `0.1 s`, `1 s`, `5 s`) plus matched wide enumeration on the fixed 48-query-per-corpus panel (144 queries).
- **Eight-case robust boundary diagnostic (`boundary.py`, Appendix A.2, Table S4):** Stress diagnostic on all 8 verified robust queries missed by at least one original default method ($R \setminus (C_D \cap C_M)$): extended Discrete `(160, 480)` certifies `7/8`; 5-second MILP and wide enumeration certify `8/8`.
- **Observed-misspelling type pilot (`typos.py`, Appendix D.1, Table S7):** 100 hash-preselected pairs from Roger Mitton's Wikipedia misspelling corpus evaluated under the unchanged full retention channel (`55/100` covered at $B = 1$ and $B = 2$, 95% Wilson CI `[45.2%, 64.4%]`). No raw source text is redistributed.

## Verification

```bash
python -m unittest discover -s decision_audit_2026_10_31 -p 'test_*.py' -v
python -m decision_audit_2026_10_31.check_archive
sha256sum --quiet -c decision_audit_2026_10_31/checksums.sha256
```

Source locks and query selections are preserved in `DECISION_FREEZE.json`, `BUDGET_FREEZE.json`, `WIDE_ENUM_FREEZE.json`, `BOUNDARY_FREEZE.json`, and `TYPO_FREEZE.json`.
