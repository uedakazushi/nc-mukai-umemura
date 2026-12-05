"""Compare local Smith and direct contraction ranks over the rationals."""

from itertools import combinations, product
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


def correction_rank(block, inputs, outputs):
    with_inputs = block.row_join(inputs)
    with_outputs = block.col_join(outputs)
    full = with_inputs.col_join(outputs.row_join(sp.zeros(outputs.rows, inputs.cols)))
    return full.rank() - with_inputs.rank() - with_outputs.rank() + block.rank()


def check_normal_forms():
    count = 0
    for numerator in (sp.Integer(1), u, u - 1, u - 2, u - 3):
        f = D - u * sp.eye(4)
        c0, eta, c1, c2 = sp.symbols("c0 eta c1 c2")
        h = -c0 / u - eta / u**2 + c1 / (1 - u) + c2 / (2 - u)
        equation = sp.Poly(sp.cancel(f.det() * h - numerator), u)
        coefficients = sp.solve(equation.all_coeffs(), (c0, eta, c1, c2))
        c0, eta, c1, c2 = (coefficients[c] for c in (c0, eta, c1, c2))
        if eta:
            a, b = sp.Matrix([0, 1, 1, 1]), sp.Matrix([[eta, c0, c1, c2]])
        else:
            a, b = sp.Matrix([1, 0, 1, 1]), sp.Matrix([[c0, 0, c1, c2]])

        for root in (0, 1, 2, 3, 4):
            for size in (1, 2, 3):
                identity = sp.eye(size)
                jordan = root * identity
                for i in range(size - 1):
                    jordan[i, i + 1] = 1
                block = sp.kronecker_product(D, identity) - sp.kronecker_product(sp.eye(4), jordan)
                inputs = sp.kronecker_product(a, identity)
                outputs = sp.kronecker_product(b, identity)
                actual = correction_rank(block, inputs, outputs)
                if root == 0:
                    predicted = size - min(size, 2)
                elif root in (1, 2):
                    predicted = size - 1
                else:
                    predicted = size - int(numerator.subs(u, root) == 0)
                assert actual == predicted, (numerator, root, size, actual, predicted)
                count += 1

        for d, right_a, right_b in ((D, a, b), (D.T, b.T, a.T)):
            for e in (1, 2):
                y, z = sp.zeros(e, e + 1), sp.zeros(e, e + 1)
                for i in range(e):
                    y[i, i] = 1
                    z[i, i + 1] = 1
                identity = sp.eye(4)
                # Order the coordinates by singular block position.
                block = sp.kronecker_product(y, identity) + sp.kronecker_product(z, d)
                ti, si = sp.eye(e), sp.eye(e + 1)
                inputs = sp.kronecker_product(ti, right_a).row_join(
                    sp.kronecker_product(ti, d * right_a)
                )
                outputs = sp.kronecker_product(si, right_b * d).col_join(
                    sp.kronecker_product(si, -right_b)
                )
                actual = correction_rank(block, inputs, outputs)
                krylov = sp.Matrix.vstack(*(right_b * d**j for j in range(4)))
                predicted = int(e == 2 and krylov.rank() == 3 and sp.degree(numerator, u) == 1)
                assert actual == predicted, (numerator, e, actual, predicted)
                count += 1
    print(f"{count} exact normal-form block-rank comparisons passed")


