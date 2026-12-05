#!/usr/bin/env python3
"""A smooth-septic point in the reverse projective rank locus, not AS.

Default smoothness verification is exact over F_101; projective properness
then proves smoothness in characteristic zero.  --rational-smoothness runs
the same three affine Jacobian ideal calculations directly over Q (~33 s).
"""
import argparse
import json
import sympy as sp
from sympy.polys.matrices import DomainMatrix


def rank(matrix):
    return DomainMatrix.from_Matrix(matrix).to_field().rank()


def data():
    diagonal = sp.diag(*range(7))
    u = sp.ones(7, 1)
    v = sp.Matrix([1, 2, 3, 5, 7, 11, 13])
    beta = [sp.eye(7), diagonal, diagonal**2 + u*v.T]
    n2 = [sp.Matrix([[1, 0], [0, 0]]),
          sp.Matrix([[0, 1], [1, 0]]),
          sp.Matrix([[0, 0], [0, 1]])]
    point, other = [0, -1, 1], [2, -3, 1]
    n4 = [sp.diag(n2[b], point[b], other[b]) for b in range(3)]
    return beta, n2, point, other, n4


def main(rational=False):
    beta, n2, point, other, n4 = data()
    x, y, z = sp.symbols('x y z')
    weights = [1, 2, 3, 5, 7, 11, 13]
    lines = [x + i*y + i*i*z for i in range(7)]
    polynomial = sp.expand(sp.prod(lines) + z*sum(
        weights[i]*sp.prod(lines[j] for j in range(7) if j != i)
        for i in range(7)))
    pencil = sum((c*m for c, m in zip([x, y, z], beta)), sp.zeros(7))
    assert sp.expand(pencil.det(method='domain-ge')-polynomial) == 0
    for coordinate in [x, y, z]:
        variables = [v for v in [x, y, z] if v != coordinate]
        derivatives = [sp.diff(polynomial, v).subs(coordinate, 1)
                       for v in [x, y, z]]
        options = {'domain': sp.QQ} if rational else {'modulus': 101}
        basis = sp.groebner(derivatives, *variables, **options)
        assert list(basis) == [1]

    kappa2 = sum((sp.kronecker_product(a, b) for a, b in zip(n2, beta)),
                 sp.zeros(14))
    assert rank(kappa2) == 8
    point_ranks = [rank(sum((p[b]*beta[b] for b in range(3)), sp.zeros(7)))
                   for p in [point, other]]
    assert point_ranks == [6, 6]
    kappa4 = sum((sp.kronecker_product(a, b) for a, b in zip(n4, beta)),
                 sp.zeros(28))
    assert rank(kappa4) == 20

    h = sp.Matrix(4, 4, sp.symbols('h0:16'))
    g = sp.Matrix(4, 4, sp.symbols('g0:16'))
    endomorphism = sp.linear_eq_to_matrix(
        [entry for matrix in n4 for entry in g*matrix-matrix*h],
        list(h)+list(g))[0]
    assert rank(endomorphism) == 29
    end_dimension = 32-rank(endomorphism)
    assert end_dimension == 3
    assert rank(sp.Matrix.vstack(*n4)) == 4
    kernel = sp.Matrix.hstack(*kappa4.nullspace())
    cokernel = sp.Matrix.hstack(*kappa4.T.nullspace()).T
    petri_columns = []
    for arrow in range(3):
        for i in range(4):
            for j in range(4):
                delta = sp.zeros(4)
                delta[i, j] = 1
                petri_columns.append(sp.Matrix(list(
                    cokernel*sp.kronecker_product(delta, beta[arrow])*kernel)))
    petri_rank = rank(sp.Matrix.hstack(*petri_columns))
    assert petri_rank == 17
    print(json.dumps({
        'smoothness_field': 'Q' if rational else 'F_101',
        'smooth_septic_over_Q': True,
        'characteristic_zero_reason':
            'direct Jacobian ideals' if rational else
            'the projective singular locus has closed image in Spec Z',
        'weights': weights,
        'kappa_ranks': [8, 6, 6],
        'kappa_total_rank': 20,
        'first_net_polystable_partition': [2, 1, 1],
        'first_net_endomorphism_dimension': end_dimension,
        'initial_epsilon1_rank': 16-end_dimension,
        'initial_Ext1_dimension': end_dimension-1,
        'initial_epsilon2_rank': petri_rank,
        'initial_Ext2_dimension': 32-(16-end_dimension)-petri_rank,
        'AS': False,
    }, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rational-smoothness', action='store_true')
    main(parser.parse_args().rational_smoothness)
