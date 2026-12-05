#!/usr/bin/env python3
"""Exact SL2 fusion obstruction for Schur Kronecker representations (7,7).

No external dependencies.  This enumerates a necessary Euler-character
condition, independently checking the paper's elementary five-type proof.
It does not certify AS regularity of a general Kronecker representation.
"""
from collections import Counter
import json


def partitions(total, ceiling=None):
    if total == 0:
        yield ()
        return
    if ceiling is None:
        ceiling = total
    for first in range(min(total, ceiling), 0, -1):
        for tail in partitions(total-first, first):
            yield (first,)+tail


def representation(dimension_partition):
    return Counter(dimension-1 for dimension in dimension_partition)


def tensor(left, right):
    result = Counter()
    for m, a in left.items():
        for n, b in right.items():
            for k in range(abs(m-n), m+n+1, 2):
                result[k] += a*b
    return result


def invariant_hom_dimension(left, right):
    return sum(multiplicity*right.get(k, 0)
               for k, multiplicity in left.items())


def verify():
    types = list(partitions(7))
    assert len(types) == 15
    compatible = []
    for c_type in types:
        for f_type in types:
            c, f = representation(c_type), representation(f_type)
            # Every irreducible SL2 representation is self-dual.
            chi = tensor(c, c)
            chi.update(tensor(f, f))
            chi.subtract(tensor(Counter({2: 1}), tensor(c, f)))
            if all(coefficient <= (1 if k == 0 else 0)
                   for k, coefficient in chi.items()):
                compatible.append((c_type, f_type,
                                   {k: value for k, value in sorted(chi.items())
                                    if value != 0}))
    expected = [((7,), (7,),
                 {0: 1, 2: -1, 4: -1, 6: -1, 8: -1, 10: -1, 14: -1})]
    assert compatible == expected
    even_types = [p for p in types if all(d % 2 == 1 for d in p)]
    assert even_types == [(7,), (5, 1, 1), (3, 3, 1),
                          (3, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1, 1)]
    remaining = Counter({2: 2, 0: 1})
    end_domain = 2*invariant_hom_dimension(remaining, remaining)
    arrow_codomain = invariant_hom_dimension(
        tensor(Counter({2: 1}), remaining), remaining)
    assert (end_domain, arrow_codomain) == (10, 8)
    return {'representation_types': 15,
            'representation_pairs_checked': 225,
            'Schur_compatible_Euler_characters': compatible,
            'remaining_even_type_invariant_dimensions':
                {'endomorphism_domain': end_domain,
                 'arrow_map_codomain': arrow_codomain},
            'arithmetic': 'exact integers',
            'statement': 'Only C=F=V6 satisfies the necessary Schur character condition'}


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