def check_first_endpoint_jets():
    a = sp.Matrix([0, 1, 1, 1])
    rows = [vector.T for vector in sp.Matrix.hstack(a, D * a).T.nullspace()]
    b = rows[0] + 3 * rows[1]
    assert sp.Matrix.vstack(*(b * D**j for j in range(4))).rank() == 4
    block_data = []
    for root, multiplicity in ((0, 2), (1, 1), (2, 1), (3, 0), (4, 0)):
        for size in (1, 2, 3, 4):
            identity = sp.eye(size)
            jordan = root * identity
            for i in range(size - 1):
                jordan[i, i + 1] = 1
            block = sp.kronecker_product(D, identity) - sp.kronecker_product(sp.eye(4), jordan)
            inputs = sp.kronecker_product(a, identity)
            allowed = (jordan - root * identity)**multiplicity
            rhs = inputs * allowed
            solution, parameters = block.gauss_jordan_solve(rhs)
            solution = solution.subs(dict.fromkeys(parameters, 0))
            kernel = sp.Matrix.hstack(*block.nullspace()) if block.nullspace() else sp.zeros(4 * size, 0)
            killed = sp.kronecker_product(b, identity) * kernel
            quotient = sp.Matrix.hstack(*killed.T.nullspace()).T if killed.rank() < size else sp.zeros(0, size)
            columns = []
            for row in rows:
                output = quotient * sp.kronecker_product(row, identity) * solution
                columns.append(output.reshape(output.rows * output.cols, 1))
            block_data.append((root, max(size - multiplicity, 0), sp.Matrix.hstack(*columns)))

    count = 0
    for i, (root, order, matrix) in enumerate(block_data):
        assert matrix.rank() == min(2, order)
        for root2, order2, matrix2 in block_data[i:]:
            required = max(order, order2) if root == root2 else order + order2
            assert matrix.col_join(matrix2).rank() == min(2, required)
            count += 1
    print(f"{count} exact comparisons for the first-endpoint jet conditions")


def check_rank_one_evaluation():
    v = sp.Symbol("v")
    count = 0
    low_rank = 0
    for roots in ((0, 0, 1), (0, 0, 2), (0, 1, 2)):
        minimal_polynomial = sp.prod(u - root for root in roots)
        for left_index in (1, 2):
            left = sp.Matrix([[u**i for i in range(left_index + 1)]])
            right = sp.Matrix([1, v])
            for entries in product((0, 1), repeat=2 * (left_index + 1)):
                matrix = sp.Matrix(left_index + 1, 2, entries)
                pairing = sp.rem((v - u) * (left * matrix * right)[0], minimal_polynomial, u)
                polynomial = sp.Poly(pairing, u, v)
                coefficients = sp.Matrix(
                    3, 3, lambda i, j: polynomial.coeff_monomial(u**i * v**j)
                )
                if coefficients.rank() <= 1:
                    low_rank += 1
                    if left_index == 1:
                        assert matrix.is_zero_matrix
                    else:
                        assert any(
                            (left.subs(u, root) * matrix).is_zero_matrix
                            for root in set(roots)
                        )
                count += 1
    print(f"{count} exact evaluation matrices checked ({low_rank} of rank at most one)")


def check_three_dimensional_factor():
    count = 0
    factor_b = sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    factor_y = sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 0, 0]])
    factor_z = sp.Matrix([[0, 1, 0], [0, 0, 0], [0, 0, 1]])
    quotient_y, quotient_z = sp.zeros(3), sp.zeros(3)
    quotient_y[0, 1] = 1
    quotient_z[0, 2] = 1
    identity = sp.eye(4)
    rows = (
        (sp.Matrix([0, 1, 1, 1]), sp.Matrix([[1, 3, -5, 2]])),
        (sp.Matrix([0, 1, 1, 1]), sp.Matrix([[1, 1, -1, 0]])),
        (sp.Matrix([1, 0, 1, 1]), sp.Matrix([[1, 0, -2, 1]])),
    )
    for a, b in rows:
        assert (b * a).is_zero_matrix and (b * D * a).is_zero_matrix
        for d, col, row in ((D, a, b), (D.T, b.T, a.T)):
            x = col * row * d - d * col * row
            contraction = (
                sp.kronecker_product(factor_b, x)
                + sp.kronecker_product(factor_y, identity)
                + sp.kronecker_product(factor_z, d)
            )
            assert contraction.rank() == 11
            assert (
                sp.kronecker_product(sp.eye(3), x)
                + sp.kronecker_product(quotient_y, identity)
                + sp.kronecker_product(quotient_z, d)
            ).rank() == 7
            left = contraction.T.nullspace()[0].T
            kernel = sp.Matrix.hstack(*x.nullspace())
            maps = sp.Matrix.vstack(*(
                left * sp.kronecker_product(sp.eye(3)[:, i], arrow) * kernel
                for i in range(3)
                for arrow in (identity, d)
            ))
            assert maps.rank() == 1
            assert (maps * kernel.gauss_jordan_solve(col)[0]).is_zero_matrix
            count += 1
    print(f"{count} exact tests of the three-dimensional factor and connecting map")


