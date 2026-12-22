# Retrospective Component/Budget Sensitivity Panel and Tiny-Domain Soundness Audit

Retrospective validation package accompanying **Supplementary Appendices O and P** (Tables S20–S21 and Figure S2) of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Included Evidence

- **36-query component and edit-budget sensitivity panel (`experiments.py`, `run.py`, Appendix O.1, Tables S20–S21):** 12 hash-selected, length-stratified queries per corpus (`selection.json`), executing 684 whole-pipeline runs (11 configurations at $B = 2$; 4 principal methods at $B = 1, 3$) and 2,736 thresholded decisions at $K \in \{1, 5, 10, 20\}$ (`results/ablation.csv`, `results/sensitivity.csv`).
- **Complete-cohort join, disagreements, and archived runtime summary (`extract.py`, Appendix O.2):** Joins all 970 replication queries without duplicates (`results/query_level.csv`), retains all 34 coverage-disagreement cases (`results/disagreement_cases.csv`), and exports per-corpus archived timing percentiles (`results/runtime_summary_970.csv`).
- **Independent tiny-domain exact-dyadic arithmetic soundness audit (`soundness.py`, Appendix P):** 12 fully enumerated 16-document synthetic corpora across 11 configurations and $B \in \{1, 2, 3\}$ (`396` checks, `185` nonvacuous positive decisions, zero unsound bounds; `results/correctness_cases.jsonl`).

Detailed summaries remain in [`ABLATION_REPORT.md`](ABLATION_REPORT.md), [`DISAGREEMENT_ANALYSIS.md`](DISAGREEMENT_ANALYSIS.md), [`RUNTIME_ANALYSIS.md`](RUNTIME_ANALYSIS.md), and [`SOUNDNESS_AUDIT.md`](SOUNDNESS_AUDIT.md).

## Verification

```bash
python -m unittest codex_followup_2026_11_05.test_experiments -v
python -m codex_followup_2026_11_05.verify
```

To re-execute into a fresh output directory on restored corpus data:

```bash
python -m codex_followup_2026_11_05.extract --data "$DATA_ROOT"
python -m codex_followup_2026_11_05.run --data "$DATA_ROOT" --output /path/to/fresh-run
python -m codex_followup_2026_11_05.soundness
python -m codex_followup_2026_11_05.analyze
python -m codex_followup_2026_11_05.verify
```
