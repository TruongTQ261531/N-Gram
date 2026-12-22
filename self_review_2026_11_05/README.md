# Complete-Cohort Graph Replay, Linear-Support Probe, and Qrel Stratification

Retrospective audit package accompanying **Section 6.4** and **Supplementary Appendix Q** (Tables S22–S24) of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Included Evidence

- **All-970 graph-component replay (`replay.py`, Appendix Q.1, Tables S22–S23):** Replays the original on-demand graph schedule (120 pair checks / 80 graph candidates) across all 970 queries with the identical frozen pairwise/LP/enumeration prefix, comparing full support/Pareto (`259` certificates) against equal-weight `(1/2, 1/2)` support (`250` certificates: 9 full-only, 0 support-only at $K = 10$).
- **First-fit schedule and Proposition S1 oracle tests (`test_graph_review.py`, Appendix Q.2):** Exhaustively verifies the unchanged first-fit scheduler across all 64 abstract 4-vertex incompatibility oracles and checks the additive separation family up to $M = 64$.
- **21-weight linear-support diagnostic (`linear_probe.py`, Appendix Q.3):** Tests weights $(\lambda, 1 - \lambda)$ for $\lambda \in \{0, 0.05, \dots, 1\}$ on all 285 positive Pareto checks from the 32 Discrete-over-LP gain queries, recertifying `155/285` edges (`130` unresolved).
- **Original-qrel stratification (`analyze.py`, Section 6.4, Appendix Q.4, Table S24):** Among 311 clean winners with a positive original judgment, Best LP / Discrete / MILP certify `145 / 158 / 160` (`13` Discrete gains over LP); among the 659 remaining queries (unjudged or judged nonpositive), they certify `82 / 101 / 100`.

## Verification

```bash
python -m self_review_2026_11_05.verify
python -m unittest self_review_2026_11_05.test_graph_review -v
```

To re-execute against a restored data directory:

```bash
python -m self_review_2026_11_05.replay --data "$DATA_ROOT"
python -m self_review_2026_11_05.linear_probe --data "$DATA_ROOT"
python -m self_review_2026_11_05.analyze
```
