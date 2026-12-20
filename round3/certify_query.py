"""Certify top-k retention for one query against a local pinned corpus index."""
import argparse
import json

from core import Index, normalize
from prepare_index import CACHE, native
from replay import predict


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', choices=['scifact', 'nfcorpus', 'fiqa'], required=True)
    parser.add_argument('--query', required=True)
    parser.add_argument('--budget', type=int, choices=[1, 2, 3], default=2)
    parser.add_argument('--k', type=int, default=10)
    args = parser.parse_args()
    if args.k < 1:
        parser.error('--k must be positive')

    tokens = normalize(args.query).split()
    query = ' '.join(tokens[:32])
    if not query:
        parser.error('Query is empty after normalization.')
    index_path = CACHE / (args.dataset + '_char.pkl')
    if not index_path.exists():
        parser.error('Build the index with python prepare_index.py --dataset ' + args.dataset)

    index = Index.load(index_path)
    index.transpose()
    bounds, details = predict(index, query, budget_max=args.budget, audit_details=True)
    rank_upper = bounds[-1]
    output = {
        'dataset': args.dataset,
        'corpus_documents': index.n,
        'budget': args.budget,
        'k': args.k,
        'used_tokens': min(32, len(tokens)),
        'truncated': len(tokens) > 32,
        'rank_upper': rank_upper,
        'certified_retention': rank_upper <= args.k,
        'reference_id': details[-1]['reference_id'],
        'scope': 'finite single deletion, swap, repeat and QWERTY-neighbor edits per original token; worst-tie rank',
        'certificate': details[-1],
    }
    print(json.dumps(native(output), indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
