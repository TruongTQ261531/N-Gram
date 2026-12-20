# Browser application

A static browser tool for inspecting lexical retrieval under a configurable finite typo channel. It loads the bundled sample automatically and also accepts local JSON and CSV files.

## Run locally

From the repository root, serve the static files with Python.

```bash
python3 -m http.server 4173 --directory webapp/dist
```

Open <http://localhost:4173>. Node.js 24 or newer is only needed for the application checks.

```bash
cd webapp
node test-engine.mjs
node test-pool.mjs
```

## Processing and exports

Corpus text is indexed inside a Web Worker. Queries, uploaded files and generated exports remain in the browser. The app does not post visitor text to a project server. Exports can contain loaded document text or identifiers. Review an export before sharing it.

The browser application uses a fixed-point character 3-, 4- and 5-gram BM25 scorer. Its input, document-count, character-count and edit-depth limits are intentionally small. It displays the selected edit policy, conservative rank bounds and a concrete witness when a tested edit moves a document beyond the selected depth.

## Data and rights

The bundled sample is illustrative. It does not represent a production index or real user query traffic. See [`DATA_LICENSE.md`](DATA_LICENSE.md) and `dist/data/data-license.json` for source attribution and data terms. The static application code is covered by the project MIT License.
