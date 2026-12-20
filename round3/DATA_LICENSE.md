# Python corpus sources

Project code is licensed under the repository's MIT License. Dataset terms remain separate.

`download.py` retrieves pinned corpus and query files from the public BEIR dataset mirrors on Hugging Face. The script verifies the revision and source-file hashes. It writes downloaded files under `round3/data/`, which is excluded from Git.

- [BEIR SciFact](https://huggingface.co/datasets/BeIR/scifact)
- [BEIR NFCorpus](https://huggingface.co/datasets/BeIR/nfcorpus)
- [BEIR FiQA](https://huggingface.co/datasets/BeIR/fiqa)
- [BEIR collection and original source information](https://github.com/beir-cellar/beir)

Check each dataset card and the collection's original terms before use or redistribution. No BEIR collection is bundled in the repository.