def check_confluent_symmetry():
    v = sp.Symbol("v")
    count = 0
    rank_one = 0
    for divisor in (u**2, (u - 1)**2, u**2 - 1):
        for a, b, c, d in product((-1, 0, 1, 2), repeat=4):
            if a * d == b * c:
                continue
            pairing = sp.rem((v - u) * (-a * u * v + b * u + c * v - d), divisor, u)
            polynomial = sp.Poly(pairing, u, v)
            coefficients = sp.Matrix(
                2, 3, lambda i, j: polynomial.coeff_monomial(u**i * v**j)
            )
            if coefficients.rank() == 1:
                assert b == c, (divisor, a, b, c, d)
                rank_one += 1
            count += 1
    print(f"{count} exact confluent symmetry matrices checked ({rank_one} of rank one)")


def check_j31_contraction():
    rng = Random(31)
    x = sp.zeros(4)
    x[0, 1] = x[0, 2] = x[1, 3] = 1
    d = sp.diag(1, -1, 0, 0)
    d[2, 3] = 1
    half = sp.Rational(1, 2)
    r = sp.Matrix([[0, -half, -1, -1], [0, 0, 0, 1], [0, 0, 0, -3 * half], [0, 0, 0, 0]])
    q = sp.Matrix([[0, -half, 0, 1], [0, 0, 0, 0], [0, 0, 0, half], [0, 0, 0, 0]])
    p = q + x
    assert r * d - d * r == x and r * x == x * r
    assert p * d == d * q and p * x == x * q
    assert r * q == q * r and r * p == p * r
    count = 0
    for size in range(1, 8):
        for sparse in (False, True):
            y = sp.Matrix(size, size, lambda i, j: rng.randint(-2, 2) if not sparse or i < j else 0)
            z = sp.Matrix(size, size, lambda i, j: rng.randint(-2, 2) if not sparse or i < j else 0)
            for scale in (sp.Integer(1), sp.Rational(-3, 2)):
                contraction = (
                    sp.kronecker_product(x, scale * sp.eye(size))
                    + sp.kronecker_product(sp.eye(4), y)
                    + sp.kronecker_product(d, z)
                )
                plus, minus = y + z, y - z
                reduced = (y * plus).row_join(scale * y + z * minus).col_join(
                    sp.zeros(size).row_join(y * minus)
                )
                assert contraction.rank() == 2 * size + reduced.rank()
                kernel_y = y.nullspace()
                yp, ym = y * plus, y * minus
                delta_plus = plus.row_join(sp.Matrix.hstack(*kernel_y)).rank() - plus.rank() if kernel_y else 0
                delta_minus = minus.row_join(sp.Matrix.hstack(*kernel_y)).rank() - minus.rank() if kernel_y else 0
                kernel_minus = ym.nullspace()
                crossing = (
                    yp.row_join((scale * y + z * minus) * sp.Matrix.hstack(*kernel_minus)).rank()
                    - yp.rank() if kernel_minus else 0
                )
                assert (
                    reduced.rank()
                    == 2 * y.rank() + plus.rank() + minus.rank()
                    - 2 * size + delta_plus + delta_minus + crossing
                )
                if kernel_y:
                    kernel = sp.Matrix.hstack(*kernel_y)
                    h0 = y.row_join(z * kernel).rank() - y.rank()
                    assert delta_minus + crossing >= h0
                    if delta_plus == 0 and delta_minus + crossing == h0:
                        kernel_lminus = minus.nullspace()
                        inclusion = plus.row_join(kernel)
                        if kernel_lminus:
                            inclusion = inclusion.row_join(sp.Matrix.hstack(*kernel_lminus))
                        assert inclusion.rank() == plus.rank()
                        left_kernel = y.T.nullspace()
                        projection = sp.Matrix.hstack(*left_kernel).T
                        kernel_phi = (projection * z * kernel).nullspace()
                        if kernel_phi:
                            assert (
                                minus.row_join(kernel * sp.Matrix.hstack(*kernel_phi)).rank()
                                == minus.rank()
                            )
                count += 1
    print(f"{count} exact contraction-rank and crossing comparisons for Jordan type (3,1)")


