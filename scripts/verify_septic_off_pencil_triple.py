"""Verify a smooth septic with an off-pencil triple evaluation degeneracy."""

import sympy as sp


def main():
    x, y, z, u = sp.symbols("x y z u")
    coordinates = (x, y, z)
    pencil = sp.diag(0, 0, 0, 1, 2, 3, 4)
    pencil[1, 0] = pencil[2, 1] = 1
    transverse = sp.Matrix([
        [0, 0, 1, 1, 2, 1, 1],
        [1, 0, 0, 0, 0, 0, 0],
        [1, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 2, 2, 2, -1],
        [0, 0, 1, -2, 2, -2, -1],
        [0, 0, 1, -1, 2, -2, 2],
        [0, 0, -2, 0, -2, 1, 0],
    ])
    beta = x * sp.eye(7) + y * pencil + z * transverse
    determinant = beta.det(method="domain-ge")
    partials = [sp.diff(determinant, coordinate) for coordinate in coordinates]
    for chart in coordinates:
        variables = tuple(coordinate for coordinate in coordinates if coordinate != chart)
        basis = sp.groebner(
            [partial.subs(chart, 1) for partial in partials],
            *variables, modulus=101, order="grevlex", method="f5b",
        )
        assert list(basis) == [1], (chart, basis)

    assert beta[3:, :2] == sp.zeros(4, 2)
    flag = beta[:3, :2]
    minors = [flag[[i, j], :].det() for i, j in [(0, 1), (0, 2), (1, 2)]]
    assert sp.groebner([minor.subs(z, 0) for minor in minors], x, y) == sp.groebner(
        [x**2, x*y, y**2], x, y,
    )
    affine_flag = sp.groebner([minor.subs(z, 1) for minor in minors], x, y)
    assert affine_flag == sp.groebner([x - (y + 1)**2, (y + 1)**3], x, y)

    matrices = (sp.eye(7), pencil, transverse)
    flag_dual = sp.Matrix.vstack(*(matrix[:3, :2].T for matrix in matrices))
    first_flag = sp.Matrix.vstack(*(row.T for row in flag_dual.T.nullspace()))
    quotient = [matrix[3:, 2:] for matrix in matrices]
    diagonal_contraction = sum(
        (
            sp.kronecker_product(first_flag[:, 2 * i:2 * i + 2], matrix)
            for i, matrix in enumerate(quotient)
        ),
        sp.zeros(12, 10),
    )
    assert diagonal_contraction.rank() == 10
    assert sp.Matrix.hstack(*quotient[:2]).rank() == 4

    rows = sp.eye(7)
    left_kernel = rows[1, :] + u * rows[2, :]
    plane_first = rows[0, :] - u**2 * rows[2, :]
    point = {x: u**2, y: -1-u, z: 1}
    assert (left_kernel * beta.subs(point)).applyfunc(sp.expand) == u**3 * rows[2, :]
    assert (left_kernel * pencil - plane_first - u * left_kernel).applyfunc(
        sp.expand
    ) == sp.zeros(1, 7)
    assert (
        left_kernel * transverse - (1 + u) * plane_first - u * left_kernel
    ).applyfunc(sp.expand) == u**3 * rows[2, :]
    print("Smooth septic modulo 101, triple flag, and off-pencil rank-drop jet, and diagonal ranks verified.")


if __name__ == "__main__":
    main()
