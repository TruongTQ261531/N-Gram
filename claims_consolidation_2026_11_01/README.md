# All-Query Label-Free Refinement Replay and Correlated-Choice Fixture

Retrospective study package accompanying **Section 6.3** (Table 4) and **Supplementary Appendices C, N.2, and N.4** (Table S6) of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Included Evidence

- **Label-free all-query refinement replay (`run.py`, `analyze.py`, Table 4, Appendix C & N.4):** Runs the full-pair proof + DSATUR coloring refinement across all 970 independent replication queries (`B = 2, K = 10`) with routing conditioned solely on default bounds, candidate counts, and zero-witness status; decision labels are joined only after execution.
  - Certifies **266/266** verified robust queries (`123 / 47 / 96`) and **0/704** verified nonrobust queries.
  - 178 queries enter pair construction (`171` nonrobust, `0` guard hits, `0` capped pair checks).
  - Total additional refinement runtime is **121.792 s** (**120.198 s** on nonrobust queries and **1.594 s** on robust queries).
- **Correlated-choice finite fixture (`results/costcert_fixture.json`, Appendix N.2):** Brute-force verification for $M \in \{2, 3, 4, 5\}$ illustrating the separation between correlated shared-choice bundles (rank $\le 2$) and free integer vote allocation (rank $M + 1$).

## Verification

```bash
python -m unittest claims_consolidation_2026_11_01.test_routing -v
python -m claims_consolidation_2026_11_01.check_archive
sha256sum --quiet -c claims_consolidation_2026_11_01/checksums.sha256
```

To re-execute on a restored data directory without overwriting archived outputs:

```bash
python -m claims_consolidation_2026_11_01.run --data /path/to/restored-data --output /path/to/fresh-run
```
