# Full Finite-Domain UTK Controls (`RSA-FD` and `JAA-FD`)

Retrospective comparison package accompanying **Section 7.2** (Table 6) and **Supplementary Appendices M and M.1** (Table S17) of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*.

## Included Evidence

Evaluates instrumented Python adaptations of RSA (`RSA-FD`) and JAA (`JAA-FD`) on the complete correlated finite domain across all 128 WANDS queries (6,684 compact states, 42,994 products, $B = 2, k = 10$, 3 hash-rotated repeats per query, 120-second soft guard, 50M-cell cap, 1M arrangement-node cap):

| Method | Exact Queries | Median (ms) | P95 (ms) | Unknown Runs (of 384) |
| --- | ---: | ---: | ---: | ---: |
| Screen + batch | 128/128 | 16.74 | 53.57 | 0 |
| Parent projection / quotient | 128/128 | 72.87 | 102.14 | 0 |
| Screen + RSA-FD | 126/128 | 191.22 | 6718.95 | 6 |
| Screen + JAA-FD | 127/128 | 173.25 | 6026.41 | 3 |

In the supplemental node-uncapped pass (`profile.py`, Appendix M.1, Table S17), both `Screen + RSA-FD` and `Screen + JAA-FD` complete `127/128` queries exactly (`208.10 ms` and `167.59 ms` median, respectively). All exact outputs match independent unprojected whole-text replay (`replay.py`, `audit_sources.py`), and unknowns are verified for containment. These are instrumented Python adapters, not native C++ RSA/JAA benchmarks.

## Verification

```bash
python -m unittest utk_full_domain_2026_11_01.test_algorithms utk_full_domain_2026_11_01.test_archive -v
python -m utk_full_domain_2026_11_01.check_archive
sha256sum --quiet -c utk_full_domain_2026_11_01/checksums.sha256
```

See [`PROTOCOL.md`](PROTOCOL.md), [`METHOD_MAPPING.md`](METHOD_MAPPING.md), and [`RESOURCE_PROFILE.md`](RESOURCE_PROFILE.md) for algorithm adaptation details and resource bounds.
