# Bounded Native NLP Score-Segment Pilot (`utk_adapter_study/`)

Retrospective diagnostic package accompanying **Supplementary Appendix L.1** (Table S16) of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Summary of Archived Evidence

Evaluates continuous score segments $(1 - t)A + tB$ ($0 \le t \le 1$) between the raw query score vector $A$ and a hash-selected nonraw admissible state $B$ across the 128 WANDS queries ($B = 2, k = 10$, 42,994 products):

- **Exact rational oracle (`adapter.py`, `replay.py`):** Resolves `121/128` queries within the 4-million-pair cap (7 resource-unknown queries retained). Among the 121 resolved segments, **55** admit top-10 members absent from their two endpoint unions, and **15** contain **20** query–document memberships absent from the entire verified finite $B = 2$ lattice union.
- **Native UTK binary diagnostics (`run.py`, Table S16):** On the 121 resolved exported-grid segments, the locally built native RSA and JAA binaries match the exact tie-inclusive oracle on `43/121` (`17.78 ms` median) and `58/121` (`27.54 ms` median) queries, respectively. Upstream third-party C++ sources and binaries are not redistributed here.

## Verification

```bash
python -m unittest utk_adapter_study.test_adapter -v
python -m utk_adapter_study.check_archive
sha256sum --quiet -c utk_adapter_study/checksums.sha256
```

See [`PROTOCOL.md`](PROTOCOL.md) for the locked segment specification and quantization checks.