def check_two_two_equations():
    def blocks(rows):
        return sp.Matrix.vstack(*(sp.Matrix.hstack(*row) for row in rows))

    right_y = sp.eye(2).row_join(sp.zeros(2, 1))
    right_z = sp.zeros(2, 1).row_join(sp.eye(2))
    y = sp.diag(right_y, sp.zeros(2), right_y.T)
    z = sp.diag(right_z, sp.eye(2), right_z.T)
    f = sp.Matrix(1, 2, sp.symbols("f:2"))
    g = sp.Matrix(2, 1, sp.symbols("g:2"))
    a, b, c, d = sp.symbols("a b c d")
    hankel = sp.Matrix([[a, b, c], [b, c, d]])
    regular = sp.Matrix(2, 2, sp.symbols("c0:4"))
    p = blocks([
        [sp.zeros(2), sp.zeros(1, 2).col_join(f), hankel],
        [sp.zeros(2), regular, sp.zeros(2, 2).row_join(g)],
        [sp.zeros(3, 2), sp.zeros(3, 2), sp.zeros(3)],
    ])
    q = blocks([
        [sp.zeros(3), sp.zeros(2, 2).col_join(f), hankel.T],
        [sp.zeros(2, 3), regular, sp.zeros(2, 1).row_join(g)],
        [sp.zeros(2, 3), sp.zeros(2), sp.zeros(2)],
    ])
    assert p * y == y * q and p * z == z * q
    beta = sp.Symbol("beta")
    alpha = sp.Symbol("alpha")
    change = sp.Matrix(7, 7, sp.symbols("B:49"))
    k, s, h, t = change[4:, :3], change[2:4, :3], change[4:, 3:5], change[2:4, 3:5]
    m = alpha * y + beta * z
    residual = p * change - change * q - m
    identities = (
        residual[2:4, :3] - regular * s - g * k[2, :],
        residual[4:, 3:5] + h * regular + k[:, 2] * f,
        residual[2:4, 3:5] - (regular * t - t * regular) - g * h[2, :] + s[:, 2] * f + beta * sp.eye(2),
        residual[:2, :3] - hankel * k - sp.zeros(1, 2).col_join(f) * s + m[:2, :3],
        residual[4:, 5:] + k * hankel.T + h * sp.zeros(2, 1).row_join(g) + m[4:, 5:],
    )
    assert all(identity.expand().is_zero_matrix for identity in identities)
    print("Five symbolic block equations checked for minimal indices (2,2)")


def check_quotient_commutator():
    partitions = ((1,), (2,), (1, 1), (3,), (2, 1), (1, 1, 1))
    count = 0
    for partition in partitions:
        size = sum(partition)
        blocks = []
        for length in partition:
            block = sp.zeros(length)
            for i in range(length - 1):
                block[i, i + 1] = 1
            blocks.append(block)
        action = sp.diag(*blocks)
        kernel = action.nullspace()
        variables = sp.symbols(f"s:{size**2}")
        change = sp.Matrix(size, size, variables)
        for coefficients in product((0, 1), repeat=len(kernel)):
            if not any(coefficients):
                continue
            line = sum(
                (coefficient * vector for coefficient, vector in zip(coefficients, kernel)),
                sp.zeros(size, 1),
            )
            quotient = sp.Matrix.hstack(*line.T.nullspace()).T if size > 1 else sp.zeros(0, size)
            residual = quotient * (action * change - change * action - sp.eye(size))
            matrix, rhs = sp.linear_eq_to_matrix(list(residual), variables)
            assert (matrix.rank() == matrix.row_join(rhs).rank()) == (len(partition) == 1)
            count += 1
        if len(partition) == 1:
            for exponent in range(1, size):
                polynomial = action**exponent
                assert quotient * (
                    polynomial * change - change * polynomial
                    - sum(
                        (
                            action**power * (action * change - change * action)
                            * action**(exponent - 1 - power)
                            for power in range(exponent)
                        ),
                        sp.zeros(size),
                    )
                ) == sp.zeros(size - 1, size)
    print(f"{count} exact quotient commutator systems checked")


