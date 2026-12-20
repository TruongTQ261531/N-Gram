"""Build a local character n-gram BM25 index from the pinned corpus files."""
from pathlib import Path
import argparse
import pandas as pd

from core import Index, normalize

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / 'cache'
CACHE.mkdir(exist_ok=True)
DATASETS = ('scifact', 'nfcorpus', 'fiqa')


def native(value):
    """Convert common numerical values to JSON-compatible Python values."""
    import numpy as np
    if isinstance(value, np.ndarray):
        return [native(item) for item in value]
    if isinstance(value, np.generic):
        return native(value.item())
    if isinstance(value, float) and not np.isfinite(value):
        return None
    if isinstance(value, dict):
        return {key: native(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [native(item) for item in value]
    return value


def prepare(dataset):
    corpus_dir = ROOT / 'data' / dataset / 'source' / 'corpus'
    files = sorted(corpus_dir.glob('*.parquet'))
    if not files:
        raise FileNotFoundError('Run python download.py before building the index.')
    corpus = pd.concat((pd.read_parquet(file) for file in files), ignore_index=True)
    corpus = corpus.fillna('')
    if not {'_id', 'title', 'text'} <= set(corpus.columns):
        raise ValueError('Expected _id, title and text columns in the corpus.')
    corpus['_id'] = corpus['_id'].astype(str)
    if corpus['_id'].duplicated().any():
        raise ValueError('Corpus document identifiers must be unique.')
    texts = (corpus['title'] + ' ' + corpus['text']).map(normalize).tolist()
    index_path = CACHE / (dataset + '_char.pkl')
    Index(texts, corpus['_id'].tolist()).save(index_path)
    return {'dataset': dataset, 'documents': len(corpus),
            'index_path': str(index_path.relative_to(ROOT)),
            'index_bytes': index_path.stat().st_size}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', choices=DATASETS, required=True)
    args = parser.parse_args()
    from json import dumps
    print(dumps(native(prepare(args.dataset)), indent=2))


if __name__ == '__main__':
    main()
