# Graph Refinement, Multiword Correction Panels, and Neural Cascade Controls

Retrospective evaluation package accompanying **Section 8** (Table 7) and **Supplementary Appendices B, D.2, and F** (Tables S5, S8, and S10) of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Included Evidence

- **Graph construction vs. coloring audit (`graph.py`, `run_graph.py`, `refine.py`, `schedule_certificate.py`, Appendix B, Table S5):**
  - Verifies Proposition S1 (last-representative clique witnesses $\chi(\overline{G_Q}) = \omega(\overline{G_Q})$) across all 266 verified robust graphs from the default 120-check schedule.
  - Evaluates complete pair proofs + DSATUR coloring on all 7 verified robust queries missed by default Discrete (`NFCorpus PLAIN-2240`, `PLAIN-1141`; `FiQA 10122`, `4102`, `7747`, `1150`, `89`), resolving all `7/7` $K = 10$ decisions.
- **Multiword observed-correction panels (`multiword.py`, `gtc.py`, `replay_multiword.py`, Appendix D.2, Table S8):**
  - Evaluates 200 hash-selected multiword pairs per source under the unchanged full retention channel: JFLEG human ref0 (`9` at $B=1$, `11` at $B=2$, `22` over 32 tokens), JFLEG Enchant (`51` at $B=1$, `55` at $B=2$, `30` over 32 tokens), and archived GitHub Typo Corpus English (`89` at $B=1$, `91` at $B=2$, `25` over 32 tokens). Raw texts are not redistributed.
- **Neural reranking and candidate-restriction diagnostics (`neural*.py`, `fixed_depth.py`, `replay_cascade.py`, Table 7, Appendix F, Table S10):**
  - Evaluates pinned `cross-encoder/ms-marco-MiniLM-L-6-v2` (FP32 ONNX, verified against PyTorch FP32 on all 6,175 raw-union pairs; max logit discrepancy `1.19e-5`, `128/128` ordered top-10 agreement).
  - Full-domain lexical replay confirms `67,571` distinct memoized neural inputs for both whole-corpus and precomputed-$U_{10}$ controls across all 6,684 states.
  - Coarse-pool diagnostic on 16 fixed queries (`U` vs. `P`, Table S10): `52.78×` cost ratio, `65.0%` mean neural top-10($P$) containment in $U$ (`14/16` queries lose items).
  - Fixed-depth clean controls across all 128 queries (Table 7): exact union $U$ (`0.66951` nDCG@10, `128/128` statically complete) vs. BM25 top-50 (`0.67234`, `0.794×` cost, `7/128` statically complete) and BM25 top-100 (`0.67556`, `1.501×` cost, `14/128` statically complete).

## Verification

```bash
python -m unittest argon_followup_2026_11_01.test_graph argon_followup_2026_11_01.test_multiword -v
python -m argon_followup_2026_11_01.check_archive
sha256sum --quiet -c argon_followup_2026_11_01/checksums.sha256
```

Source provenance metadata is recorded in `MODEL_SOURCE.json`, `ONNX_SOURCE.json`, `JFLEG_SOURCE.json`, and `GTC_SOURCE.json`.