def check_regular_root_trace_equations():
    # Basis: the eigenvector and generalized eigenvector at zero, then two simple blocks.
    zero_jordan = sp.zeros(4)
    zero_jordan[0, 1] = 1
    s = sp.Matrix(4, 2, sp.symbols("s:8"))
    h = sp.zeros(2, 1).row_join(sp.Matrix(2, 3, sp.symbols("h:6")))
    p = sp.Matrix(1, 4, sp.symbols("p:4"))
    g = sp.Matrix(4, 1, sp.symbols("g:4"))
    change = sp.Matrix(4, 4, sp.symbols("T:16"))
    raw = sp.Matrix(4, 4, sp.symbols("C:16"))
    relations = sp.solve(list(raw * zero_jordan - zero_jordan * raw), list(raw), dict=True)
    action = raw.subs(relations[0])
    right = action * change - change * action + (-zero_jordan * g).row_join(g) * h
    right -= s * (-p * zero_jordan).col_join(p)
    assert sp.expand(sp.trace(right) - (h * g)[1] - (p * zero_jordan * s)[0] + (p * s)[1]) == 0
    assert sp.expand(sp.trace(zero_jordan * right) + (p * zero_jordan * s)[1]) == 0

    plus_jordan = zero_jordan + sp.diag(0, 0, 0, 1)
    plus_s = s[:3, :].col_join(sp.zeros(1, 2))
    plus_g = g[:3, :].col_join(sp.zeros(1, 1))
    right = (-plus_jordan * plus_g).row_join(plus_g) * h
    right -= plus_s * (-p * plus_jordan).col_join(p)
    assert sp.expand(sp.trace(right) - (h * plus_g)[1] - (p * plus_jordan * plus_s)[0] + (p * plus_s)[1]) == 0
    print("Three symbolic regular-root trace identities checked")


def check_negative_root_trace_equations():
    jordan = sp.diag(0, 0, 0, -1)
    jordan[0, 1] = 1
    s = sp.Matrix(3, 2, sp.symbols("s:6")).col_join(sp.Matrix([[sp.Symbol("a"), 0]]))
    b = sp.Symbol("b")
    h = sp.zeros(2, 1).row_join(sp.Matrix(2, 2, sp.symbols("h:4"))).row_join(sp.Matrix([b, b]))
    p = sp.Matrix(1, 4, sp.symbols("p:4"))
    g = sp.Matrix(4, 1, sp.symbols("g:4"))
    raw = sp.Matrix(4, 4, sp.symbols("C:16"))
    relations = sp.solve(
        list(raw * jordan - jordan * raw) + [raw[3, 3]], list(raw), dict=True
    )
    action = raw.subs(relations[0])
    change = sp.Matrix(4, 4, sp.symbols("T:16"))
    right = action * change - change * action + (-jordan * g).row_join(g) * h
    right -= s * (-p * jordan).col_join(p)
    u = b * g[3]
    v = s[3, 0] * p[3]
    trace = u + (h * g)[1] + p[0] * s[1, 0] - v - (p * s)[1]
    trace_with_jordan = -2 * u + v - p[0] * s[1, 1]
    assert sp.expand(right[3, 3] - (2 * u - v)) == 0
    assert sp.expand(sp.trace(right) - trace) == 0
    assert sp.expand(sp.trace(jordan * right) - trace_with_jordan) == 0
    print("Three symbolic negative-root block and trace identities checked")


