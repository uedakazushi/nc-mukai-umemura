#!/usr/bin/env python3
"""Exact certificate for the product bound of a regular quadric pencil.

The universal argument (cyclic Frobenius normal form and degeneration) is
proved in papers/sections/apolar-tor-rank.tex. This script checks its
polynomial identities and the fixed 34 by 34 determinant over Z.
"""
from itertools import combinations_with_replacement
import json
import sympy as s


def product_matrix(polynomials, variables):
    monomials = list(combinations_with_replacement(range(4), 4))
    columns = list(combinations_with_replacement(range(len(polynomials)), 2))
    exponents = [tuple(m.count(i) for i in range(4)) for m in monomials]
    result = s.zeros(35, len(columns))
    for j, (a, b) in enumerate(columns):
        poly = s.Poly(polynomials[a] * polynomials[b], *variables)
        for i, exponent in enumerate(exponents):
            result[i, j] = poly.coeff_monomial(exponent)
    return result


def main():
    x = s.symbols('x0:4')
    a, b, c, d = x
    basis = [a*a, a*b, b*b-a*c, b*c-a*d, b*d, c*c, c*d, d*d]
    pairs = list(combinations_with_replacement(range(4), 2))
    evaluation = s.Matrix([
        [int(i+j == 3) for i, j in pairs],
        [int(i+j == 2) for i, j in pairs],
    ])
    coefficients = s.Matrix([
        [s.Poly(f, *x).coeff_monomial(tuple((i, j).count(k) for k in range(4)))
         for f in basis] for i, j in pairs
    ])
    assert evaluation * coefficients == s.zeros(2, 8)
    assert coefficients.rank() == 8

    products = product_matrix(basis, x)
    rows = [i for i in range(35) if i != 10]
    cols = [i for i in range(36) if i not in (27, 33)]
    determinant = products.extract(rows, cols).det()
    assert determinant == -1
    annihilator = s.zeros(1, 35)
    for i in (3, 5, 10):
        annihilator[0, i] = 1
    assert annihilator * products == s.zeros(1, 36)

    # lambda_p is the coefficient of t^3 in the representative modulo p.
    t, e = s.symbols('t e')
    parameters = s.symbols('a0:4')
    p = t**4 + sum(parameters[i]*t**i for i in range(4))
    moments = [s.rem(t**m, p, t).coeff(t, 3) for m in range(8)]
    h = s.Matrix(4, 4, lambda i, j: moments[i+j])
    h1 = s.Matrix(4, 4, lambda i, j: moments[i+j+1])
    assert h.det() == 1
    scaled = {parameters[i]: e**(4-i)*parameters[i] for i in range(4)}
    he, h1e = h.subs(scaled), h1.subs(scaled)
    diagonal = s.diag(1, e, e**2, e**3)
    assert all(s.expand(v) == 0 for v in e**3*he-diagonal*h*diagonal)
    assert all(s.expand(v) == 0 for v in e**2*h1e-diagonal*h1*diagonal)
    assert he.subs(e, 0) == s.Matrix(4, 4, lambda i, j: int(i+j == 3))
    assert h1e.subs(e, 0) == s.Matrix(4, 4, lambda i, j: int(i+j == 2))
    print(json.dumps({
        'nilpotent_pencil_product_rank': 34,
        'fixed_minor_size': 34,
        'fixed_minor_determinant': int(determinant),
        'one_dimensional_cokernel_certificate': True,
        'universal_frobenius_pairing_determinant': 1,
        'weighted_degeneration_identities': 'exact polynomial identities',
        'base_field': 'Q for computation; C for the stated geometric theorem',
    }, indent=2))


if __name__ == '__main__':
    main()
