# Certified lexical retrieval under shared query edits

[![Checks](https://github.com/TruongTQ261531/N-Gram/actions/workflows/ci.yml/badge.svg)](https://github.com/TruongTQ261531/N-Gram/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)

N-Gram provides a Python reference implementation and a local browser application for checking top-k retention in lexical retrieval under a finite query-edit policy. A single edited query is scored against every document in the fixed index.

## Quick start: use the browser application

The static app runs locally without a build step or API key.

```bash
python3 -m http.server 4173 --directory webapp/dist
```

Open <http://localhost:4173>. Load the bundled sample corpus or a local JSON/CSV file, choose an edit policy and budget, then inspect the rank bound and any available edit witness. Indexing and scoring run in a browser Web Worker.

## Python command line

The Python implementation supports Python 3.12. The example downloads pinned BEIR source files and builds an index locally. Corpus files and generated indexes are excluded from Git.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r round3/requirements.txt
cd round3
python download.py
python prepare_index.py --dataset scifact
python certify_query.py \
  --dataset scifact \
  --query "vitamin deficiency affects bone growth" \
  --budget 2 \
  --k 10
```

Supported dataset identifiers are `scifact`, `nfcorpus` and `fiqa`. The downloader verifies the pinned dataset revision and downloaded file hashes. See [Python usage](round3/README.md) and [data terms](round3/DATA_LICENSE.md) before downloading a corpus.

## Project guide

| Location | Purpose |
| --- | --- |
| [`round3/core.py`](round3/core.py) | Character n-gram BM25 index and finite query-token alternatives |
| [`round3/screening.py`](round3/screening.py) | Conservative whole-index candidate screening |
| [`round3/rank_bound.py`](round3/rank_bound.py) | Shared-query margin bounds and affine relaxation |
| [`round3/compatibility.py`](round3/compatibility.py) | Sound incompatibility groups for rank counting |
| [`round3/enumeration.py`](round3/enumeration.py) | Exact counting when the finite state space fits its configured limit |
| [`round3/certify_query.py`](round3/certify_query.py) | Command-line certificate output |
| [`webapp/`](webapp/) | Static application, sample data and local usage guide |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Component overview and operating scope |

## Guarantees and boundaries

- The Python scorer uses character 3-, 4- and 5-grams, BM25 weights and NFC/casefold normalization. Query input is limited to the first 32 normalized tokens.
- Each original query token may remain unchanged or take one deletion, adjacent swap, repeated-character or QWERTY-neighbor substitution. The edit budget counts changed original token positions.
- The same edited query is applied to the full fixed index. Ties count against the clean-query winner. A sound upper rank bound at or below k certifies its retention for the declared edit set.
- An inconclusive bound does not establish that the result can be displaced. Certificates do not establish relevance, semantic preservation, behavior under unrestricted edits or quality of downstream systems.
- The browser app uses a separate integerized scorer and smaller input limits. Its results and Python certificates apply to their respective index and scoring configurations.

## License, data and contributions

Project source is licensed under the [MIT License](LICENSE). Bundled browser data and spelling variants have separate terms in [`webapp/DATA_LICENSE.md`](webapp/DATA_LICENSE.md) and `webapp/dist/data/data-license.json`. Downloaded BEIR collections retain their upstream terms. Raw corpora, local indexes and user-provided text are not included in Git.

Please see [`CONTRIBUTING.md`](CONTRIBUTING.md) for development guidance. Browser checks run with Node.js 24 or newer. Python component checks are in `round3/test_*.py`.
