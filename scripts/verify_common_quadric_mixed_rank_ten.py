#!/usr/bin/env python3
"""Rational witness for generic dimension one of the common-quadric mixed Hom."""
import sympy as sp

from verify_rank_ten_hankel_gluing import integral_basis_vector, rank


def hankel_defects(matrix):
    return sp.Matrix([matrix[0, 2]-matrix[1, 1], matrix[0, 3]-matrix[1, 2],
                      matrix[1, 3]-matrix[2, 2]])


def flag(arrows):
    moments = [[a[max(0, j-3), min(3, j)] for j in range(7)] for a in arrows]
    relations = sp.Matrix([[row[i+j] for j in range(5)] for row in moments for i in range(3)])
    assert rank(relations) == 5
    quotient = sp.Matrix.vstack(*(integral_basis_vector(v.T) for v in relations.T.nullspace()))
    return [quotient[:, 3*i:3*i+3] for i in range(3)]


def verify():
    # Segre coordinates (s A, t A, s B, t B) of the second graph.
    s, t = sp.symbols('s t')
    a, b = s**2+s*t+t**2, s**2+2*s*t-t**2
    assert sp.gcd(a, b) == 1
    graph = sp.Matrix([s*a, t*a, s*b, t*b])
    transform = sp.Matrix([[sp.Poly(f, s, t).coeff_monomial(s**(3-j)*t**j)
                            for j in range(4)] for f in graph])
    change = transform.inv().T
    moments = sp.symbols('m:7')
    form = sp.Matrix(4, 4, lambda i, j: moments[i+j])
    equations, _ = sp.linear_eq_to_matrix(hankel_defects(change.T*form*change), moments)
    common = [integral_basis_vector(form.subs(dict(zip(moments, v))))
              for v in equations.nullspace()]
    assert len(common) == 5
    first = [common[0]+common[3]+2*common[4], common[1]-common[3]+common[4],
             common[2]+2*common[3]-common[4]]
    other = [change.T*n*change for n in first]
    x, y, z = coordinates = sp.symbols('x y z')
    discriminant = sum((x*n for x, n in zip(coordinates, first)), sp.zeros(4)).det()
    derivatives = [sp.diff(discriminant, x) for x in coordinates]
    for x in coordinates:
        chart = sp.groebner([d.subs(x, 1) for d in derivatives],
                            *(y for y in coordinates if y != x), modulus=101)
        assert list(chart) == [1]
    assert rank(sp.Matrix.hstack(*(n.reshape(16, 1) for n in first))) == 3
    assert all(hankel_defects(n) == sp.zeros(3, 1) for n in other)
    right_flag, left_flag = flag(first), flag(other)
    variables = sp.symbols('u:24')
    right = sp.Matrix(3, 4, variables[:12])
    left = sp.Matrix(3, 4, variables[12:])
    equations = [entry for h, k in zip(right_flag, left_flag) for entry in right*h-(left*k).T]
    system, _ = sp.linear_eq_to_matrix(equations, variables)
    solutions = system.nullspace()
    assert len(solutions) == 1
    right, left = sp.Matrix(3, 4, solutions[0][:12]), sp.Matrix(3, 4, solutions[0][12:])
    diagonal = sum((sp.kronecker_product(n, right*h) for n, h in zip(first, right_flag)),
                   sp.zeros(12))
    assert (rank(right), rank(left), rank(diagonal)) == (2, 2, 6)
    return {'mixed_dimension': 1, 'left_rank': 2, 'right_rank': 2, 'contraction_rank': 6}


if __name__ == '__main__':
    print(verify())
