# Retrospective Graph, Multiword Correction, and Neural Cascade Protocol

This protocol documents the three retrospective evaluation tracks reported in **Section 8** (Table 7) and **Supplementary Appendices B, D.2, and F** (Tables S5, S8, and S10). All earlier locked results remain unchanged.

## 1. Graph Construction vs. Coloring Audit (Appendix B)

- **Scope:** All 266 verified robust queries ($B = 2, K = 10$) from the independent replication cohort.
- **Same-graph audit:** Compute exact minimum coloring $\chi(\overline{G_Q})$ and maximum clique $\omega(\overline{G_Q})$ on each original 120-check partial graph and record last-representative clique witnesses (Proposition S1).
- **Full-pair refinement:** On the 7 robust cases missed by default Discrete, evaluate all candidate pairs using the unchanged outward support/Pareto proofs and compare first-fit, DSATUR, and exact coloring.

## 2. Multiword Observed-Correction Panels (Appendix D.2)

- **Sources:** JFLEG (`ee06ff8`, human reference 0 and Enchant-spellchecked targets) and the 2020-09-06 Internet Archive capture of the GitHub Typo Corpus (`is_typo=true`, English fields).
- **Selection:** Require unequal normalized strings, at least 2 tokens per side, and at most 2,048 codepoints per side; select 200 unique pairs per panel by fixed SHA-256 hash order prior to membership evaluation.
- **Evaluation:** Unchanged full retention-channel generator and minimum-cost DP at $B = 1$ and $B = 2$; overlength (> 32 tokens) cases remain in the denominator. Raw source texts are not redistributed.

## 3. Neural Cascade and Candidate-Restriction Diagnostics (Section 8, Appendix F)

- **Model:** Pinned `cross-encoder/ms-marco-MiniLM-L-6-v2` (commit `233902d`), FP32 ONNX export, 4 CPU threads, length-sorted batches of 32, dynamic padding within a 256-token window, verified against PyTorch FP32 on all 6,175 raw-union pairs.
- **Controls:**
  1. Full-domain lexical input replay across all 128 WANDS queries and 6,684 states (`whole-corpus` vs. `precomputed-U10` lexical top-10 inputs).
  2. Coarse-pool restriction diagnostic on 16 fixed hash-selected queries comparing `U10` against coarse pool `P`.
  3. Fixed-depth clean-pool controls across all 128 queries comparing `U`, tie-inclusive BM25 top-50, and BM25 top-100 on raw nDCG@10, 16-query matched cost ratio, and static completeness across all 6,684 states.
