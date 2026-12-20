# N-Gram

Local tools for exploring lexical retrieval and checking whether a top-ranked result remains within a chosen depth under a finite set of query edits.

The project includes a browser demonstrator and a Python command-line reference implementation. Both operate on a fixed corpus and scorer. The browser tool keeps uploaded text in the browser and performs indexing and ranking in a Web Worker.

## Browser demonstrator

Open the static application through a local server. No account, API key or build step is required.

```bash
python3 -m http.server 4173 --directory webapp/dist
```

Visit <http://localhost:4173>. You can load the included sample corpus or provide a local JSON/CSV corpus, configure a finite typo channel and budget, inspect the rank bound and a concrete edit witness, and export a verification record. Browser resource limits are described in the app.

## Python command line

Python 3.12 is supported. The example uses pinned BEIR corpus files, which are downloaded into a local data directory. Raw corpus files and generated indexes are excluded from Git.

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

Supported dataset identifiers are `scifact`, `nfcorpus` and `fiqa`. The download script verifies the pinned source revision and each downloaded file. The certificate applies to the finite single-token deletion, adjacent-swap, repeated-character and QWERTY-neighbor edits implemented in `round3/core.py`. A budget counts changed original token positions. Ties are counted against the reference result.

The reported rank is a safe upper bound under the selected scorer and edit set. An inconclusive bound does not establish that the result can be displaced. The tool makes no guarantee about relevance labels, semantic preservation, unrestricted spelling errors or downstream answers.

## Project map

| Path | Purpose |
| --- | --- |
| `round3/core.py` | Character n-gram BM25 index and finite token variants |
| `round3/screening.py` | Conservative whole-index candidate screening |
| `round3/rank_bound.py` | Shared-query margin bounds and affine relaxation |
| `round3/compatibility.py` | Sound incompatibility groups for rank counting |
| `round3/enumeration.py` | Exact enumeration when a query lattice fits the configured limits |
| `round3/prepare_index.py` | Build a local index for a pinned corpus |
| `round3/certify_query.py` | Query-level certificate command |
| `webapp/` | Static browser application, sample data and local usage guide |
| `docs/ARCHITECTURE.md` | Component overview and scope |

## Data and licenses

Project source is licensed under the MIT License. The bundled synthetic sample and the typo dictionary have separate terms listed in [`webapp/DATA_LICENSE.md`](webapp/DATA_LICENSE.md). The Python example downloads public BEIR collections from pinned Hugging Face dataset revisions. Check the dataset cards and original collection terms before using or redistributing them. Downloaded corpora and indexes remain local.

## Development

The browser source has no package installation step. From `webapp`, the existing unit checks can be run with Node.js 24 or newer.

```bash
cd webapp
node test-engine.mjs
node test-pool.mjs
```

Python component tests are in `round3/test_*.py`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for code style and pull-request guidance.

## Tiếng Việt

N-Gram gồm một ứng dụng chạy cục bộ trên trình duyệt và công cụ Python để kiểm tra cận hạng top‑k dưới một ngân sách lỗi gõ hữu hạn. Ứng dụng trình duyệt xử lý văn bản trong máy người dùng. Chứng nhận chỉ có hiệu lực với corpus, bộ chấm điểm và tập phép sửa đã chọn. Tài liệu về cách dùng nằm ở [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) và trong giao diện ứng dụng.
