#!/usr/bin/env python3
"""Exact checks for the classical net boundary examples, 2026-12-05.

Requires Python 3 and SymPy.  The accompanying text proves the global
rank-six assertion from four maximal minors and six exceptional points.
This script does not test 3-representation-infinite or AS regularity.
"""
import json
from itertools import combinations_with_replacement

import sympy as sp


def symmetric_boundary():
    x = sp.symbols('x0:4')
    nets = [sp.eye(4), sp.diag(1, 2, 3, 4), sp.ones(4)]
    assert sp.Matrix.vstack(*nets).rank() == 4
    assert sp.Matrix.hstack(*(m.reshape(16, 1) for m in nets)).rank() == 3
    mvars = sp.symbols('m0:16')
    M = sp.Matrix(4, 4, mvars)
    equations = [((M*N)-(M*N).T)[i, j] for N in nets
                 for i in range(4) for j in range(i+1, 4)]
    symmetrizer_matrix = sp.Matrix(equations).jacobian(mvars)
    nullspace = symmetrizer_matrix.nullspace()
    assert symmetrizer_matrix.rank() == 15 and len(nullspace) == 1
    assert sp.Matrix(4, 4, nullspace[0]) == sp.eye(4)
    assert nets[2].rank() == 1

    pairs = list(combinations_with_replacement(range(4), 2))
    # Differential evaluation on the quadratic x^t N x is twice N_ij.
    evaluation = sp.Matrix([[N[i, j] for i, j in pairs] for N in nets])
    quadratic_generators = [sum(v[k]*x[i]*x[j]
                                for k, (i, j) in enumerate(pairs))
                            for v in evaluation.nullspace()]
    assert len(quadratic_generators) == 7
    assert all(f.subs(dict.fromkeys(x, 1)) == 0 for f in quadratic_generators)
    triples = list(combinations_with_replacement(range(4), 3))
    cubic_monomials = [x[i]*x[j]*x[k] for i, j, k in triples]
    cubic_multiplication = sp.Matrix([
        [sp.Poly(xi*f, *x).coeff_monomial(monomial)
         for f in quadratic_generators for xi in x]
        for monomial in cubic_monomials])
    cubic_rank = cubic_multiplication.rank()
    assert cubic_rank < 20
    return {'common_symmetrizer_dimension': 1,
            'common_symmetrizer_generator': 'I4',
            'rank_one_quadric': '(x0+x1+x2+x3)^2',
            'apolar_cubic_multiplication_rank': cubic_rank,
            'quadratic_basepoint': [1, 1, 1, 1]}


def singular_rank_six_net():
    a, b, c = sp.symbols('a b c')
    A = sp.Matrix([[a, 0, 0], [0, b, 0], [0, 0, c],
                   [b+c, a+c, a+b]])
    B = sp.Matrix([[0, c, b, b], [-c, 0, a, 0],
                   [-b, -a, 0, a], [-b, 0, -a, 0]])
    omega = sp.zeros(3).row_join(A.T).col_join((-A).row_join(B))
    assert omega + omega.T == sp.zeros(7)
    minors = [sp.factor(A[list(rows), :].det())
              for rows in [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]]
    assert minors == [a*b*c, a*b*(a+b), -a*c*(a+c), b*c*(b+c)]

    points = [(1, 0, 0), (0, 1, 0), (0, 0, 1),
              (0, 1, -1), (1, 0, -1), (1, -1, 0)]
    coefficients = []
    for point in points:
        substitution = dict(zip((a, b, c), point))
        Ap, Bp = A.subs(substitution), B.subs(substitution)
        basis = sp.Matrix.hstack(*Ap.T.nullspace())
        restricted = basis.T*Bp*basis
        assert Ap.rank() == 2 and restricted.det() != 0
        assert omega.subs(substitution).rank() == 6
        coefficients.append(int(restricted[0, 1]))
    assert coefficients == [1, 1, 1, 1, 2, 1]

    z = sp.symbols('z0:12')
    Z = sp.Matrix(4, 3, z)
    graph = sp.eye(3).col_join(Z)
    local_matrix = graph.T*omega*graph
    equations = []
    for parameter in (a, b, c):
        component = local_matrix.diff(parameter)
        equations.extend(component[i, j] for i, j in [(0, 1), (0, 2), (1, 2)])
    jacobian = sp.Matrix(equations).jacobian(z).subs(dict.fromkeys(z, 0))
    assert jacobian.rank() == 8
    tangent = sp.Matrix.hstack(*jacobian.nullspace())
    cokernel = jacobian.T.nullspace()
    assert len(cokernel) == 1 and tangent.cols == 4
    assert list(cokernel[0]) == [0, 0, 1, 0, -1, 0, 1, 0, 0]
    singular_equation = sp.expand((cokernel[0].T*sp.Matrix(equations))[0])
    t0, t1, t2, t3 = t = sp.symbols('t0:4')
    quadratic = sp.factor(singular_equation.subs(
        dict(zip(z, tangent*sp.Matrix(t))), simultaneous=True))
    expected = t0*t1-t0*t2-t0*t3+t1*t2-t2*t3+t3**2
    assert sp.expand(quadratic-expected) == 0
    hessian = sp.hessian(quadratic, t)
    assert hessian.det() == -4 and hessian.rank() == 4
    return {'A_maximal_minors': [str(p) for p in minors],
            'A_rank_drop_points': points,
            'restricted_B_coefficients': coefficients,
            'jacobian_rank': 8,
            'tangent_dimension': 4,
            'quadratic_obstruction': str(quadratic),
            'hessian_determinant': -4,
            'singularity_at_C3': 'ordinary double point'}


def verify():
    return {'symmetric_boundary': symmetric_boundary(),
            'constant_rank_six_boundary': singular_rank_six_net(),
            'arithmetic': 'exact rational',
            'AS_completion_tested': False}


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
