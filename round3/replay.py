"""Worst-case top-k retention for finite shared query edits."""
import numpy as np

from core import outward_scores
from screening import coarse_candidates
from rank_bound import ranges, envelope
from compatibility import cover_bound
from enumeration import exhaustive_count


def predict(index, text, budget_max=3, audit_details=False):
    """Return a safe worst-rank bound for budgets 1 through budget_max."""
    query = index.query(text)
    ranking = query.rankings()
    screened = coarse_candidates(query, ranking, budget_max)
    active = [budget for budget in range(1, budget_max + 1)
              if not screened['zero'][budget]]

    if active:
        maximum = max(active)
        documents = np.array([screened['ref']] + sorted(
            set(screened['keep'][maximum]) - {screened['ref']}), dtype=int)
        weights = index.W[documents].T.tocsr()
        scores = [(feature @ weights).toarray() for feature in query.features]
        lower, upper = outward_scores(scores, query.features)
        _, margin_lower, margin_upper = ranges(
            scores, lower, upper, 0, np.arange(1, len(documents)), maximum)

    bounds, details = [], []
    for budget in range(1, budget_max + 1):
        if screened['zero'][budget]:
            bounds.append(index.n)
            details.append({
                'zero_reference': True,
                'reference_id': str(index.ids[screened['ref']]),
                'choices': screened['zero_choices'],
            })
            continue

        keep = margin_upper[budget] >= 0
        candidates = np.arange(1, len(documents))[keep]
        count = len(candidates)
        margins = [score[:, candidates] - score[:, :1]
                   for score in scores]
        margin_errors = [
            np.nextafter(hi[:, candidates] - lo[:, :1], np.inf)
            for lo, hi in zip(lower, upper)
        ]
        lower_bounds = margin_lower[budget, keep]

        exact = exhaustive_count(margins, margin_errors, budget)
        rank = min(count + 1, int(exact.get('rank_upper', count + 1)))
        row = {'candidate_count': count, 'enumeration': exact.get('rank_upper')}
        if audit_details:
            row.update({
                'candidate_ids': index.ids[documents[candidates]].tolist(),
                'reference_id': str(index.ids[screened['ref']]),
                'enumeration_certificate': exact,
            })

        relaxation = envelope(margins, margin_errors, lower_bounds, budget, 40)
        lp_rank = int(np.floor(np.nextafter(
            relaxation['upper_count'], np.inf))) + 1
        rank = min(rank, lp_rank)
        row['affine_bound'] = lp_rank
        if audit_details:
            row['affine_certificate'] = relaxation

        cover = cover_bound(margins, margin_errors, budget, 120, 80)
        graph_rank = cover['count_upper'] + 1
        rank = min(rank, graph_rank)
        row['cover_bound'] = graph_rank
        if audit_details:
            row['cover_certificate'] = cover

        bounds.append(rank)
        details.append(row)

    return bounds, details


def apply(tokens, operations):
    """Apply distinct-token edits to a token sequence."""
    result = list(tokens)
    changed = set()
    for operation in operations:
        token = operation['token']
        if token in changed:
            raise ValueError('Each original token can be edited at most once.')
        changed.add(token)
        value = result[token]
        position = operation['pos']
        kind = operation['op']
        if kind == 'delete':
            value = value[:position] + value[position + 1:]
        elif kind == 'repeat':
            value = value[:position] + value[position] + value[position:]
        elif kind == 'keyboard':
            value = value[:position] + operation['char'] + value[position + 1:]
        elif kind == 'swap':
            value = value[:position] + value[position + 1] + value[position] + value[position + 2:]
        else:
            raise ValueError(f'Unsupported edit operation: {kind}')
        result[token] = value
    return ' '.join(result)
