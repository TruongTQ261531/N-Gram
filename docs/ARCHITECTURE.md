# Architecture

N-Gram contains two ways to inspect lexical retrieval under query edits. The Python reference implementation builds an index from a pinned corpus and computes a conservative worst-rank bound. The browser application lets a user run the same kind of inspection on a small sample or a corpus loaded locally.

## Python reference implementation

1. `download.py` fetches corpus files from the pinned BEIR dataset revisions and checks their source hashes.
2. `prepare_index.py` normalizes document text and builds a local character 3-, 4- and 5-gram BM25 index.
3. `core.py` creates the finite alternatives for each original query token and evaluates the resulting shared query states.
4. `screening.py` safely removes documents that cannot reach the clean winner under the selected budget.
5. `rank_bound.py`, `compatibility.py` and `enumeration.py` combine conservative margin bounds, sound incompatibility groups and exact enumeration when the finite state space is small enough.
6. `certify_query.py` reports the upper bound and the query, index and budget information needed to interpret it.

The same edited query is applied to every document. A sound upper rank bound at or below `K` establishes retention for the declared finite edit set. The tool counts ties against the clean winner. If a configured resource cap prevents a tight bound, the result may remain inconclusive.

## Browser application

`webapp/dist/index.html` is the static entry point. `app.mjs` manages the interface and transfers text and settings to `worker.mjs`. `engine.mjs` holds normalization, scoring, edit generation and verification logic. `pool.mjs` creates a possible-result pool and replays an edited query against it. Work runs in a Web Worker in the browser.

The bundled sample data is small and illustrative. The browser app limits corpus size and edit depth. It does not upload visitor text to a project service.

## Scope

The Python and browser implementations have separate numeric representations and input limits. A certificate is valid only for the scorer, corpus, token normalization, edit channel, budget and tie policy used to produce it. It does not assess relevance or meaning preservation and does not certify a reranker or generated response.
