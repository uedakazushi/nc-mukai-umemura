#!/usr/bin/env python3
"""Exact fixed-display exclusion for the rational two-Hankel example."""
from math import gcd, lcm

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from verify_smooth_septic_non_as import rank


def integral_basis_vector(matrix):
    integral = matrix * lcm(*(entry.q for entry in matrix))
    return integral / gcd(*(int(entry) for entry in integral))


def verify():
    moments = (
        (-12, -24, 16, 32, 0, 0, 0),
        (-22, 80, -8, 0, 32, 0, 0),
        (29, 16, -4, 0, 0, 32, 0),
    )
    change = sp.Matrix([[2, 0, 0, -2], [1, 0, 2, 1], [2, 2, -1, -1], [-2, 1, 0, 0]])
    arrows = [sp.Matrix(4, 4, lambda i, j: row[i+j]) for row in moments]
    reverse = [change.T*a*change for a in arrows]
    reverse_moments = [[a[max(0, j-3), min(3, j)] for j in range(7)] for a in reverse]
    return {'forward': check_direction(arrows, moments, change),
            'reverse': check_direction(reverse, reverse_moments, change.inv())}


def check_direction(arrows, moments, change):
    relations = sp.Matrix([[row[i+j] for j in range(5)] for row in moments for i in range(3)])
    quotient = sp.Matrix.vstack(*(integral_basis_vector(v.T) for v in relations.T.nullspace()))
    flag = [quotient[:, 3*i:3*i+3] for i in range(3)]

    operator = sp.Matrix(3, 4, sp.symbols('u:12'))
    symmetry = [entry for h in flag for entry in operator*h - h.T*operator.T]
    system, _ = sp.linear_eq_to_matrix(symmetry, list(operator))
    basis = [integral_basis_vector(v.reshape(3, 4)) for v in system.nullspace()]
    assert len(basis) == 3
    x, y, z = variables = sp.symbols('x y z')
    V = sum((a*b for a, b in zip(variables, basis)), sp.zeros(3, 4))
    minors = [V[:, [j for j in range(4) if i != j]].det() for i in range(4)]
    assert sp.Poly(sp.gcd_list(minors), *variables).total_degree() == 0

    def contract(op):
        return sum((sp.kronecker_product(a, op*h) for a, h in zip(arrows, flag)),
                   sp.zeros(4*op.rows, 12))

    contractions = [contract(v) for v in basis]
    stacked = sp.Matrix.vstack(*contractions)
    pivots = list(stacked.rref()[1])
    assert len(pivots) == 10
    quotient_matrix = contract(V).extract(pivots, pivots)
    row = next(r for i in range(4) if rank(contract(r := sp.eye(4)[i, :])) == 4)
    border = change.T*contract(row)[:, pivots]
    matrix = DomainMatrix.from_Matrix(quotient_matrix).convert_to(sp.QQ[x, y, z])
    det = matrix.domain.to_sympy(matrix.det())
    assert det != 0
    numerator, denominator = matrix.inv_den(method='rref')
    denominator = matrix.domain.to_sympy(denominator)
    # Use the adjugate itself even if inv_den cancels a common factor.
    factor = sp.Poly(det, *variables).exquo(sp.Poly(denominator, *variables)).as_expr()
    correction = factor * (border*numerator.to_Matrix()*border.T)
    complement_square = sp.Poly(V.col_join(row).det()**2, *variables)
    differences = (correction[0, 2] - correction[1, 1],
                   correction[0, 3] - correction[1, 2],
                   correction[1, 3] - correction[2, 2])
    cubics = [sp.Poly(f, *variables).exquo(complement_square).primitive()[1].as_expr()
              for f in differences]
    assert all(sp.total_degree(f) == 3 for f in cubics)

    assert list(sp.groebner([f.subs({x: 0, y: 1}) for f in cubics], z, domain=sp.QQ)) == [1]
    assert any(f.subs({x: 0, y: 0, z: 1}) for f in cubics)
    ideal = sp.groebner([f.subs(x, 1) for f in cubics], y, z, domain=sp.QQ)
    assert len(ideal) == 2 and sp.Poly(ideal[0], y).degree() == 1
    assert sp.diff(ideal[0], y) == 1
    eliminant = sp.Poly(ideal[1], z, domain=sp.QQ)
    assert eliminant.degree() == 6 and sp.gcd(eliminant, eliminant.diff()).degree() == 0
    assert ideal.reduce(det.subs(x, 1))[1] == 0
    assert all(ideal.reduce(f.subs(x, 1))[1] == 0 for f in minors)

    monomials = [(i, j, 3-i-j) for i in range(4) for j in range(4-i)]

    def coefficients(polynomial):
        poly = sp.Poly(polynomial, *variables)
        return [poly.coeff_monomial(powers) for powers in monomials]

    minor_span = sp.Matrix([coefficients(f) for f in minors])
    assert rank(minor_span) == 4
    first_span = sp.Matrix.hstack(*[(change.T*a*change).reshape(16, 1) for a in arrows])
    reduced_correction = [
        sp.Poly(f.dot(correction.reshape(16, 1)), *variables).exquo(complement_square).as_expr()
        for f in first_span.T.nullspace()
    ]
    correction_span = sp.Matrix([coefficients(f) for f in reduced_correction])
    assert rank(correction_span) == rank(minor_span.col_join(correction_span)) == 4
    coefficients_on_minors = sp.Matrix.vstack(*[
        minor_span.T.gauss_jordan_solve(sp.Matrix(coefficients(f)))[0].T for f in cubics
    ])
    assert rank(coefficients_on_minors) == 3
    v = sp.diag(1, -1, 1, -1) * coefficients_on_minors.nullspace()[0]
    assert rank(sp.Matrix.hstack(*(b*v for b in basis))) == 3
    return {'reduced_projective_points': 6, 'rank_two_points': 6,
            'rank_ten_points': 0, 'excluded_kernel_evaluation_rank': 3}



if __name__ == '__main__':
    print(verify())