def check_rank_five_singular_blocks():
    y1, z1 = sp.Matrix([[1, 0]]), sp.Matrix([[0, 1]])
    y2 = sp.eye(2).row_join(sp.zeros(2, 1))
    z2 = sp.zeros(2, 1).row_join(sp.eye(2))
    p, q = sp.Matrix(1, 2, sp.symbols("p:2")), sp.Matrix(2, 3, sp.symbols("q:6"))
    relations = sp.solve(list(p * y2 - y1 * q) + list(p * z2 - z1 * q), list(q), dict=True)
    assert len(relations) == 1
    assert q.subs(relations[0]) == sp.Matrix([[p[0], p[1], 0], [0, p[0], p[1]]])
    reverse_p = sp.Matrix(2, 1, sp.symbols("r:2"))
    reverse_q = sp.Matrix(3, 2, sp.symbols("s:6"))
    relations = sp.solve(
        list(reverse_p * y1 - y2 * reverse_q) + list(reverse_p * z1 - z2 * reverse_q),
        list(reverse_p) + list(reverse_q),
        dict=True,
    )
    assert len(relations) == 1
    assert reverse_p.subs(relations[0]).is_zero_matrix and reverse_q.subs(relations[0]).is_zero_matrix

    left_plus = (y2 + z2).T
    left_minus = (y2 - z2).T
    intersection = sp.Matrix([1, 0, -1])
    assert left_plus.row_join(intersection).rank() == left_minus.row_join(intersection).rank() == 2
    assert left_minus * sp.Matrix([1, 1]) == intersection
    evaluation = sp.Matrix([[1, -1, 1]])
    assert (evaluation * left_plus).is_zero_matrix
    assert evaluation * z2.T == sp.Matrix([[-1, 1]])

    cross = sp.Matrix(2, 2, sp.symbols("k:4"))
    regular_lift = sp.Matrix(2, 1, sp.symbols("p:2"))
    left_cross = cross.row_join(sp.zeros(2)).col_join(cross.row_join(sp.zeros(2)))
    controlled = left_cross * (-regular_lift).col_join(regular_lift)
    assert controlled == (-cross * regular_lift).col_join(-cross * regular_lift)
    print("Exact minimal-block morphisms and evaluation maps checked for generic rank five")


def check_zero_root_and_j31_constituent():
    def blocks(rows):
        return sp.Matrix.vstack(*(sp.Matrix.hstack(*row) for row in rows))

    right = sp.Matrix(2, 2, sp.symbols("r:4"))
    left = sp.Matrix(2, 2, sp.symbols("l:4"))
    f = sp.Matrix(2, 1, sp.symbols("f:2"))
    g = sp.Matrix(1, 2, sp.symbols("g:2"))
    p = blocks([
        [right, f, sp.zeros(2, 4)],
        [sp.zeros(1, 2), sp.zeros(1), sp.zeros(1, 2).row_join(g)],
        [sp.zeros(4, 2), sp.zeros(4, 1), sp.diag(left, left)],
    ])
    change = sp.Matrix(7, 7, sp.symbols("B:49"))
    q_on_kernel = sp.Matrix.vstack(sp.zeros(2), right, sp.zeros(3, 2))
    difference = p * change[:, 2:4] - change * q_on_kernel
    stripped = difference[:2, :]
    corner = change[:2, 2:4]
    s = change[2, 2:4]
    assert (stripped - (right * corner - corner * right + f * s)).expand().is_zero_matrix
    assert sp.expand(sp.trace(stripped) - (s * f)[0]) == 0

    x = sp.zeros(4)
    x[0, 1] = x[0, 2] = x[1, 3] = 1
    d = sp.diag(1, -1, 0, 0)
    d[2, 3] = 1
    scale = sp.Symbol("scale", nonzero=True)
    factor_b = sp.Matrix([[0, 0, scale], [0, 1, 0], [-1, 0, 0]])
    factor_y = sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 0, 0]])
    factor_z = sp.Matrix([[0, 1, 0], [0, 0, 0], [0, 0, 1]])
    contraction = (
        sp.kronecker_product(factor_b, x)
        + sp.kronecker_product(factor_y, sp.eye(4))
        + sp.kronecker_product(factor_z, d)
    )
    assert (d * x - x * d).rank() == 2 and contraction.rank() == 10
    derivative = contraction.diff(scale)
    assert all((derivative * vector).is_zero_matrix for vector in contraction.nullspace())
    assert all((row.T * derivative).is_zero_matrix for row in contraction.T.nullspace())

    a, b, c, q = sp.symbols("a b c q")
    row_one = sp.Matrix([[0, a, a, b]])
    row_two = sp.Matrix([[0, c, c, q]]) - row_one * d
    row_two_d = row_two * d
    restrictions = (row_two_d[0], row_two_d[1] - row_two_d[2])
    permissible = sp.solve(restrictions, c, dict=True)
    assert permissible and all(
        (row_two.subs(solution) * x).is_zero_matrix for solution in permissible
    )
    print("Exact zero-root trace, three-dimensional factor deformation and right-index-two row checked")


