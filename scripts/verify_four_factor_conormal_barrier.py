#!/usr/bin/env python3
"""Exact pointwise barrier: conormal and no rank-one tensors do not suffice.

This does NOT claim these matrix spaces arise from a constant-rank beta.
"""
import json
import sympy as sp


def hankel(a):
    return sp.Matrix(4, 4, lambda i, j: a[i+j])


def tensor(a, b, c):
    return sp.Matrix([[a, 0, 0], [b, a, 0], [c, b, 0], [0, c, 0]])


def main():
    x, y, z = sp.symbols('x y z')
    coefficients = [
        [1, 0, 2, -1, 1, 3, 0],
        [0, 1, -1, 2, 0, 1, 2],
        [2, -1, 0, 1, 3, -2, 1],
    ]
    net = [hankel(a) for a in coefficients]
    determinant = sp.expand((x*net[0] + y*net[1] + z*net[2]).det())
    for coordinate in [x, y, z]:
        variables = [v for v in [x, y, z] if v != coordinate]
        derivatives = [sp.diff(determinant, v).subs(coordinate, 1)
                       for v in [x, y, z]]
        basis = sp.groebner(derivatives, *variables, domain=sp.QQ)
        assert list(basis) == [1]

    a, b, c, d, e, f = sp.symbols('a b c d e f')
    left, right = tensor(a, b, c), tensor(d, e, f)
    for matrix in net:
        product = left.T * matrix * right
        assert sp.simplify(product - product.T) == sp.zeros(3)

    # The three displayed minors force a=b=c=0 if rank drops to <=1.
    assert left.extract([0, 1], [0, 1]).det() == a*a
    assert left.extract([2, 3], [0, 1]).det() == c*c
    assert left.extract([1, 2], [0, 1]).det() == b*b-a*c
    assert left[:, 2] == sp.zeros(4, 1)
    # Actual kappa-kernel relations are stronger: for this net they force
    # all six vectors beta_b(u_0), beta_b(u_1) to vanish.
    recurrence = sp.Matrix(6, 6, lambda i, j:
                           coefficients[j % 3][i + j // 3])
    assert recurrence.det() == -109
    print(json.dumps({
        'field': 'Q',
        'hankel_coefficients': coefficients,
        'determinant_quartic': str(determinant),
        'determinant_smooth': True,
        'stability_reason': 'smooth determinant excludes balanced compression',
        'dimension_H': 3,
        'dimension_H_transpose': 3,
        'all_nonzero_tensors_have_rank': 2,
        'conormal_equations_identically_zero': True,
        'actual_beta_realization_claimed': False,
        'actual_kernel_recurrence_determinant': -109,
    }, indent=2))


if __name__ == '__main__':
    main()
