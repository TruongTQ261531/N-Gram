# Retrospective Runtime, MILP, Backend-Bridge, and UTK Conformance Protocol

This protocol governs the retrospective audits reported in **Supplementary Appendices A.1, E, K, and L**. All runs are retrospective and do not replace the locked primary confirmation or independent 970-query replication tests.

## 1. Whole-Pipeline Retention Runtime & MILP Control (Appendices A.1, K)

- **Queries:** All 199 SciFact, 223 NFCorpus, and 548 FiQA independent replication queries locked in `scope.json` ($B = 2, K = 10$).
- **Methods:** `Best LP + enum` (custom + generic LP), `Discrete` (default caps), and `MILP + enum` (SciPy/HiGHS, 1-second time limit, 2-million-entry cap) on identical outward-enclosed margin inputs.
- **Execution:** Sequential datasets, hash-rotated method order per query, one numerical thread (`OMP/OPENBLAS/MKL/NUMEXPR = 1`), shared immutable warm index only. All first-pass queries (including resource fallbacks) remain in the denominator; a fixed 48-query subset per corpus has two extra rotated repeats strictly for noise diagnostics.

## 2. Matched Numerical-Backend Bridge (Appendix E)

- **Queries & states:** All 128 WANDS queries, 6,684 compact-lattice states, and 42,994 products.
- **Backends:** `integer/lowercase` (scale $10^6$), `float64/lowercase`, and `float64/casefold` (rebuilt vocabulary/weights on the fixed products).
- **Audits:** Coefficient quantization bound (Eq. E.1) followed by outward dot-product enclosures and exact dyadic boundary checks (up to 256 ambiguous documents per state).

## 3. Native UTK Conformance Fixture (Appendix L)

- **Fixture:** Three-record exact score fixture separating finite endpoints (`{1, 2}`) from continuous region union (`{1, 2, 3}`). Upstream source restrictions are respected; no third-party C++ sources or binaries are redistributed.
