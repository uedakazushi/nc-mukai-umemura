#!/usr/bin/env python3
"""Verify the length-fifteen degeneracy calculation in a rank-nine lift family."""

from itertools import combinations

import sympy as sp
from sympy.polys.matrices import DomainMatrix


PRIME = 101


def relation_matrix(moments):
    return sp.Matrix([[row[i+j] for j in range(5)] for row in moments for i in range(3)])


def reduce_mod_prime(matrix):
    return matrix.applyfunc(lambda q: int(q.p)*pow(int(q.q), -1, PRIME) % PRIME)


def maximal_minors(matrix, variables):
    ring = sp.GF(PRIME).poly_ring(*variables)
    domain_matrix = DomainMatrix.from_Matrix(matrix).convert_to(ring)
    columns = list(range(matrix.cols))
    return [
        ring.to_sympy(domain_matrix.extract(rows, columns).det())
        for rows in combinations(range(matrix.rows), matrix.cols)
    ]


def main():
    change = sp.Matrix([[1, 0, 0, 0], [-2, 0, -2, 2], [2, 2, 0, 0], [1, -1, 1, -2]])
    moments = (
        (12, 16, -55, -28, -12, 12, -36),
        (12, -24, 51, 60, 36, 36, 36),
        (12, 56, -65, -20, -12, 36, -12),
    )
    other = [change.T*sp.Matrix(4, 4, lambda i, j: m[i+j])*change for m in moments]
    other_moments = [list(n[0, :])+[n[1, 3], n[2, 3], n[3, 3]] for n in other]
    basis_change = sp.kronecker_product(sp.eye(3), change[1:, 1:].T.inv())
    relations = relation_matrix(moments)
    quotient = sp.Matrix.vstack(*(v.T for v in relations[:, 1:].T.nullspace()))
    other_relations = basis_change*relation_matrix(other_moments)
    assert quotient.shape == (5, 9)
    assert quotient*other_relations[:, 1:] == sp.zeros(5, 4)

    insert = sp.kronecker_product(sp.eye(3), sp.eye(3)[:, 0])
    quotient, a, b, first, second = map(reduce_mod_prime, (
        quotient, quotient*relations[:, 0], quotient*other_relations[:, 0],
        quotient*insert, quotient*basis_change*insert,
    ))
    for translation, origin in ((first, a), (second, b)):
        # Neither flag center becomes the zero vector at any lift.
        assert DomainMatrix.from_Matrix(translation.row_join(origin)).convert_to(sp.GF(PRIME)).rank() == 4

    coordinates = sp.symbols("x y z")
    for i in range(3):
        axes = [j for j in range(3) if j != i]
        variables = tuple(coordinates[j] for j in axes)
        point = sp.Matrix(coordinates)
        point[i] = 1
        plane = quotient*sp.kronecker_product(point, sp.eye(3))
        inclusion = sp.diag(plane, plane).row_join(first[:, axes].col_join(second[:, axes]))
        # The first six columns represent the two copies of the moving plane.
        rank_drop = sp.groebner(maximal_minors(inclusion, variables), *variables, modulus=PRIME)
        assert list(rank_drop) == [1]
        augmented = inclusion.row_join(a.col_join(b))
        zeros = sp.groebner(maximal_minors(augmented, variables), *variables, modulus=PRIME)
        assert zeros.is_zero_dimensional and len(zeros.polys) == 2
        linear, polynomial = zeros.polys
        assert linear.degree(variables[0]) == 1 and linear.coeff_monomial(variables[0]) == 1
        assert linear.LM(order=zeros.order).exponents == (1, 0)
        assert polynomial.degree(variables[0]) == 0 and polynomial.degree(variables[1]) == 15
        assert polynomial.gcd(polynomial.diff(variables[1])).total_degree() == 0
        print(f"chart {coordinates[i]}=1: injective, 15 reduced points")


if __name__ == "__main__":
    main()
