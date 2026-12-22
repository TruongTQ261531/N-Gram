# Supporting Browser Demonstrator

Static browser application accompanying Supplementary Appendix I of *Bounding the Worst-Case: Certified Lexical Retrieval under Shared Query Edits*. It runs locally without a build step or external server, allowing interactive inspection of worst-case rank bounds and possible-result pools on the bundled sample corpus or a local JSON/JSONL/CSV file.

## Run locally

From the repository root:

```bash
python3 -m http.server 4173 --directory webapp/dist
```

Open `http://localhost:4173`.

## Component tests

Node.js 22+ is used for the engine and pool unit checks (no `npm install` required):

```bash
node webapp/test-engine.mjs
node webapp/test-pool.mjs
```

## Scope and limits

- Uses a fixed-point integer character 3-, 4-, and 5-gram BM25 scorer (scale $10^6$), separate from the float64 retention scorer in [`round3/`](../round3/).
- Browser limits are 500 documents, 500,000 characters, and 16 retained query tokens.
- All indexing, certification, and exports execute locally in a Web Worker.
- See [`DATA_LICENSE.md`](DATA_LICENSE.md) and `dist/data/data-license.json` for attribution and license terms (CC0-1.0 sample corpus; CC BY-SA 3.0 codespell-derived dictionary subset).
