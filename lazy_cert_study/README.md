# Pre-Deployment Candidate Pools on WANDS (`lazy_cert_study/`)

Implementation and locked confirmation archive for **Section 7** (Table 5) and **Supplementary Appendices J and N.5** (Table S14, Figure S1) of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Summary of Archived Results ($B = 2, k = 10$, 128 WANDS Queries, 42,994 Products)

- **Offline exact union construction (Table 5):**
  - Full-query batched enumeration: `70.14 ms` median (`128/128` exact)
  - Parent projection / quotient: `120.23 ms` median (`128/128` exact)
  - Screen + parent: `33.73 ms` median (`128/128` exact)
  - **Screen + batch (frozen):** `24.39 ms` median (`128/128` exact)
- **Matched offline speedup:** `Screen + batch` is faster on **107/128** queries than the faster per-query original control, with paired geometric speedup **2.3474×** (95% bootstrap CI `[2.0824, 2.6293]`, Holm-adjusted one-sided sign-test $p = 4.48 \times 10^{-15}$).
- **Pool compression & relevance context:** Median pool shrinks from **2,613** products after screening (Proposition 2) to **45** in the exact union across all 6,684 compact query states. Clean nDCG@10 of the unchanged integer scorer is `0.63160` (`76.875%` top-10 judgment coverage).
- **Short-session boundary (Section 7.3, Appendix J, Table S14):** Including startup cost over 20 requests yields control-to-method ratio **0.7472** (`38/128` wins; `0.4595` and `1/128` wins on repeated-20 sessions). No interactive acceleration is demonstrated.

## Verification

```bash
python -m unittest lazy_cert_study.test_core -v
sha256sum --quiet -c lazy_cert_study/checksums.sha256
python -m lazy_cert_study.verify_archive lazy_cert_study/results/development-v4.jsonl.gz --phase development
python -m lazy_cert_study.verify_archive lazy_cert_study/results/confirmation.jsonl.gz --phase confirmation
```

See [`PROTOCOL.md`](PROTOCOL.md), [`THEORY.md`](THEORY.md), and [`DATASET.md`](DATASET.md) for the locked WANDS protocol, mathematical proofs, and upstream dataset provenance. Raw WANDS files are not redistributed here.