def check_extension_rows_and_small_primary():
    x = sp.zeros(4)
    x[0, 1] = x[0, 2] = x[1, 3] = 1
    d = sp.diag(1, -1, 0, 0)
    d[2, 3] = 1
    rng = Random(102)
    count = 0
    for size in (2, 3, 4):
        for rank in range(size + 1):
            y = sp.diag(*([1] * rank + [0] * (size - rank)))
            z = sp.Matrix(size, size, lambda i, j: rng.randint(-2, 2)) + 5 * sp.eye(size)
            assert y.row_join(z).rank() == size
            kernel_y = sp.eye(size)[:, rank:]
            h0 = y.row_join(z * kernel_y).rank() - rank
            gauge_z = kernel_y.T * z
            assert y.col_join(gauge_z).rank() - gauge_z.rank() == 2 * rank + h0 - size
            kappa = (
                sp.kronecker_product(x, sp.eye(size))
                + sp.kronecker_product(sp.eye(4), y)
                + sp.kronecker_product(d, z)
            )
            kernel = kappa.nullspace()
            for row in y.rowspace() + (y - z).T.nullspace():
                assert all((row.T if row.cols == 1 else row) * vector[3 * size:, :] == sp.zeros(1, 1)
                           for vector in kernel)
            count += 1

    for entries in product((0, 1), repeat=6):
        a, b, c, f, g, h = entries
        y = sp.Matrix([[0, a, b], [0, 0, c], [0, 0, 0]])
        z = sp.Matrix([[0, f, g], [0, 0, h], [0, 0, 0]])
        contraction = (
            sp.kronecker_product(x, sp.eye(3))
            + sp.kronecker_product(sp.eye(4), y)
            + sp.kronecker_product(d, z)
        )
        assert (contraction.rank() == 6) == (y == z**2)
    print(f"{count} exact extension-row tests and 64 small primary contractions checked")


def check_left_evaluation_equations():
    for size in (2, 3):
        for jordan in (sp.zeros(size), sp.eye(size)[:, 0] * sp.eye(size)[1, :]):
            k11, k21, sigma = sp.symbols("k11 k21 sigma")
            cross = sp.Matrix([[k11, -sigma], [k21, sigma]])
            p = sp.Matrix(1, size, sp.symbols(f"p:{size}"))
            g = sp.Matrix(size, 1, sp.symbols(f"g:{size}"))
            s = sp.Matrix(size, 2, sp.symbols(f"s:{2 * size}"))
            h = sp.Matrix(2, size, sp.symbols(f"h:{2 * size}"))
            p_wl = (-jordan * g).row_join(g)
            q_rw = (-p * jordan).col_join(p)
            wr = -p_wl * cross
            lw = -cross * q_rw
            assert (wr[:, 1] + sigma * (sp.eye(size) + jordan) * g).expand().is_zero_matrix
            assert (lw * jordan + cross[:, 1] * p * jordan).expand().is_zero_matrix
            term = p_wl * h - s * q_rw
            assert sp.expand(sp.trace(term) + (h * jordan * g)[0] - (h * g)[1]
                             - (p * jordan * s)[0] + (p * s)[1]) == 0

    x = sp.zeros(4)
    x[0, 1] = x[0, 2] = x[1, 3] = 1
    d = sp.diag(1, -1, 0, 0)
    d[2, 3] = 1
    parameter = sp.Symbol("parameter")
    contraction = x.row_join(sp.eye(4) + parameter * d).col_join(sp.zeros(4).row_join(x))
    e3 = sp.eye(8)[:, 2]
    e4 = sp.eye(8)[:, 3]
    assert contraction.row_join(e3).rank() == contraction.rank()
    assert contraction.row_join(e4).rank() == contraction.rank() + 1
    print("Exact left-evaluation block identities and primary socle map checked")


