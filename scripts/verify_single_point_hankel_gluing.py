#!/usr/bin/env python3
"""Exact exclusions for two evaluation cubics meeting at one point."""
import sympy as sp

from verify_rank_ten_hankel_gluing import check_direction, integral_basis_vector


def verify():
    transform = sp.Matrix([[1, 1, 1, 0], [0, 1, 2, 0], [0, 2, -1, 1], [0, 1, 2, 1]])
    change = transform.inv().T

    def cubic_ideal(vector):
        a, b, c, d = vector
        return [a*c-b*b, a*d-b*c, b*d-c*c]

    t = sp.symbols('t')
    restricted = cubic_ideal(transform*sp.Matrix([1, t, t**2, t**3]))
    assert sp.Poly(sp.gcd_list(restricted), t).monic().as_expr() == t
    assert any(cubic_ideal(transform[:, 3]))

    entries = sp.symbols('m:7')
    hankel = sp.Matrix(4, 4, lambda i, j: entries[i+j])
    other = change.T*hankel*change
    defects = [other[0, 2]-other[1, 1], other[0, 3]-other[1, 2], other[1, 3]-other[2, 2]]
    system, _ = sp.linear_eq_to_matrix(defects, entries)
    common = [integral_basis_vector(hankel.subs(dict(zip(entries, v))))
              for v in system.nullspace()]
    assert len(common) == 4 and common[0] == sp.diag(1, 0, 0, 0)
    first = [common[i]+(i+2)*common[0] for i in range(1, 4)]
    reverse = [change.T*n*change for n in first]

    coordinates = sp.symbols('x y z')
    discriminant = sum((x*n for x, n in zip(coordinates, first)), sp.zeros(4)).det()
    derivatives = [sp.diff(discriminant, x) for x in coordinates]
    for x in coordinates:
        chart = sp.groebner([d.subs(x, 1) for d in derivatives],
                            *(y for y in coordinates if y != x), modulus=103)
        assert list(chart) == [1]

    def moments(arrows):
        return [[a[max(0, j-3), min(3, j)] for j in range(7)] for a in arrows]

    return {'forward': check_direction(first, moments(first), change, shared_point=True),
            'reverse': check_direction(reverse, moments(reverse), change.inv(), shared_point=True)}


if __name__ == '__main__':
    print(verify())
