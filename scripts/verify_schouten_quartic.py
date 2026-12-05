#!/usr/bin/env python3
"""Verify an exact identity between four binary-form covariants.

This concerns abstract relative quadratic models; it does not compute
the second normal coefficient of the geometric Mukai--Umemura family.
No external packages are required.
"""
from fractions import Fraction as Q
from math import comb
import json


def falling(n, r):
    result = 1
    for j in range(r):
        result *= n - j
    return result


def trans(m, i, n, j, r):
    """Coefficient of T_r(x^(m-i)y^i, x^(n-j)y^j)."""
    if not 0 <= i <= m or not 0 <= j <= n:
        return 0
    if not 0 <= i + j - r <= m + n - 2*r:
        return 0
    return sum((-1)**s*comb(r, s)*falling(m-i, r-s)*falling(i, s)
               *falling(n-j, s)*falling(j, r-s) for s in range(r+1))


def independent_rows(rows):
    echelon, indices = [], []
    for index, row in enumerate(rows):
        residual = list(map(Q, row))
        for pivot, previous in echelon:
            scalar = residual[pivot]
            residual = [a - scalar*b for a, b in zip(residual, previous)]
        pivot = next((j for j, a in enumerate(residual) if a), None)
        if pivot is not None:
            scalar = residual[pivot]
            residual = [a/scalar for a in residual]
            echelon.append((pivot, residual))
            indices.append(index)
            if len(indices) == 3:
                return indices
    raise AssertionError('The three proposed covariants are dependent.')


def determinant3(matrix):
    a, b, c = matrix
    return (a[0]*(b[1]*c[2] - b[2]*c[1])
            - a[1]*(b[0]*c[2] - b[2]*c[0])
            + a[2]*(b[0]*c[1] - b[1]*c[0]))


def main():
    rows, target, module_target, labels = [], [], [], []
    for i in range(9):
        for j in range(i, 9):
            for l in range(5):
                factor = 1 if i == j else 2
                c16 = factor*trans(16, i+j, 4, l, 4)
                c12 = factor*trans(8, i, 8, j, 2)*trans(12, i+j-2, 4, l, 2)
                c8 = factor*trans(8, i, 8, j, 4)
                value = trans(8, i, 12, j+l, 4)
                if i != j:
                    value += trans(8, j, 12, i+l, 4)
                module_value = trans(8, i, 4, l, 4)
                if i != j:
                    module_value += trans(8, j, 4, l, 4)
                rows.append([c16, c12, c8])
                target.append(value)
                module_target.append(module_value)
                labels.append([i, j, l])
    coefficients = [Q(1, 26), Q(136, 77), Q(476, 143)]
    assert len(rows) == 225
    assert all(sum(a*b for a, b in zip(row, coefficients)) == value
               for row, value in zip(rows, target))
    module_coefficients = [Q(1, 26), Q(1, 77), Q(1, 715)]
    assert all(sum(a*b for a, b in zip(row, module_coefficients)) == value
               for row, value in zip(rows, module_target))
    selected = independent_rows(rows)
    determinant = determinant3([rows[i] for i in selected])
    assert determinant != 0
    # The functional kills C8 and B, but not C12.
    assert 77*coefficients[1] - 3536*coefficients[0] == 0
    print(json.dumps({'coefficient_identities_checked': len(rows),
                      'B_in_basis_C16_C12_C8': list(map(str, coefficients)),
                      'module_only_D_in_basis_C16_C12_C8': list(map(str, module_coefficients)),
                      'independent_minor_rows_i_j_l': [labels[i] for i in selected],
                      'independent_minor_integer_determinant': determinant,
                      'gauge_quotient_functional': '77*h12 - 3536*h16',
                      'scope': 'abstract SL2-equivariant quadratic families; geometric coefficient not computed'},
                     indent=2))


if __name__ == '__main__':
    main()
