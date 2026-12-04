#!/usr/bin/env python3
"""Classify the specified torus-equivariant open chart over the MU first net.

All arithmetic is exact over Q.  Nonzero spanning-tree coefficients fix
the diagonal changes of C and F up to their common scalar.  Nonzero
subdiagonal minors bound each interior weight block's corank by one;
hence rank(kappa)=20 forces all eight displayed determinants to vanish.
Their ideal is the reduced MU point.  This does not cover zero-coefficient
charts, different torus characters, or completions without torus symmetry.
"""
from pathlib import Path
import json
import sympy as sp
import verify_classification as vc


def verify():
    root = Path(__file__).resolve().parents[1]
    model = vc.load_model(root)
    fiber = vc.build_fiber(model, 0)
    relation = fiber['R']
    nets = [sp.Matrix(4, 4, lambda i, j: relation[3*i+b, j])
            for b in range(3)]
    classical = [fiber['bc'][:, 7*b:7*(b+1)] for b in range(3)]

    # 14 vertices C_i,F_i; these 13 nonzero entries form a spanning tree.
    edges = [(i, 7+i-1) for i in range(1, 7)]
    edges += [(i, 7+i) for i in range(7) if i != 3]
    edges += [(2, 10)]
    reached = {0}
    while True:
        expanded = reached | {b for a, b in edges if a in reached}
        expanded |= {a for a, b in edges if b in reached}
        if expanded == reached:
            break
        reached = expanded
    assert len(edges) == 13 and len(reached) == 14

    variables = sp.symbols('h f0 f1 f3 f4 f5')
    h, f0, f1, f3, f4, f5 = variables
    beta = [matrix.copy() for matrix in classical]
    beta[1][3, 3] = h
    for i, value in zip([0, 1, 3, 4, 5], [f0, f1, f3, f4, f5]):
        beta[2][i+1, i] = value
    kappa = sum((sp.kronecker_product(nets[b], beta[b]) for b in range(3)),
                sp.zeros(28))

    determinants, subdiagonal_minors = [], []
    for n in range(10):
        indices = [7*r+c for r in range(4) for c in range(7) if r+c == n]
        block = kappa.extract(indices, indices)
        size = len(indices)
        # Torus equivariance: all entries between unequal weights vanish.
        other = [i for i in range(28) if i not in indices]
        assert kappa.extract(indices, other).is_zero_matrix
        determinant = sp.factor(block.det())
        if n in (0, 9):
            assert determinant == 6
        else:
            minor = sp.factor(block[1:, :-1].det())
            assert minor != 0 and not minor.free_symbols
            assert all(block[i, j] == 0 for i in range(size)
                       for j in range(size) if abs(i-j) > 1)
            subdiagonal_minors.append(str(minor))
            determinants.append(determinant)

    expected = [f0+12, 4*(2*f0-3*f1-6),
                -2*(f0*h+24*f0-24*f1*h+12*h+288),
                4*(4*f1*f3+f1*h+8*f3+2*h-192),
                2*(64*f3-5*f4*h-120*f4-4*h-96),
                12*(4*f3*f5+8*f3-10*f4*h+f5*h+2*h),
                -6*(5*f4-8*f5+4), 12*(f5+2)]
    assert all(sp.expand(a-b) == 0 for a, b in zip(determinants, expected))
    basis = sp.groebner(determinants, *variables, domain=sp.QQ)
    assert [p.as_expr() for p in basis.polys] == [h, f0+12, f1+10,
                                                 f3+6, f4+4, f5+2]
    solution = dict(zip(variables, [0, -12, -10, -6, -4, -2]))
    assert vc.rank_q(kappa.subs(solution)) == 20
    assert all(matrix.subs(solution) == classical[b]
               for b, matrix in enumerate(beta))
    return {'weight_block_sizes': [1,2,3,4,4,4,4,3,2,1],
            'constant_corank_bound_minors': subdiagonal_minors,
            'reduced_groebner_basis': [str(p.as_expr()) for p in basis.polys],
            'completion_orbits_in_specified_open_chart': 1,
            'arithmetic': 'exact rational'}


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
