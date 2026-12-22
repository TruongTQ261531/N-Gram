# Contributing

Contributions that improve documentation, verification tooling, or usability of the certifier and browser demonstrator are welcome. Please preserve all frozen experimental records and cryptographic source locks.

## Guidelines

- **Preserve frozen evidence:** Do not modify archived per-query outputs, `FREEZE*.json` / `freeze.json` / `scope.json` files, or frozen Python modules hashed by existing study manifests unless opening a clearly separated new experiment.
- **Maintain conservative semantics:** Any modification to ranking, edit generation, screening, or bounding must preserve unfavorable tie-breaking and sound outward numerical enclosures.
- **Keep raw data out of Git:** Do not commit downloaded BEIR/WANDS/JFLEG/GTC corpora, compiled index caches, or restricted third-party UTK sources/binaries.
- **Report boundaries honestly:** Document scorer versions, edit channels, resource caps, and negative or unresolved outcomes alongside gains.

## Verification Before Opening a Pull Request

Run offline verification and component tests:

```bash
python verify_all.py
python -m unittest discover -s round3 -p 'test_*.py'
node webapp/test-engine.mjs
node webapp/test-pool.mjs
```
