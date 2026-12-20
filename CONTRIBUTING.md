# Contributing

Contributions to the browser tools, Python implementation and project documentation are welcome. Open an issue or pull request with a short description of the intended change and its user-facing effect.

## Development

- Keep browser code dependency-light and compatible with the supported browsers.
- Keep Python changes compatible with Python 3.12 and the pinned dependencies in `round3/requirements.txt`.
- Add or update focused checks when changing ranking, token edits, bounds, file parsing or exports.
- Preserve conservative tie handling and document the scorer, edit operations and resource limits affected by a change.
- Do not commit downloaded corpora, local indexes, personal input text, credentials or generated caches.
- Respect the separate data terms in `webapp/DATA_LICENSE.md` and upstream dataset cards.

Run browser checks from `webapp` with Node.js 24 or newer.

```bash
node test-engine.mjs
node test-pool.mjs
```

Run Python component checks from the repository root.

```bash
python -m unittest discover -s round3 -p 'test_*.py' -v
```

## Pull requests

Keep pull requests focused. Explain behavior changes, update the project documentation when needed and include the commands used to validate the change.
