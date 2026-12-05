"""Compare local Smith and direct contraction ranks over the rationals."""

from itertools import combinations
from random import Random

import sympy as sp


u = sp.Symbol("u")
D = sp.diag(sp.Matrix([[0, 1], [0, 0]]), 1, 2)


def valuation(polynomial, root):
    shifted = sp.Poly(polynomial.subs(u, u + root), u)
    return min((degree[0] for degree, value in shifted.terms() if value), default=sp.oo)


def minimum_minor_valuation(matrix, size, root):
    return min(
        valuation(matrix.extract(rows, columns).det(), root)
        for rows in combinations(range(matrix.rows), size)
        for columns in combinations(range(matrix.cols), size)
    )


def check():
    rng = Random(19)
    pairs = [
        (sp.Matrix([1, 0, 1, 0]), sp.Matrix([[0, 1, 0, 1]])),
        (sp.eye(4)[:, 0], sp.eye(4)[3, :]),
    ]
    while len(pairs) < 18:
        a = sp.Matrix([rng.randint(-2, 2) for _ in range(4)])
        basis = sp.Matrix.hstack(a, D * a).T.nullspace()
        b = sum((rng.randint(-2, 2) * vector for vector in basis), sp.zeros(4, 1)).T
        if a != sp.zeros(4, 1) and b != sp.zeros(1, 4):
            pairs.append((a, b))

    count = 0
    f = D - u * sp.eye(4)
    for a, b in pairs:
        with_column = f.row_join(-a)
        with_row = f.col_join(b)
        g = with_column.col_join(b.row_join(sp.zeros(1, 1)))
        determinant = g.det()
        for root in (0, 1, 2, 3):
            r = valuation(f.det(), root)
            alpha = minimum_minor_valuation(with_column, 4, root)
            beta = minimum_minor_valuation(with_row, 4, root)
            m = minimum_minor_valuation(g, 4, root)
            n = valuation(determinant, root) - m
            for size in (1, 2, 3):
                identity = sp.eye(size)
                jordan = root * identity
                for i in range(size - 1):
                    jordan[i, i + 1] = 1
                block = sp.kronecker_product(D, identity) - sp.kronecker_product(sp.eye(4), jordan)
                column = sp.kronecker_product(-a, identity)
                row = sp.kronecker_product(b, identity)
                bordered = block.row_join(column).col_join(row.row_join(sp.zeros(size, size)))
                actual = (
                    bordered.rank()
                    - block.row_join(column).rank()
                    - block.col_join(row).rank()
                    + block.rank()
                )
                predicted = (
                    size - min(size, r) + min(size, alpha) + min(size, beta)
                    - min(size, m) - min(size, n)
                )
                assert actual == predicted, (a, b, root, size, actual, predicted)
                if determinant == 0:
                    assert actual == int(root == 0 and alpha == beta == 1 and size == 1)
                count += 1
    print(f"{count} exact block-rank comparisons passed")


if __name__ == "__main__":
    check()
