#!/usr/bin/env python3
"""Necessary Ga-module inequalities for Schur completions, exact arithmetic.

The 103 surviving pairs are NOT asserted to be realizable Schur,
incidence, W, or AS points.  Pass --repo-root to verify the actual
Jordanian stabilizer as well (uses the existing SymPy verification code).
"""
from collections import Counter
import argparse
import json
from pathlib import Path
import sys


def partitions(n, top=None):
    if n == 0:
        yield ()
        return
    for i in range(min(n, n if top is None else top), 0, -1):
        for rest in partitions(n-i, i):
            yield (i,)+rest


def tensor(a, b):
    answer = Counter()
    for m, x in a.items():
        for n, y in b.items():
            for k in range(abs(m-n)+1, m+n, 2):
                answer[k] += x*y
    return answer


def verify():
    types = list(partitions(7))
    weak, kernels, strong = [], [], []
    for cp in types:
        for fp in types:
            c, f = Counter(cp), Counter(fp)
            u = tensor(c, c)
            u.update(tensor(f, f))
            v = tensor(Counter({3: 1}), tensor(c, f))
            gap = sum(u.values())-sum(v.values())
            if gap <= 1:
                weak.append((cp, fp))
            stop = max(u.keys() | v.keys())+1
            if all(sum(min(m, n)*x for n, x in u.items())-1 <=
                   sum(min(m, n)*x for n, x in v.items())
                   for m in range(1, stop)):
                kernels.append((cp, fp))
            # U/J1 embeds in V only if its Jordan block counts above
            # every length m are bounded by those of V.
            if all(sum(x for n, x in u.items() if n >= m)-(m == 1) <=
                   sum(x for n, x in v.items() if n >= m)
                   for m in range(1, stop)):
                strong.append((cp, fp))
    assert len(types) == 15
    assert (len(weak), len(kernels), len(strong)) == (113, 113, 103)
    removed = [pair for pair in weak if pair not in strong]
    assert len(removed) == 10
    assert ((7,), (7,)) in strong and ((6, 1), (6, 1)) in strong
    assert tensor(Counter({3: 1}), Counter({7: 1})) == Counter({5: 1, 7: 1, 9: 1})
    return {'representation_pairs': 225,
            'invariant_dimension_survivors': 113,
            'kernel_filtration_survivors': 113,
            'abstract_Jordan_embedding_survivors': 103,
            'pairs_removed_by_stronger_condition': removed,
            'dim_Hom_Ga_J3_tensor_J7_to_J7': 19,
            'scope': 'necessary conditions only; no realizability or AS claim'}


def verify_stabilizer(repo_root):
    import sympy as sp
    sys.path.insert(0, str(repo_root/'scripts'))
    import verify_classification as vc
    model = vc.load_model(repo_root)
    fiber = vc.build_fiber(model, 1)
    ab, r = fiber['ab'], fiber['R']
    a = sp.Matrix([[0, sp.Rational(1,2), sp.Rational(1,2), 1],
                   [0, 0, 1, sp.Rational(3,2)],
                   [0, 0, 0, sp.Rational(3,2)], [0, 0, 0, 0]])
    b = sp.Matrix([[0, sp.Rational(1,2), sp.Rational(1,2)],
                   [0, 0, 1], [0, 0, 0]])
    assert vc.product_is_zero(ab*(sp.kronecker_product(a, sp.eye(3))+
                                  sp.kronecker_product(sp.eye(4), b)), r)
    columns = [sp.Matrix(list(ab*sp.kronecker_product(
                   vc.elementary(4,4,i), sp.eye(3))*r)) for i in range(16)]
    columns += [sp.Matrix(list(ab*sp.kronecker_product(
                    sp.eye(4), vc.elementary(3,3,i))*r)) for i in range(9)]
    traces = sp.zeros(2,25)
    for i in range(4):
        traces[0,5*i] = 1
    for i in range(3):
        traces[1,16+4*i] = 1
    assert vc.rank_q(sp.Matrix.vstack(sp.Matrix.hstack(*columns), traces)) == 24
    assert [vc.rank_q(b**i) for i in (1,2,3)] == [2,1,0]
    assert [vc.rank_q(a**i) for i in (1,2,3,4)] == [3,2,1,0]
    for matrix in (a, b):
        size = matrix.rows
        e = sp.zeros(size)
        for i in range(1, size):
            e[i-1, i] = i
        logarithm = sum((e**j/sp.Integer(2*j) for j in range(1, size)), sp.zeros(size))
        assert matrix == logarithm
    return {'tracefree_stabilizer_dimension': 1,
            'B_Jordan_type': [3], 'A_Jordan_type': [4],
            'generator': '-log(1-E)/2', 'arithmetic': 'exact rational'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo-root', type=Path)
    args = parser.parse_args()
    result = verify()
    if args.repo_root:
        result['Jordanian_stabilizer'] = verify_stabilizer(args.repo_root)
    print(json.dumps(result, indent=2))