def check_five_quotient_deformation():
    # Kronecker blocks in target sizes (1, 2, 2) and source sizes (2, 2, 1).
    y = sp.zeros(5)
    z = sp.zeros(5)
    y[0, 0] = y[1, 3] = y[3, 4] = 1
    z[0, 1] = z[1, 2] = z[2, 3] = z[4, 4] = 1
    b = sp.Matrix([
        [0, 0, 0, 0, 1],
        [1, 2, 3, 4, 5],
        [0, 1, 6, 7, 8],
        [0, 0, 1, 2, 3],
        [0, 0, 1, 3, 5],
    ])
    v = sp.eye(5)[:, 2]
    ell = sp.Matrix([[0, 0, 0, 1, 1]])
    c = (ell * b * v)[0]
    assert c != 0 and y * v == sp.zeros(5, 1)
    assert ell * (y - z) == sp.zeros(1, 5)
    assert ell * b[:, :2] == sp.zeros(1, 2)

    changed = b - u * b * v * ell * b / (1 + u * c)
    assert (changed * (b.inv() + u * v * ell) - sp.eye(5)).applyfunc(sp.cancel).is_zero_matrix
    assert changed[3:, :2] == sp.zeros(2)
    assert changed[1:3, :2] == b[1:3, :2]
    for old, new in ((b, changed), (b[3:, 2:4], changed[3:, 2:4])):
        assert sp.cancel(new.det() * (1 + u * c) - old.det()) == 0

    # Adjoin the two scalar subobjects in the source and target.
    y_full = sp.diag(y, sp.zeros(2))
    z_full = sp.diag(z, sp.zeros(2))
    z_full[5:, :5] = sp.Matrix([[1, 0, 0, 0, 0], [2, 3, 5, 7, 11]])
    b_full_inverse = sp.diag(b.inv(), sp.eye(2))
    updated_inverse = b_full_inverse + u * v.col_join(sp.zeros(2, 1)) * ell.row_join(sp.zeros(1, 2))

    def reduced_contraction(inverse):
        plus = y_full + z_full
        minus = y_full - z_full
        return (y_full * inverse * plus).row_join(y_full + z_full * inverse * minus).col_join(
            sp.zeros(7).row_join(y_full * inverse * minus)
        )

    assert reduced_contraction(updated_inverse) == reduced_contraction(b_full_inverse)
    print("Exact five-dimensional quotient deformation and determinant factors checked")


def check_four_quotient_lift():
    g, p, k21, k12, k22, s2, h2, w1, w2 = sp.symbols("g p k21 k12 k22 s2 h2 w1 w2")
    equations = [
        g * k21, g * k22, p * k12, p * k22,
        p * s2 + w1 * k12 + w2 * k22 - 1,
        h2 * g + k21 * w1 + k22 * w2 + 1,
        h2 * g - p * s2 - 1,
    ]
    basis = sp.groebner(equations, g, p, k21, k12, k22, s2, h2, w1, w2)
    assert list(basis) == [1]
    print("Unit ideal for the four-dimensional quotient lift checked")


if __name__ == "__main__":
    check()
    check_normal_forms()
    check_first_endpoint_jets()
    check_rank_one_evaluation()
    check_three_dimensional_factor()
    check_confluent_symmetry()
    check_j31_contraction()
    check_two_two_equations()
    check_quotient_commutator()
    check_regular_root_trace_equations()
    check_negative_root_trace_equations()
    check_rank_five_singular_blocks()
    check_zero_root_and_j31_constituent()
    check_extension_rows_and_small_primary()
    check_left_evaluation_equations()
    check_five_quotient_deformation()
    check_four_quotient_lift()
