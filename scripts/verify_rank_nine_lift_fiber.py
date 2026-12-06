#!/usr/bin/env python3
"""Certify the two correction directions over Q(u, v, w)."""

from itertools import permutations

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp


PARAMETERS = sp.symbols("u v w")
ORIGIN = dict.fromkeys(PARAMETERS, 0)
RING = fmpq_mpoly_ctx.get(tuple(map(str, PARAMETERS)))
ZERO = RING.constant(0)


def polynomial_matrix(matrix):
    return [
        [
            RING.from_dict({
                monomial: fmpq(int(c.p), int(c.q))
                for monomial, c in sp.Poly(entry, *PARAMETERS).terms()
            })
            for entry in row
        ]
        for row in matrix.tolist()
    ]


def expression(polynomial):
    return sp.Add(*(
        sp.Rational(int(c.numerator), int(c.denominator))
        * sp.prod(x**degree for x, degree in zip(PARAMETERS, monomial))
        for monomial, c in polynomial.to_dict().items()
    ))


def primitive(row):
    nonzero = [entry for entry in row if entry]
    if not nonzero:
        return row
    divisor = nonzero[0]
    for entry in nonzero[1:]:
        divisor = divisor.gcd(entry)
        if divisor.is_constant():
            break
    divisor *= nonzero[0].leading_coefficient() / divisor.leading_coefficient()
    return [entry // divisor for entry in row]


def multiply(left, right):
    return [
        [sum((a*b for a, b in zip(row, column)), ZERO) for column in zip(*right)]
        for row in left
    ]


def polynomial_kernel(matrix):
    """Fraction-free row reduction and denominator clearing."""
    original = polynomial_matrix(matrix)
    rows = [primitive(row) for row in original]
    pivots = []
    for column in range(matrix.cols):
        index = len(pivots)
        pivot = next((i for i in range(index, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[index], rows[pivot] = rows[pivot], rows[index]
        for i, row in enumerate(rows):
            if i != index and row[column]:
                rows[i] = primitive([
                    rows[index][column]*a - row[column]*b
                    for a, b in zip(row, rows[index])
                ])
        pivots.append(column)

    basis = []
    for column in sorted(set(range(matrix.cols)) - set(pivots)):
        denominator = RING.constant(1)
        for i, pivot in enumerate(pivots):
            entry = rows[i][pivot]
            denominator = denominator*entry // denominator.gcd(entry)
        vector = [ZERO]*matrix.cols
        vector[column] = denominator
        for i, pivot in enumerate(pivots):
            vector[pivot] = -rows[i][column]*(denominator // rows[i][pivot])
        basis.append(primitive(vector))
    if not basis:
        return sp.zeros(0, matrix.cols)
    assert all(not entry for row in multiply(original, list(zip(*basis))) for entry in row)
    return sp.Matrix([[expression(entry) for entry in vector] for vector in basis])


def adjugate_four(matrix):
    def det_three(entries):
        return sum((
            (-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
            * entries[0][p[0]] * entries[1][p[1]] * entries[2][p[2]]
            for p in permutations(range(3))
        ), ZERO)

    return [
        [
            (-1)**(i+j)*det_three([
                [matrix[k][l] for l in range(4) if l != i]
                for k in range(4) if k != j
            ])
            for j in range(4)
        ]
        for i in range(4)
    ]


def correction_numerator(moments, arrows, change):
    relations = sp.Matrix([[m[i+j] for j in range(5)] for m in moments for i in range(3)])
    quotient = polynomial_kernel(relations.T)
    assert quotient.shape == (4, 9)
    flag = [quotient[:, i:i+3] for i in (0, 3, 6)]
    catalecticants = [sp.Matrix(5, 3, lambda i, j: m[i+j]) for m in moments]
    degree_two = sum(
        (sp.kronecker_product(a, h.T) for a, h in zip(catalecticants, flag)),
        sp.zeros(15, 12),
    )
    kernel = polynomial_kernel(degree_two)
    assert kernel.shape == (3, 12)
    line = polynomial_kernel(kernel[:, :4]).T
    assert line.shape == (4, 1)
    entries = sp.symbols("pairing:12")
    operator = sp.Matrix(3, 4, entries)
    equations = list(operator*line)
    for h in flag:
        equations.extend(operator*h - (operator*h).T)
    system, _ = sp.linear_eq_to_matrix(equations, entries)
    pairing = polynomial_kernel(system)
    assert pairing.shape == (1, 12)
    pairing = pairing.reshape(3, 4)
    row = next(sp.eye(4)[i, :] for i in range(4)
               if pairing.subs(ORIGIN).col_join(sp.eye(4)[i, :]).det())

    # Convert to the paired coordinates. The last column is the central part.
    adjugate = adjugate_four(polynomial_matrix(pairing.col_join(row)))
    kernel_blocks = sp.Matrix.vstack(*(kernel[i, :].reshape(3, 4) for i in range(3)))
    transformed = multiply(polynomial_matrix(kernel_blocks), adjugate)
    lifts = [transformed[3*i:3*i+3] for i in range(3)]
    assert all(not lift[0][3] for lift in lifts)
    central = [[lift[i][3] for lift in lifts] for i in (1, 2)]
    i, j = next(
        (i, j) for i in range(3) for j in range(i+1, 3)
        if (central[0][i]*central[1][j] - central[0][j]*central[1][i])(0, 0, 0)
    )
    outside = list(zip(*(
        [entry for row in lifts[k] for entry in row[:3]] for k in (i, j)
    )))
    first, second = map(list, zip(*multiply(outside, [
        [central[1][j], -central[0][j]],
        [-central[1][i], central[0][i]],
    ])))
    first_and_second = primitive(first + second)
    first, second = first_and_second[:9], first_and_second[9:]
    zero_block = [ZERO]*3
    cubic_lifts = list(zip(first + zero_block, zero_block + first, zero_block + second))

    border = sum(
        (sp.kronecker_product(n, row*h) for n, h in zip(arrows, flag)),
        sp.zeros(4, 12),
    )
    # Return to the original first-side basis for the two central arguments.
    adapted_border = -border[1:, :]*sp.kronecker_product(change, sp.eye(3))
    correction = multiply(polynomial_matrix(adapted_border), cubic_lifts)
    return multiply(correction, polynomial_matrix(change[1:, 1:].inv()))


def main():
    u, v, w = PARAMETERS
    moments = (
        (12+u, 16, -55, -28, -12, 12, -36),
        (12+v, -24, 51, 60, 36, 36, 36),
        (12+w, 56, -65, -20, -12, 36, -12),
    )
    change = sp.Matrix([[1, 0, 0, 0], [-2, 0, -2, 2], [2, 2, 0, 0], [1, -1, 1, -2]])
    arrows = [sp.Matrix(4, 4, lambda i, j: m[i+j]) for m in moments]
    hankel = [sp.Matrix(4, 4, lambda i, j: int(i+j == k)) for k in range(7)]
    combined = sp.Matrix.hstack(
        *(n.reshape(16, 1) for n in hankel),
        *((change.T*n*change).reshape(16, 1) for n in hankel),
    )
    assert combined.rank() == 10
    other = [change.T*n*change for n in arrows]
    other_moments = [list(n[0, :])+[n[1, 3], n[2, 3], n[3, 3]] for n in other]
    assert other == [sp.Matrix(4, 4, lambda i, j: m[i+j]) for m in other_moments]
    span = sp.Matrix.hstack(*(n[1:, 1:].reshape(9, 1) for n in arrows))
    assert span.rank() == 3
    annihilator = polynomial_matrix(sp.Matrix.vstack(*(v.T for v in span.T.nullspace())))
    for rows, basis, expected in (
        (moments, sp.eye(4), [0, 0, 1, 0, 1, 0]),
        (other_moments, change, [0, 1, -1, 0, -1, -4]),
    ):
        numerator = correction_numerator(rows, arrows, basis)
        image = multiply(annihilator, [[entry] for row in numerator for entry in row])
        pivot = image[expected.index(1)][0]
        assert pivot and len(image) == len(expected)
        assert all(entry == coefficient*pivot for (entry,), coefficient in zip(image, expected))
        print(expected, flush=True)


def check_first_moment_ramification():
    """Compare the two linear conditions over Q(u, v, w)."""
    u, v, w = PARAMETERS
    moments = (
        (12, 16+u, -55, -28, -12, 12, -36),
        (12, -24+v, 51, 60, 36, 36, 36),
        (12, 56+w, -65, -20, -12, 36, -12),
    )
    arrows = [sp.Matrix(4, 4, lambda i, j: m[i+j]) for m in moments]
    central = sp.Matrix([m[2:] for m in moments])
    z = sp.Symbol("z")
    g0, h0 = [sum(c*z**k for k, c in enumerate(q)) for q in central.nullspace()]
    g, h = g0+h0, g0+2*h0
    assert all(sp.degree(f, z) == 4 and f.subs(z, 0) for f in (g, h))
    assert sp.degree(sp.gcd(g, h), z) == 0
    assert sp.degree(sp.gcd(h, sp.diff(h, z)), z) == 0

    representative, free = central.gauss_jordan_solve(sp.Matrix([m[1] for m in moments]))
    polynomial = sum(c.subs(dict.fromkeys(free, 0))*z**k for k, c in enumerate(representative))

    def residue_sum(numerator, denominator):
        reduced = sp.rem(numerator*sp.invert(denominator, h, z), h, z)
        return sp.Poly(reduced, z).nth(3)/sp.Poly(h, z).LC()

    a0, a1, a2 = [
        -residue_sum((z*polynomial-1)*z**max(k-1, 0), g*z**int(k == 0))
        for k in range(3)
    ]
    ramification = polynomial_matrix(sp.Matrix([[
        g.subs(z, 0)*(a0*a2-a1*a1) + a2/h.subs(z, 0),
        h.subs(z, 0)*(a0*a2-a1*a1),
    ]]))[0]
    correction = correction_numerator(moments, arrows, sp.eye(4))
    moments_of_correction = [
        correction[0][0], correction[0][1], correction[0][2], correction[1][2], correction[2][2],
    ]
    pencil = polynomial_matrix(sp.Matrix([[sp.Poly(f, z).nth(j) for j in range(5)] for f in (g, h)]))
    values = [row[0] for row in multiply(pencil, [[m] for m in moments_of_correction])]
    assert any(ramification) and any(values)
    assert values[0]*ramification[1] == values[1]*ramification[0]
    print("First-moment ramification identity verified over Q(u, v, w)")


if __name__ == "__main__":
    main()
    check_first_moment_ramification()
