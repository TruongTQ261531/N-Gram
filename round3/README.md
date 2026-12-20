# Python query certifier

This directory contains a command-line reference implementation for character n-gram BM25 retrieval and finite query-edit rank bounds.

## Setup

From the repository root, create a Python 3.12 environment and install the pinned packages.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r round3/requirements.txt
cd round3
python download.py
python prepare_index.py --dataset scifact
```

The downloader stores source files under `round3/data/`. The index is written to `round3/cache/`. Both directories are local and ignored by Git.

## Certify a query

```bash
python certify_query.py \
  --dataset scifact \
  --query "vitamin deficiency affects bone growth" \
  --budget 2 \
  --k 10
```

The JSON output gives a rank upper bound for the clean-query winner and details for the selected budget. A bound at or below `K` certifies retention under the declared finite edit set. Larger bounds can be inconclusive.

The implementation normalizes text with Unicode NFC and case folding. It builds character 3-, 4- and 5-gram BM25 weights. Each original query token may remain unchanged or take one deletion, adjacent swap, repeated-character or QWERTY-neighbor substitution. The budget counts changed original token positions, and ties count ahead of the reference result. Query input is limited to the first 32 normalized whitespace tokens.

## Modules

- `core.py` defines index scoring, token alternatives and conservative numeric intervals.
- `screening.py` removes documents that cannot reach the clean winner under the selected edit budget.
- `rank_bound.py` computes shared-query affine bounds.
- `compatibility.py` groups competitors when a sound incompatibility proof is available.
- `enumeration.py` evaluates the finite state lattice when it fits the configured resource limit.
- `replay.py` combines the bounds and produces certificate details.

The certificate applies only to the fixed index, scorer, edit set and numeric assumptions described above. It makes no claim about semantic preservation, relevance judgments, unrestricted spelling errors or downstream systems.
