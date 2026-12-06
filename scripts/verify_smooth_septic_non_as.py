#!/usr/bin/env python3
"""A smooth-septic point in the reverse projective rank locus, not AS.

Default smoothness verification is exact over F_101; projective properness
then proves smoothness in characteristic zero.  --rational-smoothness runs
the same three affine Jacobian ideal calculations directly over Q (~33 s).
The connecting-map formulas are also checked over Q in the three cases
used by the cyclic-vector proof of the small-partition exclusion theorem.
A separate exact F_101 witness checks the open rank conditions for (3,5) flags.
"""
import argparse
import json
from itertools import combinations, combinations_with_replacement, product
from random import Random

import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix


def rank(matrix):
    return DomainMatrix.from_Matrix(matrix).to_field().rank()


def data():
    diagonal = sp.diag(*range(7))
    u = sp.ones(7, 1)
    v = sp.Matrix([1, 2, 3, 5, 7, 11, 13])
    beta = [sp.eye(7), diagonal, diagonal**2 + u*v.T]
    n2 = [sp.Matrix([[1, 0], [0, 0]]),
          sp.Matrix([[0, 1], [1, 0]]),
          sp.Matrix([[0, 0], [0, 1]])]
    point, other = [0, -1, 1], [2, -3, 1]
    n4 = [sp.diag(n2[b], point[b], other[b]) for b in range(3)]
    return beta, n2, point, other, n4


def check_septic_cross_extensions():
    """Check signs and representatives of all cases; not a sampling proof."""
    t = sp.symbols('t')
    a = sp.symbols('a0:3')
    b = sp.symbols('b0:3')
    p = sp.symbols('p0:3')
    h0, h1 = sp.symbols('h0 h1')
    polynomial = b[0]+(b[1]-a[0])*t+(b[2]-a[1])*t*t-a[2]*t**3
    gauge = {a[i]: -h0*p[i] for i in range(3)}
    gauge.update({b[i]: -h1*p[i] for i in range(3)})
    assert sp.expand(polynomial.subs(gauge)-(h0*t-h1)*sum(
        p[i]*t**i for i in range(3))) == 0

    x = sp.zeros(7)
    for i in range(6):
        x[i, i+1] = 1
    u = sp.eye(7)[:, 6]
    ell = sp.eye(7)[0, :]
    assert rank(sp.Matrix.hstack(*[x**i*u for i in range(7)])) == 7
    assert rank(sp.Matrix.vstack(*[ell*x**i for i in range(7)])) == 7
    beta = [sp.eye(7), x, x*x+u*ell]
    standard = [sp.Matrix([[1, 0], [0, 0]]),
                sp.Matrix([[0, 1], [1, 0]]),
                sp.Matrix([[0, 0], [0, 1]])]
    kappa = sum((sp.kronecker_product(n, m) for n, m in zip(standard, beta)),
                sp.zeros(14))
    assert rank(kappa) == 8
    kernel = sp.Matrix.hstack(*kappa.nullspace())
    cokernel = sp.Matrix.hstack(*kappa.T.nullspace()).T
    quotient = sp.eye(7)[:6, :]
    assert quotient*u == sp.zeros(6, 1)
    poly_at_x = b[0]*sp.eye(7)+(b[1]-a[0])*x+(b[2]-a[1])*x*x-a[2]*x**3
    report = []
    for point, expected_pair in [([1, 0, 1], [True, True]),
                                  ([0, 0, 1], [True, False]),
                                  ([0, 1, 0], [False, True])]:
        matrix = sum((point[i]*beta[i] for i in range(3)), sp.zeros(7))
        assert rank(matrix) == 6
        k = matrix.nullspace()[0]
        q = matrix.T.nullspace()[0].T
        assert [point[2] != 0, (ell*k)[0] != 0] == expected_pair
        raw = sum(((b[i]*sp.eye(7)-a[i]*x)*beta[i]*k for i in range(3)),
                  sp.zeros(7, 1))
        formula = poly_at_x*k-a[2]*x*u*(ell*k)[0]
        assert (quotient*(raw-formula)).applyfunc(sp.expand) == sp.zeros(6, 1)

        forward, reverse = [], []
        for arrow in range(3):
            for entry in range(2):
                delta = sp.zeros(2, 1)
                delta[entry, 0] = 1
                forward.append(cokernel*sp.kronecker_product(delta, beta[arrow])*k)
                reverse.append((q*sp.kronecker_product(delta.T, beta[arrow])*kernel).T)
        assert rank(sp.Matrix.hstack(*forward)) == 2
        assert rank(sp.Matrix.hstack(*reverse)) == 2
        report.append({'point': point, 'p2_nonzero': expected_pair[0],
                       'ell_k_nonzero': expected_pair[1],
                       'forward_connecting_rank': 2, 'reverse_connecting_rank': 2})
    return {'field': 'Q', 'polynomial_coboundary_identity': True,
            'cyclic_vector_dimensions': [7, 7], 'kappa_two_rank': 8,
            'cases': report,
            'scope': 'formula and representative checks of all three cases; '
                     'the all-point theorem is proved by cyclicity, not sampling'}


def check_rank_three_extension_witness():
    """Certify one open rank condition on the (3,5)-flag incidence."""
    beta = [sp.Matrix(block) for block in [
        [
            (-2, -1, -3, 1, 2, 0, 0),
            (0, 0, 2, 0, -1, 1, -1),
            (-3, -1, -3, 0, -1, -1, -2),
            (0, 2, 1, -2, 3, 1, 1),
            (3, 1, 2, 3, 3, 2, -2),
            (0, 0, 0, 0, -3, -1, -1),
            (0, 0, 0, -2, 0, -2, 1),
        ],
        [
            (-1, -2, -1, 2, -1, 3, 2),
            (1, -2, 1, -1, 2, 1, 2),
            (3, 1, 0, -1, -3, 3, 0),
            (-3, 3, -2, 0, 2, 0, 0),
            (0, -3, 2, -3, -1, -1, 0),
            (0, 0, 0, 2, 3, 1, 0),
            (0, 0, 0, -1, 0, -3, 1),
        ],
        [
            (-1, 3, 2, 1, 0, -3, 0),
            (-1, 0, 3, 1, -1, -2, -3),
            (-1, 0, 1, -1, 3, -1, 3),
            (3, 3, 3, -1, 0, -1, 1),
            (-1, -1, 2, -3, -2, -3, 3),
            (0, 0, 0, -2, -1, 3, -3),
            (0, 0, 0, 2, -1, -3, 0),
        ],
    ]]
    field = sp.GF(101)

    def over_field(matrix):
        return DomainMatrix.from_Matrix(matrix).convert_to(field)

    restriction = sp.Matrix.hstack(*(arrow[:5, :3] for arrow in beta))
    restriction_ff = over_field(restriction)
    assert restriction_ff.rank() == 5
    kernel = restriction_ff.nullspace().to_Matrix().T
    reflected = [kernel[3 * b:3 * b + 3, :].T for b in range(3)]
    kappa = sum((sp.kronecker_product(a, b)
                 for a, b in zip(reflected, beta)), sp.zeros(28, 21))
    kappa_ff = over_field(kappa)
    assert kappa_ff.rank() == 20

    cokernel = kappa_ff.transpose().nullspace().to_Matrix()
    extension_columns = [
        (cokernel * sp.kronecker_product(sp.eye(4)[:, i], b)).reshape(56, 1)
        for b in beta for i in range(4)
    ]
    extension_rank = over_field(sp.Matrix.hstack(*extension_columns)).rank()
    assert extension_rank == 9
    return {'field': 'F_101', 'restriction_rank': 5,
            'kappa_rank': 20, 'extension_map_rank': extension_rank}


def check_maximal_double_embedding_fibers():
    """Certify ranks and projective lines avoiding the tangent rank-drop scheme."""
    def partitions(total, length):
        return [parts for parts in combinations_with_replacement(range(total + 1), length)
                if sum(parts) == total]

    def hom_dimension(source, target):
        return sum(max(0, b - a + 1) for a in source for b in target)

    types_a = [(m, u, v) for u in range(1, 5) for v in range(1, u + 1)
               for m in range(1, v + 1) if u + v <= 5]
    maximal = set()
    for count_a, count_b in product(range(3), range(6)):
        for types, lengths in product(combinations_with_replacement(types_a, count_a),
                                      combinations_with_replacement(range(1, 6), count_b)):
            source_length = sum(m for m, u, v in types)
            target_length = sum(u + v for m, u, v in types) + sum(lengths)
            if source_length > 3 or target_length > 5:
                continue
            torsion_end = sum(u + 3*v for m, u, v in types) + sum(lengths)
            for k, l in product(partitions(3-source_length, 4), partitions(5-target_length, 2)):
                dimension = (132 + count_a + count_b - hom_dimension(k, k) - hom_dimension(l, l)
                             + 3*hom_dimension(k, l) + source_length + 10*target_length - torsion_end)
                assert dimension <= 178
                if dimension >= 177:
                    maximal.add((dimension, types, lengths, k, l))

    def pencil(degrees, torsion):
        first = [sp.eye(d).col_join(sp.zeros(1, d)) for d in degrees]
        second = [sp.zeros(1, d).col_join(sp.eye(d)) for d in degrees]
        for root, size in torsion:
            first.append(sp.eye(size))
            second.append(sp.Matrix(size, size, lambda i, j: root*int(i == j) + int(j == i+1)))
        return sp.diag(*first), sp.diag(*second)

    def reduced_tangents(source, target):
        constraints = sp.BlockMatrix([
            [sp.kronecker_product(p.T, sp.eye(7)), -sp.kronecker_product(sp.eye(3), q)]
            for p, q in zip(source, target)
        ]).as_explicit()
        basis = constraints.nullspace()
        fixed_columns = sp.Matrix.vstack(*(sp.kronecker_product(sp.eye(3), q) for q in target))
        projection = sp.Matrix.hstack(*fixed_columns.T.nullspace()).T
        assert projection.shape == (27, 42)

        for seed in (81, 82):
            rng = Random(seed)
            blocks = []
            for _ in range(3):
                vector = sum((rng.randrange(-3, 4)*b for b in basis), sp.zeros(64, 1))
                beta = sp.Matrix(7, 7, list(vector[:49])).T
                first = sp.Matrix(3, 5, list(vector[49:])).T
                block = sp.kronecker_product(sp.eye(3), beta).row_join(
                    -sp.kronecker_product(first.T, sp.eye(7))
                )
                blocks.append(projection * sp.diag(block, block))
            tangent = sp.Matrix.vstack(*blocks)
            assert all(coefficient.is_Integer for coefficient in tangent)
            yield np.array(tangent, dtype=np.int64)

    prime = 101

    def modular_elimination(matrix):
        work = matrix.copy() % prime
        rows = list(range(work.shape[0]))
        columns = []
        determinant = 1
        for column in range(work.shape[1]):
            row = len(columns)
            candidates = np.flatnonzero(work[row:, column])
            if not len(candidates):
                continue
            pivot_row = row + candidates[0]
            if pivot_row != row:
                work[[row, pivot_row]] = work[[pivot_row, row]]
                rows[row], rows[pivot_row] = rows[pivot_row], rows[row]
                determinant = -determinant
            pivot = int(work[row, column])
            determinant = determinant * pivot % prime
            work[row] = work[row] * pow(pivot, -1, prime) % prime
            work[row+1:] = (work[row+1:] - work[row+1:, column, None]*work[row]) % prime
            columns.append(column)
            if len(columns) == work.shape[0]:
                break
        return rows[:len(columns)], columns, determinant

    parameter = sp.Symbol("t")
    # A 75-minor of a linear pencil has degree at most 75.
    factors = [sp.Poly(parameter-i, parameter, modulus=prime) for i in range(75)]

    def minor_polynomial(constant, linear):
        values = []
        for i in range(76):
            _, pivots, determinant = modular_elimination(constant + i*linear)
            values.append(determinant if len(pivots) == 75 else 0)
        result = sp.Poly(0, parameter, modulus=prime)
        falling = sp.Poly(1, parameter, modulus=prime)
        inverse_factorial = 1
        for i in range(76):
            result += values[0]*inverse_factorial*falling
            if i < 75:
                falling *= factors[i]
                inverse_factorial = inverse_factorial * pow(i+1, -1, prime) % prime
                values = [(b-a) % prime for a, b in zip(values, values[1:])]
        return result

    expected = set()
    ranks = []
    gcd_degrees = []
    for count in range(3):
        k = (0,)*(count+1) + (1,)*(3-count)
        l = (2-count, 3-count)
        expected.add((178, ((1, 1, 1),)*count, (), k, l))
        source = pencil(k, [(root, 1) for root in range(count)])
        target = pencil(l, [(root, 1) for root in range(count) for _ in range(2)])
        constant, linear = reduced_tangents(source, target)
        assert len(modular_elimination(constant)[1]) == len(modular_elimination(linear)[1]) == 75
        ranks.append(120)
        gcd = sp.Poly(0, parameter, modulus=prime)
        for i in range(2):
            row_order = np.random.default_rng(i).permutation(81)
            column_order = np.random.default_rng(i+10).permutation(112)
            rows, columns, _ = modular_elimination((constant+i*linear)[np.ix_(row_order, column_order)])
            assert len(columns) == 75
            selection = np.ix_(row_order[rows], column_order[columns])
            gcd = gcd.gcd(minor_polynomial(constant[selection], linear[selection]))
        assert gcd.degree() == 0
        gcd_degrees.append(gcd.degree())

    k, l = (0, 0, 0, 1), (0, 1)
    expected.add((177, ((2, 2, 2),), (), k, l))
    constant = next(reduced_tangents(pencil(k, [(0, 2)]), pencil(l, [(0, 2), (0, 2)])))
    assert len(modular_elimination(constant)[1]) == 75
    ranks.append(120)
    assert maximal == expected
    return {"ranks": ranks, "affine_minor_gcd_degrees": gcd_degrees}


def check_positive_two_three_flag_tangents():
    """Show the tangent can vanish on the two exceptional pair strata."""
    first_source = (0, 1)
    first_target = (0, 1, 2)
    ranks = []
    cases = [
        ((2, 3), (3, 4, 5), True),
        ((1, 2), (1, 2, 3), False),
        ((2, 3), (2, 3, 4), False),
    ]
    for second_source, second_target, rank_two_bottom in cases:
        rng = Random(63)
        arrows = [
            sp.Matrix(7, 7, lambda i, j: rng.randrange(-3, 4)
                      if (j not in first_source or i in first_target)
                      and (j not in second_source or i in second_target) else 0)
            for _ in range(3)
        ]
        if rank_two_bottom:
            for arrow, bottom in zip(arrows, ((1, 0, 0), (0, 1, 0), (0, 0, 0))):
                arrow[6, 4:7] = sp.Matrix([bottom])
        restriction = [arrow.extract(first_target, first_source) for arrow in arrows]
        quotient = [arrow.extract(range(3, 7), range(2, 7)) for arrow in arrows]
        tangent = sp.BlockMatrix([
            [sp.kronecker_product(sp.eye(2), b), -sp.kronecker_product(a.T, sp.eye(4))]
            for a, b in zip(restriction, quotient)
        ]).as_explicit()
        tangent_rank = rank(tangent)
        assert tangent_rank == 22
        ranks.append(tangent_rank)
    return ranks


def check_positive_three_four_flag_tangents():
    """Show the first flag is rigid at a point of each maximal smooth pair type."""
    ranks = []
    cases = [((3, 4, 5), (3, 4, 5, 6)), ((1, 2, 3), (1, 2, 3, 4))]
    for second_source, second_target in cases:
        rng = Random(63)
        arrows = [
            sp.Matrix(7, 7, lambda i, j: rng.randrange(-3, 4)
                      if (j >= 3 or i < 4)
                      and (j not in second_source or i in second_target) else 0)
            for _ in range(3)
        ]
        tangent = sp.BlockMatrix([
            [sp.kronecker_product(sp.eye(3), arrow[4:7, 3:7]),
             -sp.kronecker_product(arrow[:4, :3].T, sp.eye(3))]
            for arrow in arrows
        ]).as_explicit()
        tangent_rank = rank(tangent)
        assert tangent_rank == 24
        ranks.append(tangent_rank)
    return ranks


def check_skew_factor_pivots():
    """Exact pivot and border checks for the alternating three-dimensional factor."""
    size = 7
    zero = sp.zeros(size)
    identity = sp.eye(size)
    x = sp.diag(*range(size)) + identity[:, 0]*identity[6, :] + identity[:, 6]*identity[2, :]
    y = identity[:, 1]*identity[6, :] + identity[:, 6]*identity[3, :] + identity[:, 4]*identity[5, :]

    def contraction(b):
        return sp.BlockMatrix([[zero, y, -x], [-y, zero, b], [x, -b, zero]]).as_explicit()

    assert rank(contraction(identity)) == 14 + rank(x*y-y*x)
    singular = contraction(sp.diag(sp.eye(6), 0))
    pivot = list(range(7, 13)) + list(range(14, 20))
    remain = list(range(7)) + [13, 20]
    reduced = singular.extract(remain, remain) - (
        singular.extract(remain, pivot) * singular.extract(pivot, pivot).inv()
        * singular.extract(pivot, remain)
    )
    assert reduced[:7, 7:] == y[:, -1].row_join(-x[:, -1])
    assert reduced[7:, :7] == (-y[-1, :]).col_join(x[-1, :])
    assert reduced[7:, 7:] == sp.zeros(2)
    assert rank(reduced) >= 4
    return rank(reduced)


def check_skew_three_one_extension():
    """Check the Schur complement for a polynomial extension of the skew factor."""
    size = 7
    identity = sp.eye(size)
    zero = sp.zeros(size)
    b = sp.diag(0, 0, 1, 2, 3, 4, 5) + identity[:, 0]*identity[4, :]
    y = sp.diag(*range(size)) + identity[:, 1]*identity[2, :]
    a, beta, c = sp.symbols("a beta c")
    whole = sp.BlockMatrix([
        [zero, y, -identity, zero],
        [-y, zero, b, a*identity+beta*y],
        [identity, -b, zero, c*y],
        [zero, zero, zero, b],
    ]).as_explicit()
    pivot = list(range(size)) + list(range(2*size, 3*size))
    remain = list(range(size, 2*size)) + list(range(3*size, 4*size))
    residual = whole.extract(remain, remain) - (
        whole.extract(remain, pivot) * whole.extract(pivot, pivot).inv()
        * whole.extract(pivot, remain)
    )
    expected = sp.BlockMatrix([
        [b*y-y*b, a*identity+beta*y+c*y**2], [zero, b]
    ]).as_explicit()
    assert residual == expected
    return True


def check_skew_three_one_mobius_deformations():
    """Exact commutator and polynomial factors, including nonsemisimple Y."""
    y = sp.diag(0, 0, 1, 2)
    y[0, 1] = 1
    b = sp.Matrix([[0, 1, 2, 3], [4, 0, 2, 1], [1, 4, 3, 1], [2, 0, 3, 1]])
    identity = sp.eye(4)
    parameter = sp.Symbol("s")
    cases = [
        (y**2-y, (parameter-1)*y+identity, parameter, -1),
        (y**2, parameter*y+identity, 1, 0),
        (y, identity, parameter, None),
    ]
    for polynomial, denominator, multiplier, linear_coefficient in cases:
        inverse = denominator.inv()
        transformed_y = multiplier*y*inverse
        transformed_b = inverse*b
        commutator = transformed_b*transformed_y-transformed_y*transformed_b
        expected = multiplier*inverse**2*(b*y-y*b)*inverse
        assert (commutator-expected).applyfunc(sp.cancel).is_zero_matrix
        transformed_polynomial = (transformed_y if linear_coefficient is None
                                  else transformed_y**2+linear_coefficient*transformed_y)
        assert (transformed_polynomial-multiplier*inverse**2*polynomial).applyfunc(sp.cancel).is_zero_matrix
    return len(cases)


def check_skew_three_one_shear():
    """Check the polynomial difference on the kernel of the fixed arrow."""
    identity = sp.eye(4)
    b = identity[:, 0]*identity[1, :] + identity[:, 1]*identity[2, :]
    y = sp.Matrix([[0, 1, 2, 3], [4, 0, 2, 1], [1, 4, 3, 1], [2, 0, 3, 1]])
    t, linear, quadratic = sp.symbols("t linear quadratic")
    changed_y = y + t*b
    kernel = sp.Matrix.hstack(*b.nullspace())
    commutator = b*y-y*b
    assert b*changed_y-changed_y*b == commutator
    difference = linear*(changed_y-y) + quadratic*(changed_y**2-y**2)
    assert ((difference-quadratic*t*commutator)*kernel).applyfunc(sp.expand).is_zero_matrix
    return True


def check_skew_three_one_graded_blocks():
    """Compare the full and degree-wise residual ranks over Q."""
    grades = [list(range(2)), list(range(2, 5)), list(range(5, 7))]
    size = sum(map(len, grades))
    y = sp.diag(sp.Matrix([[0, 1], [0, 0]]), sp.diag(1, 2, 3), sp.diag(4, 5))
    b = sp.zeros(size)
    b[2:5, :2] = sp.Matrix([[1, 2], [3, 0], [1, 1]])
    b[5:7, 2:5] = sp.Matrix([[2, 1, 0], [0, 1, 2]])
    commutator = b*y-y*b
    polynomial = (y-sp.eye(size))*(y-2*sp.eye(size))
    residual = sp.BlockMatrix([[commutator, polynomial], [sp.zeros(size), b]]).as_explicit()
    rows, columns, blocks = [], [], []
    for i, current in enumerate(grades):
        preceding = grades[i-1] if i else []
        following = grades[i+1] if i+1 < len(grades) else []
        block_rows = current + [size+j for j in following]
        block_columns = preceding + [size+j for j in current]
        blocks.append(residual.extract(block_rows, block_columns))
        rows.extend(block_rows)
        columns.extend(block_columns)
    assert residual.extract(rows, columns) == sp.diag(*blocks)
    assert rank(residual) == sum(rank(block) for block in blocks)
    return [rank(block) for block in blocks]


def check_skew_three_one_terminal_weights():
    """Exhaust the dimensions and residual ranks in the regular second branch."""
    totals = {}
    for k in (3, 4, 5):
        examined = surviving = 0
        for cuts in combinations(range(1, 7), k-1):
            boundaries = (0,) + cuts + (7,)
            dimensions = tuple(b-a for a, b in zip(boundaries, boundaries[1:]))
            if k == 5 and sorted(dimensions) != [1, 1, 1, 2, 2]:
                continue
            if dimensions[-2:] == (1, 1):
                continue
            grades = dict(enumerate(dimensions))

            def source(i):
                return grades.get(i-1, 0) + grades.get(i, 0)

            def target(i):
                return grades.get(i, 0) + grades.get(i+1, 0)

            bounds = []
            for i in range(k):
                minimum = int(i < k-1) + int(i > 0 and dimensions[i-1:i+1] == (1, 1))
                maximum = min(source(i), target(i)) - int(i == k-1 and target(i) <= source(i))
                bounds.append(range(minimum, maximum+1))

            for ranks in product(*bounds):
                if sum(ranks) != 6:
                    continue
                examined += 1
                by_degree = dict(enumerate(ranks))
                kernel = {i: source(i)-by_degree.get(i, 0) for i in range(-1, k+1)}
                cokernel = {i: target(i)-by_degree.get(i, 0) for i in range(-1, k+1)}
                if all(
                    sum(u*cokernel.get(i+w, 0) for i, u in kernel.items())
                    >= int(w == 0) + sum(d*grades.get(i+w+1, 0) for i, d in grades.items())
                    for w in range(-k, k)
                ):
                    surviving += 1
        totals[k] = (examined, surviving)
    assert totals == {3: (46, 0), 4: (79, 0), 5: (19, 0)}
    return totals


def check_singular_skew_factor_border_ranks():
    """Check the border lower bound for rectangular kernel and cokernel blocks."""
    size = 7
    zero = sp.zeros(size)
    rng = Random(45)
    checks = {}
    for evaluation_rank in (5, 6):
        b = sp.diag(sp.eye(evaluation_rank), sp.zeros(size-evaluation_rank))
        x, y = [sp.Matrix(size, size, lambda i, j: rng.randrange(-3, 4))
                for _ in range(2)]
        x[evaluation_rank:, evaluation_rank:] = sp.zeros(size-evaluation_rank)
        y[evaluation_rank:, evaluation_rank:] = sp.zeros(size-evaluation_rank)
        contraction = sp.BlockMatrix([[zero, y, -x], [-y, zero, b], [x, -b, zero]]).as_explicit()
        right = y[:, evaluation_rank:].row_join(-x[:, evaluation_rank:])
        left = (-y[evaluation_rank:, :]).col_join(x[evaluation_rank:, :])
        pivot = list(range(size, size+evaluation_rank)) + list(range(2*size, 2*size+evaluation_rank))
        remain = [i for i in range(3*size) if i not in pivot]
        residual = contraction.extract(remain, remain) - (
            contraction.extract(remain, pivot) * contraction.extract(pivot, pivot).inv()
            * contraction.extract(pivot, remain)
        )
        assert residual[:size, size:] == right
        assert residual[size:, :size] == left
        assert residual[size:, size:].is_zero_matrix
        assert rank(contraction) >= 2*evaluation_rank + rank(right) + rank(left)
        checks[evaluation_rank] = [rank(right), rank(left), rank(contraction)]
    return checks


def check_skew_three_one_right_block():
    """Check contraction ranks on the right minimal blocks of lengths two and three."""
    t0 = sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]])
    t1 = sp.Matrix([[0, 0, -1], [0, 0, 0], [1, 0, 0]])
    zero = sp.zeros(1, 3)
    nonzero = sp.Matrix([[1, 0, 0]])
    ranks = {}
    for index in (2, 3):
        first = sp.eye(index).row_join(sp.zeros(index, 1))
        second = sp.zeros(index, 1).row_join(sp.eye(index))
        with_rank_two = sp.kronecker_product(t0.col_join(zero), first) + sp.kronecker_product(
            t1.col_join(zero), second
        )
        with_rank_three = sp.kronecker_product(t0.col_join(nonzero), first) + sp.kronecker_product(
            t1.col_join(zero), second
        )
        pair = [rank(with_rank_two), rank(with_rank_three)]
        assert pair == [2*index+1, 3*index+1]
        ranks[index] = pair
    return ranks


def check_skew_three_one_connecting_rows():
    """Check the right-block kernel and the induced extension row."""
    a, b, c = sp.symbols("a b c")
    results = {}
    for index in (2, 3, 4):
        x = sp.eye(index).row_join(sp.zeros(index, 1))
        y = sp.zeros(index, 1).row_join(sp.eye(index))
        zero = sp.zeros(index, index+1)
        contraction = sp.BlockMatrix([[zero, y, -x], [-y, zero, zero], [x, zero, zero]]).as_explicit()
        identity = sp.eye(index+2)
        vectors = sp.zeros(index+1, index+2).col_join(identity[:index+1, :]).col_join(identity[1:, :])
        assert (contraction*vectors).is_zero_matrix
        assert rank(vectors) == contraction.cols-rank(contraction) == index+2
        row = zero.row_join(a*x+b*y).row_join(c*y)
        expected = (a*identity[:index, :] + b*identity[1:index+1, :] + c*identity[2:, :])
        assert row*vectors == expected
        left_image = x*y.nullspace()[0]
        right_image = y*x.nullspace()[0]
        assert rank(left_image.row_join(right_image)) == 2
        parameter = sp.Symbol("lambda")
        assert (y - parameter*x)[:, 1:].det() == 1
        assert rank(y.col_join(x)) == index+1
        quotient = sp.eye(index)[:-1, :].row_join(-sp.eye(index)[1:, :])
        assert (quotient*y.col_join(x)).is_zero_matrix
        assert rank(quotient) == index-1
        center_quotient = sp.eye(index)[:-1, :].row_join(sp.eye(index)[1:, :])
        assert (center_quotient*(-y).col_join(x)).is_zero_matrix
        pair = center_quotient*(a*sp.eye(index)).col_join(b*sp.eye(index))
        assert pair[:, :index-1].det() == a**(index-1)
        assert pair.subs(a, 0)[:, 1:].det() == b**(index-1)
        center_column = (a*x+b*y).col_join(c*y)
        center_image = center_quotient*center_column
        assert center_image == (a*sp.eye(index+1)[:-2, :] +
                                b*sp.eye(index+1)[1:-1, :] +
                                c*sp.eye(index+1)[2:, :])
        assert center_image[:, :index-1].det() == a**(index-1)
        assert center_image.subs(a, 0)[:, 1:index].det() == b**(index-1)
        assert center_image.subs({a: 0, b: 0})[:, 2:].det() == c**(index-1)
        results[index] = vectors.cols
    return results


def check_fixed_tensor_symmetric_deformations():
    """Count variations of two arrows with the distinguished arrow fixed."""
    source_basis = sp.eye(4)
    tensors = {
        3: (source_basis[:, 0], source_basis[:, 1], source_basis[:, 2]),
        2: (sp.zeros(4, 1), source_basis[:, 0], source_basis[:, 1]),
    }
    dimensions = {}
    for tensor_rank, (f0, f1, f2) in tensors.items():
        # The five target rows have independent copies of these equations.
        equations = f0.T.row_join(sp.zeros(1, 4)).col_join(
            sp.zeros(1, 4).row_join(f0.T)).col_join(f2.T.row_join(-f1.T))
        dimension = 5*(equations.cols-rank(equations))
        assert dimension == (25 if tensor_rank == 3 else 35)
        dimensions[tensor_rank] = dimension
    return dimensions


def check_index_two_operator_graph():
    """Compare the graph contraction and its projected extension column."""
    inclusion = sp.eye(5)[:, :4] - sp.eye(5)[:, 4]*sp.ones(1, 4)
    p = sp.diag(0, 0, 0, 1, 2)
    q = sp.diag(1, 2, 1, 3, 4)
    b_arrow, x_arrow, y_arrow = -p*inclusion, -q*inclusion, inclusion
    zero = sp.zeros(5, 4)
    first_rows = sp.BlockMatrix([[zero, y_arrow, -x_arrow],
                                 [-y_arrow, zero, b_arrow]]).as_explicit()
    third_row = x_arrow.row_join(-b_arrow).row_join(zero)
    assert rank(first_rows) == 10
    assert p.row_join(q)*first_rows == third_row
    kernel = sp.Matrix.hstack(*b_arrow.nullspace())
    assert kernel.cols == 2
    a, b, c = sp.symbols("a b c")
    projected = (c*y_arrow-q*(a*x_arrow+b*y_arrow))*kernel
    assert (projected-(a*q**2-b*q+c*sp.eye(5))*inclusion*kernel).is_zero_matrix
    assert projected.subs({a: 1, b: 3, c: 2}).is_zero_matrix
    parameter = sp.Symbol("s")
    polynomial = q**2-3*q+2*sp.eye(5)
    for deformed_p in (parameter*p, p+parameter*polynomial):
        deformed_b = -deformed_p*inclusion
        assert (deformed_b*kernel).is_zero_matrix
        deformed_rows = sp.BlockMatrix([[zero, y_arrow, -x_arrow],
                                       [-y_arrow, zero, deformed_b]]).as_explicit()
        deformed_third = x_arrow.row_join(-deformed_b).row_join(zero)
        assert (deformed_p.row_join(q)*deformed_rows-deformed_third).is_zero_matrix
        assert rank(deformed_rows) == 10
    return kernel.cols


def check_jordan_projection_away_from_socle_line():
    """Extend a flag-preserving socle change and project off its chosen line."""
    jordan = sp.zeros(5)
    jordan[0, 1] = jordan[2, 3] = jordan[3, 4] = 1
    change = sp.eye(5)
    change[2, 0] = change[3, 1] = 1
    assert change*jordan == jordan*change
    projection = change*sp.diag(0, 0, 1, 1, 1)*change.inv()
    assert projection*jordan == jordan*projection
    assert projection**2 == projection
    assert (projection*change[:, 0]).is_zero_matrix
    assert projection.trace() == 3
    return rank(projection)


def check_long_jordan_commutator_entry():
    """Check the obstructing entry for all relevant block and flag sizes."""
    cases = ((3, 1), (4, 1), (5, 2))
    checked = 0
    for size, height in cases:
        # Build the Jordan shift on a basis numbered from its bottom.
        jordan = sp.eye(size)[:, :-1].col_insert(0, sp.zeros(size, 1))
        for first_support in range(height, size):
            image = sp.Matrix([*sp.symbols(f"u:{first_support}"),
                               *([0]*(size-first_support))])
            covector = sp.Matrix([[*([0]*first_support),
                                   *sp.symbols(f"l:{size-first_support}")]])
            for degree in range(size-first_support, size):
                commutator = sp.zeros(size)
                for index in range(degree):
                    commutator += (jordan**index)*image*covector*(jordan**(degree-1-index))
                assert commutator[0, height] == 0
                checked += 1
    return checked


def check_repeated_root_centralizer_coefficients():
    """Check the linked coefficients in the two excluded Jordan types."""
    results = {}
    for length in (3, 4):
        jordan = sp.zeros(5)
        for index in range(length-1):
            jordan[index, index+1] = 1
        units = []
        for row in range(5):
            for column in range(5):
                unit = sp.zeros(5)
                unit[row, column] = 1
                units.append((unit*jordan-jordan*unit).reshape(25, 1))
        centralizer = sp.Matrix.hstack(*units).nullspace()
        for vector in centralizer:
            change = vector.reshape(5, 5)
            assert change[:, 0] == change[0, 0]*sp.eye(5)[:, 0]
            height = length-2
            difference = change[:, height]-change[0, 0]*sp.eye(5)[:, height]
            assert difference[height:, :] == sp.zeros(5-height, 1)
        results[length] = len(centralizer)
    return results


def check_three_two_centralizer_determinants():
    """Verify the matched triangular actions on the two induced spaces."""
    jordan = sp.zeros(5)
    jordan[0, 1] = jordan[1, 2] = jordan[3, 4] = 1
    equations = []
    for row in range(5):
        for column in range(5):
            unit = sp.zeros(5)
            unit[row, column] = 1
            equations.append((unit*jordan-jordan*unit).reshape(25, 1))
    centralizer = sp.Matrix.hstack(*equations).nullspace()
    coefficients = sp.symbols(f"s:{len(centralizer)}")
    change = sp.zeros(5)
    for coefficient, vector in zip(coefficients, centralizer):
        change += coefficient*vector.reshape(5, 5)
    on_socle = change.extract([0, 3], [0, 3])
    on_quotient = change.extract([2, 4], [2, 4])
    assert on_socle[1, 0] == on_quotient[0, 1] == 0
    assert on_socle.det() == on_quotient.det()
    return len(centralizer)


def check_rank_three_operator_polynomial():
    """Check both components of the polynomial on the evaluation kernel."""
    a_matrix = sp.Matrix(3, 3, sp.symbols("d:9"))
    psi = sp.Matrix(1, 3, sp.symbols("p:3"))
    a, b, c, alpha, b0 = sp.symbols("a b c alpha b0")
    q = sp.BlockMatrix([[a_matrix, sp.zeros(3, 1), sp.zeros(3, 1)],
                        [sp.zeros(1, 3), sp.Matrix([[alpha]]), sp.zeros(1, 1)],
                        [psi, sp.Matrix([[b0]]), sp.Matrix([[alpha]])]]).as_explicit()
    polynomial = (a*q**2-b*q+c*sp.eye(5))[:, :3]
    upper = a*a_matrix**2-b*a_matrix+c*sp.eye(3)
    lower = psi*(a*a_matrix+(a*alpha-b)*sp.eye(3))
    difference = polynomial-upper.col_join(sp.zeros(1, 3)).col_join(lower)
    assert difference.applyfunc(sp.expand).is_zero_matrix
    return polynomial.cols


def check_rank_three_scalar_invariant():
    """Check invariance of the scalar after the off-diagonal shift."""
    matrix = sp.Matrix(3, 3, sp.symbols("m:9"))
    chi = sp.Matrix(1, 3, sp.symbols("p:3"))
    u = sp.Matrix(3, 1, sp.symbols("u:3"))
    w = sp.Matrix(3, 1, sp.symbols("w:3"))
    b0 = sp.Symbol("b0")
    shifted_u = u-matrix*w
    shifted_b0 = b0-(chi*matrix*w)[0]
    assert sp.expand(shifted_b0-(chi*shifted_u)[0]-b0+(chi*u)[0]) == 0
    return True


def check_index_two_rank_three_initial_petri():
    """Compute the contraction and initial Petri rank for both remaining forms."""
    skew = [
        sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]]),
        sp.Matrix([[0, 0, -1], [0, 0, 0], [1, 0, 0]]),
        sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]]),
    ]
    right_block = [
        sp.eye(2).row_join(sp.zeros(2, 1)),
        sp.zeros(2, 1).row_join(sp.eye(2)),
        sp.zeros(2, 3),
    ]
    results = {}
    for repeated in (False, True):
        if repeated:
            matrix = sp.zeros(4)
            matrix[0, 2] = matrix[1, 3] = 1
            first_row, second_row = sp.eye(4)[0, :], sp.eye(4)[1, :]
        else:
            matrix = sp.diag(0, 0, 1, 1)
            first_row = sp.Matrix([[1, 0, 1, 0]])
            second_row = sp.Matrix([[0, 1, 0, 1]])
        quotient = [
            sp.zeros(4, 4).col_join(first_row),
            matrix.col_join(second_row),
            sp.eye(4).col_join(sp.zeros(1, 4)),
        ]
        off_diagonal = [
            sp.zeros(2, 4),
            (first_row*matrix).col_join(sp.zeros(1, 4)),
            sp.zeros(2, 4),
        ]
        beta = [
            block.row_join(extension).col_join(sp.zeros(5, 3).row_join(arrow))
            for block, extension, arrow in zip(right_block, off_diagonal, quotient)
        ]
        columns = [sp.zeros(3, 1), sp.Matrix([0, 1, 0]),
                   sp.Matrix([0, 0 if repeated else -1, 0])]
        first_net = [
            arrow.row_join(column).col_join(sp.Matrix([[0, 0, 0, int(index == 0)]]))
            for index, (arrow, column) in enumerate(zip(skew, columns))
        ]
        contraction = sum(
            (sp.kronecker_product(a, b) for a, b in zip(first_net, beta)), sp.zeros(28))
        assert rank(contraction) == 20
        kernel = sp.Matrix.hstack(*contraction.nullspace())
        cokernel = sp.Matrix.hstack(*contraction.T.nullspace()).T
        petri_columns = []
        for arrow in beta:
            for row in range(4):
                for column in range(4):
                    unit = sp.zeros(4)
                    unit[row, column] = 1
                    petri_columns.append((cokernel*sp.kronecker_product(unit, arrow)*kernel).reshape(64, 1))
        petri_rank = rank(sp.Matrix.hstack(*petri_columns))
        assert petri_rank == 8
        results["repeated" if repeated else "distinct"] = petri_rank
    return results


def check_index_three_quotient_graph_equations():
    """Expand the top and bottom conditions of the quotient graph."""
    rho, sigma, a, b, c = sp.symbols("rho sigma a b c")
    matrix = sp.Matrix([[rho, sigma, 0], list(sp.symbols("u:3")),
                        list(sp.symbols("v:3"))])
    row = sp.Matrix([[0, 1, 0]])
    x_arrow = matrix.col_join(row)
    y_arrow = sp.eye(3).col_join(sp.zeros(1, 3))
    q = (-x_arrow).row_join(sp.Matrix([0, 0, 0, -rho]))
    residual = (c*y_arrow-q*(a*x_arrow+b*y_arrow))[:, 1:]
    top = a*matrix**2+b*matrix+c*sp.eye(3)
    bottom = a*row*matrix+(b+a*rho)*row
    difference = residual-top.col_join(bottom)[:, 1:]
    assert difference.applyfunc(sp.expand).is_zero_matrix
    return residual.cols


def check_index_three_two_row_obstructions():
    """Check the two coordinates of the extension obstruction."""
    index = 3
    u = sp.Matrix(sp.symbols("u:3"))
    lam, mu, a = sp.symbols("lambda mu a")
    quotient = sp.eye(index)[:-1, :].row_join(-sp.eye(index)[1:, :])
    assert quotient*sp.zeros(3, 1).col_join(a*sp.eye(3)[:, 2]) == sp.Matrix([0, -a])
    assert quotient*(mu*u).col_join(lam*u) == sp.Matrix([
        mu*u[0]-lam*u[1], mu*u[1]-lam*u[2]])
    return quotient.rows


def check_rank_six_five_dimensional_residual():
    """Compare the contraction rank with the residual after sixteen pivots."""
    base = sp.eye(6)
    x, y = base[:, 0], base[:, 1]
    xi, eta = base[2, :], base[3, :]
    kernel = base.extract(range(6), [0, 1, 4, 5])
    quotient = base[2:, :]
    b_arrow = sp.diag(base, 0)
    zero7 = sp.zeros(7)
    generator = Random(132)
    pairs = [(sp.zeros(6), sp.zeros(6))]
    for _ in range(3):
        pairs.append(tuple(sp.Matrix(6, 6, [generator.randint(-2, 2) for _ in range(36)])
                           for _ in range(2)))
    ranks = []
    for x_matrix, y_matrix in pairs:
        x_arrow = x_matrix.row_join(x).col_join(xi.row_join(sp.zeros(1)))
        y_arrow = y_matrix.row_join(y).col_join(eta.row_join(sp.zeros(1)))
        contraction = sp.BlockMatrix([[zero7, y_arrow, -x_arrow],
                                       [-y_arrow, zero7, b_arrow],
                                       [x_arrow, -b_arrow, zero7]]).as_explicit()
        residual = sp.BlockMatrix([
            [quotient*(y_matrix*x_matrix-x_matrix*y_matrix)*kernel,
             quotient*(y_matrix*x-x_matrix*y)],
            [(eta*x_matrix-xi*y_matrix)*kernel, eta*x-xi*y],
        ]).as_explicit()
        contraction_rank = rank(contraction)
        assert contraction_rank == 16+rank(residual)
        ranks.append(contraction_rank)
    return ranks


def check_linear_kernel_skew_subquotient_ranks():
    """Verify the contraction ranks of the skew net and its projections."""
    skew = [
        sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]]),
        sp.Matrix([[0, 0, -1], [0, 0, 0], [1, 0, 0]]),
        sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]]),
    ]
    variants = [skew, [arrow[:2, :] for arrow in skew],
                [arrow[:, :2] for arrow in skew]]
    ranks = []
    for net in variants:
        contraction = sum(
            (sp.kronecker_product(left, right) for left, right in zip(skew, net)),
            sp.zeros(3*net[0].rows, 3*net[0].cols))
        ranks.append(rank(contraction))
    assert ranks == [9, 6, 6]
    return ranks


def check_linear_kernel_rank_one_evaluation_row():
    """Check the first extension row on the projected skew contraction."""
    b_arrow = sp.Matrix([[0, 0, 0], [0, 0, 1]])
    x_arrow = sp.Matrix([[0, 0, -1], [0, 0, 0]])
    y_arrow = sp.Matrix([[0, 1, 0], [-1, 0, 0]])
    zero = sp.zeros(2, 3)
    contraction = sp.BlockMatrix([[zero, y_arrow, -x_arrow],
                                   [-y_arrow, zero, b_arrow],
                                   [x_arrow, -b_arrow, zero]]).as_explicit()
    t, u, v, a, b, c = sp.symbols("t u v a b c")
    source = sp.Matrix([t, 0, 0, 0, t, 0, u, v, -t])
    assert (contraction*source).is_zero_matrix
    assert rank(contraction) == 6
    projected_row = ((a*x_arrow+b*y_arrow)*source[3:6, :]
                     + c*y_arrow*source[6:9, :])[0]
    assert projected_row == b*t+c*v
    return [rank(b_arrow), rank(contraction)]


def check_both_linear_middle_polynomial():
    """Compare both extension directions on the two-dimensional middle net."""
    operator = sp.Matrix(2, 2, sp.symbols("m:4"))
    source = sp.Matrix(sp.symbols("z:2"))
    a, b, c = sp.symbols("a b c")
    identity = sp.eye(2)
    first_row = (a*identity+b*operator)*source+c*operator*(operator*source)
    second_component = (a*identity+b*operator)*source
    third_component = c*operator*source
    obstruction = second_component+operator*third_component
    target = (a*identity+b*operator+c*operator**2)*source
    assert (first_row-target).applyfunc(sp.expand).is_zero_matrix
    assert (obstruction-target).applyfunc(sp.expand).is_zero_matrix
    return target.rows


def check_both_linear_mixed_outer_obstruction():
    """Check the deficient outer quotient at the distinguished point."""
    b_arrow = sp.Matrix([[0, 0], [0, 0], [0, 1]])
    x_arrow = sp.Matrix([[0, 0], [0, 0], [-1, 0]])
    y_arrow = sp.Matrix([[0, -1], [1, 0], [0, 0]])
    zero = sp.zeros(3, 2)
    contraction = sp.BlockMatrix([[zero, y_arrow, -x_arrow],
                                   [-y_arrow, zero, b_arrow],
                                   [x_arrow, -b_arrow, zero]]).as_explicit()
    assert rank(contraction) == 6
    a, b, c = sp.symbols("a b c")
    source = sp.Matrix([-b, 0, 0, 0, 0, -a])
    target = sp.Matrix([0, 0, 0, 0, b, -a, 0, c, 0])
    assert target-contraction*source == sp.Matrix([0, 0, 0, 0, 0, 0, 0, c, -b])
    assert rank(contraction[:6, :]) == 6
    return rank(contraction)


def check_both_linear_middle_evaluation_pivots():
    """Check the evaluation residual and the split condition at a full middle arrow."""
    f0, f1, g0, g1, h = sp.symbols("f0 f1 g0 g1 h")
    matrix = sp.Matrix([[1, 0, g0], [0, 0, g1], [f0, f1, h]])
    reduced = matrix[1:, 1:] - matrix[1:, :1]*matrix[:1, 1:]
    assert reduced == sp.Matrix([[0, g1], [f1, h-f0*g0]])
    assert reduced.det() == -f1*g1
    a = sp.Matrix(2, 2, sp.symbols("a:4"))
    x0 = sp.Matrix(sp.symbols("x:2"))
    x1 = a*x0
    shift = -x0
    assert (x0+shift).is_zero_matrix
    assert (x1+a*shift).is_zero_matrix
    return reduced.rows


def check_both_linear_final_extension_obstruction():
    """Check the gauge image and the projected obstruction in both B types."""
    alpha, tau = sp.symbols("alpha tau", nonzero=True)
    cases = (
        (sp.diag(1, 0), sp.diag(tau, alpha), 1, 0),
        (sp.Matrix([[0, 1], [0, 0]]),
         sp.Matrix([[alpha, tau], [0, alpha]]), 0, 1),
    )
    for b_arrow, x_arrow, kernel_index, quotient_index in cases:
        basis = sp.eye(2)
        kernel = basis[:, kernel_index]
        gauge = (x_arrow*kernel).col_join(sp.zeros(2, 1)).row_join(
            b_arrow.col_join(x_arrow))
        obstruction = (-x_arrow).row_join(b_arrow)[quotient_index, :]
        assert rank(gauge) == 3
        assert rank(obstruction) == 1
        assert (obstruction*gauge).is_zero_matrix
    return len(cases)


def check_quadratic_kernel_pairing():
    """Check coefficient ranks for the two evaluation orbits of an alternating h."""
    q = sp.symbols("q:3")
    r = sp.symbols("r:3")
    basis = [(2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1)]
    h = q[0]*r[1] - q[1]*r[0]
    coefficients = []
    for a, b in ((1, 2), (2, 0), (0, 1)):
        pairing = sp.Poly(h*(q[a]*r[b] - q[b]*r[a]), *q, *r)
        coefficients.append(sp.Matrix(
            5, 5, lambda i, j: pairing.coeff_monomial(basis[i] + basis[j])))
    ranks = tuple(rank(matrix) for matrix in coefficients)
    assert ranks == (4, 4, 3)
    assert rank(sp.Matrix.vstack(*coefficients)) == 5
    assert rank(sp.Matrix.hstack(*coefficients)) == 5
    zero = sp.zeros(5)

    a, b, c = coefficients
    contraction = sp.BlockMatrix(
        [[zero, -c, b], [c, zero, -a], [-b, a, zero]]).as_explicit()
    kernel = sp.eye(15)[:, 2] + sp.eye(15)[:, 9]
    assert rank(contraction) == 14
    assert (contraction*kernel).is_zero_matrix

    s0, s1, s2 = sp.zeros(1, 5), -sp.eye(5)[2, :], sp.eye(5)[1, :]
    zero_row = sp.zeros(1, 5)
    extra = sp.BlockMatrix([[zero_row, -s2, s1], [s2, zero_row, -s0],
                            [-s1, s0, zero_row]]).as_explicit()
    assert extra*kernel == sp.Matrix([0, 0, 1])
    column_coefficients = sp.Matrix.vstack(*coefficients)
    extra_coefficients = sp.Matrix.vstack(s0.T, s1.T, s2.T)
    assert rank(column_coefficients.row_join(extra_coefficients)) == 6
    return (*ranks, rank(contraction), rank(contraction.col_join(extra)))


def check_mixed_quadratic_connection():
    """Verify the quotient lift and central residual in the transverse chart."""
    d, e, r, s = sp.symbols("d e r s")
    b = sp.Matrix([[0, 0], [0, 0], [0, 1]])
    x = sp.eye(3)[:, :2]
    y = sp.Matrix([[0, d], [1, e], [r, s]])
    w, v0 = sp.eye(2)[:, 0], sp.eye(2)[:, 1]
    v1 = sp.Matrix([s, -r])
    v2 = sp.Matrix([-d*r, s-e*r])
    assert (y*v1-x*v2).is_zero_matrix
    assert (-y*v0+b*v2+d*x*w+e*y*w).is_zero_matrix
    assert (x*v0-b*v1-y*w).is_zero_matrix
    p = sp.Matrix(2, 2, sp.symbols("p:4"))
    q = sp.Matrix(2, 2, sp.symbols("q:4"))
    beta, gamma, alpha = sp.symbols("beta gamma alpha")
    b_m = sp.Matrix([[0, beta], [0, gamma]])
    a_m = alpha*sp.eye(2) + b_m
    first, third = p*v2-q*v1, q*w-p*v0
    second = -d*p*w-e*q*w+q*v0
    u0, u2 = third, -first
    remaining = second - (-a_m*u0+b_m*u2)
    expected = b_m*(p*v2-q*v1)-d*p*w-e*q*w+q*v0+a_m*(q*w-p*v0)
    assert (remaining-expected).applyfunc(sp.expand).is_zero_matrix
    identity = sp.eye(2)
    coefficients = (-d*(identity+r*b_m), (s-e*r)*b_m-a_m,
                    a_m-e*identity-s*b_m, identity+r*b_m)
    columns = (p[:, 0], p[:, 1], q[:, 0], q[:, 1])
    expanded = sum((matrix*column for matrix, column in zip(coefficients, columns)),
                   sp.zeros(2, 1))
    assert (expanded-expected).applyfunc(sp.expand).is_zero_matrix
    return len(v0)


def check_dependent_quadratic_connection():
    """Verify the dependent quotient lift and its constant-rank deformation."""
    d, e, r, s, tau, tau0 = sp.symbols("d e r s tau tau0")
    b = sp.Matrix([[0, 0], [0, 0], [0, 1]])
    x = sp.eye(3)[:, :2]
    y = sp.Matrix([[0, d], [0, e], [r, s]])
    w = sp.eye(2)[:, 0]
    v1, v2 = sp.Matrix([s, -r]), sp.Matrix([-d*r, -e*r])
    assert (y*v1-x*v2).is_zero_matrix
    assert (b*v2+e*y*w).is_zero_matrix
    assert (-b*v1-y*w).is_zero_matrix
    b_m = sp.Matrix([[0, sp.Symbol("beta")], [0, sp.Symbol("gamma")]])
    p0, p1, q0, q1 = (sp.Matrix(sp.symbols(f"{name}:2"))
                       for name in ("p0_", "p1_", "q0_", "q1_"))
    value = b_m*(-d*r*p0-e*r*p1+(tau-s)*q0+r*q1)
    moved = value.subs(dict(zip(q1, q1-(tau-tau0)*q0/r)), simultaneous=True)
    assert (moved-value.subs(tau, tau0)).applyfunc(sp.expand).is_zero_matrix
    return rank(value.jacobian([*p0, *p1, *q0, *q1]))


def check_invertible_quadratic_middle():
    """Check the image/kernel dimension identity on both commuting forms."""
    zero = sp.zeros(2)
    nilpotent = sp.Matrix([[0, 1], [0, 0]])
    cases = (
        (sp.eye(2), zero),
        (sp.diag(1, 0), sp.diag(0, 1)),
        (sp.diag(1, 0), 2*sp.diag(1, 0)),
        (nilpotent, 2*nilpotent),
        (zero, zero),
    )
    kernels = []
    for d, c in cases:
        assert d*c == c*d
        kernel_dim = 2-rank(d.col_join(c))
        image_rank = rank(d.row_join(c))
        assert image_rank == 2-kernel_dim
        assert (2+kernel_dim)-image_rank == 2*kernel_dim
        kernels.append(kernel_dim)
    return kernels


def check_quadratic_hyperplane_quotients():
    """Check the three row nets and the square factors of the rank-one quotients."""
    x, y, z, k = sp.symbols("x y z k")
    linear = (x, y, z)
    quadrics = (
        (x*x, x*y, x*z, y*y, y*z),
        (x*x, y*y, x*z, y*z, z*z),
        (x*x-y*y, y*y-z*z, x*y, x*z, y*z),
    )
    rows = (
        [[-y,x,0,0,0], [-z,0,x,0,0], [0,-z,y,0,0],
         [0,-y,0,x,0], [0,-z,0,0,x], [0,0,0,-z,y]],
        [[-z,0,x,0,0], [0,0,-y,x,0], [0,-z,0,y,0],
         [0,0,-z,0,x], [0,0,0,-z,y]],
        [[0,0,-z,y,0], [0,x,-y,z,0], [0,0,-z,0,x],
         [z,0,0,-x,y], [y,y,-x,0,z]],
    )
    kernels = (
        [(-sp.eye(6)[3,:], sp.eye(6)[0,:], sp.zeros(1,6)),
         (sp.eye(6)[2,:]-2*sp.eye(6)[4,:], sp.eye(6)[1,:], sp.eye(6)[0,:]),
         (-sp.eye(6)[5,:], 2*sp.eye(6)[2,:]-sp.eye(6)[4,:], sp.eye(6)[3,:])],
        [(-sp.eye(5)[3,:], sp.zeros(1,5), sp.eye(5)[0,:]),
         (sp.zeros(1,5), -sp.eye(5)[4,:], sp.eye(5)[2,:])],
        [],
    )
    ranks = []
    for data, forms, dual in zip(rows, quadrics, kernels):
        net = sp.Matrix(data)
        assert (net*sp.Matrix(forms)).applyfunc(sp.expand).is_zero_matrix
        a, b, c = (net.diff(t) for t in linear)
        assert rank(sp.Matrix.hstack(a,b,c)) == net.rows
        zero = sp.zeros(*net.shape)
        contraction = sp.BlockMatrix(
            [[zero,-c,b], [c,zero,-a], [-b,a,zero]]).as_explicit()
        contraction_rank = rank(contraction)
        assert contraction.rows-contraction_rank == len(dual)
        if dual:
            witnesses = sp.Matrix.vstack(*(sp.Matrix.hstack(*v) for v in dual))
            assert rank(witnesses) == len(dual)
            assert (witnesses*contraction).is_zero_matrix
        ranks.append(contraction_rank)
    assert ranks == [15, 13, 15]

    r = sp.Matrix(rows[0])
    quotients = (
        (sp.Matrix.vstack(r[0,:], r[3,:], 2*r[2,:]-r[4,:]-k*r[1,:],
                          r[5,:]+k*r[2,:]-2*k*r[4,:]), -2*(y-k*x)**2),
        (sp.Matrix.vstack(r[0,:], r[3,:], r[1,:], r[2,:]-2*r[4,:]), 2*x*x),
    )
    for quotient, factor in quotients:
        cofactors = sp.Matrix([
            (-1)**i*quotient[:, [j for j in range(5) if j != i]].det()
            for i in range(5)])
        assert (cofactors-factor*sp.Matrix(quadrics[0])).applyfunc(sp.expand).is_zero_matrix
    return ranks


def check_three_five_quotient_first_row():
    """Check the first row on the quotient contraction kernel in the three charts."""
    x, y, z, k, t, a, b, c = sp.symbols("x y z k t a b c")
    cases = (
        (sp.Matrix([[-z,0,x,0,0], [0,-z,0,y,0],
                    [0,0,-z,0,x], [0,0,0,-z,y]]),
         ((1,t,0), (0,1,0), (0,0,1)),
         [[0,0,-1,0, 0,0,0,0, 1,0,0,0], [0,0,0,-t, 0,0,0,-1, 0,1,0,0]],
         [[1,0,0,0,0], [0,1,0,0,0]], -c*sp.eye(2)),
        (sp.Matrix([[-y,x,0,0,0], [0,-y,0,x,0],
                    [k*z,-z,-k*x+2*y,0,-x], [0,k*z,k*y,-z,-2*k*x+y]]),
         ((1,k,t), (0,1,0), (0,0,1)),
         [[k,-1,0,0, 1,0,0,0, 0,0,0,0], [-k*t,t,k,-1, 0,0,1,0, -k,1,0,0]],
         [[1,k,0,k*k,0], [0,0,1,0,k]], sp.diag(-a,2*a)),
        (sp.Matrix([[-y,x,0,0,0], [0,-y,0,x,0],
                    [-z,0,x,0,0], [0,z,y,0,-2*x]]),
         ((0,1,t), (1,0,0), (0,0,1)),
         [[-1,0,0,0, 0,1,0,0, 0,0,0,0], [t,0,1,0, 0,0,0,1, 1,0,0,0]],
         [[0,0,0,1,0], [0,0,0,0,1]], sp.diag(a,-2*a)),
    )
    p = sp.Matrix(2, 4, sp.symbols("p:8"))
    q = sp.Matrix(2, 4, sp.symbols("q:8"))
    h0, h1, h2 = (sp.Matrix(1, 2, sp.symbols(f"h{i}_:2")) for i in range(3))
    xi = sp.Matrix([[1, 0]])
    for case_index, (dual, directions, kernel_rows, cokernel_rows, expected) in enumerate(cases):
        arrow_p, arrow_x, arrow_y = (
            dual.T.subs(dict(zip((x,y,z), direction)), simultaneous=True)
            for direction in directions)
        kernel = sp.Matrix(kernel_rows).T
        cokernel = sp.Matrix(cokernel_rows)
        zero = sp.zeros(5, 4)
        contraction = sp.BlockMatrix(
            [[zero,arrow_y,-arrow_x], [-arrow_y,zero,arrow_p],
             [arrow_x,-arrow_p,zero]]).as_explicit()
        assert (contraction*kernel).applyfunc(sp.expand).is_zero_matrix
        assert (cokernel*arrow_p).applyfunc(sp.expand).is_zero_matrix
        row = (a*arrow_x+b*arrow_y)*kernel[4:8,:] + c*arrow_y*kernel[8:12,:]
        assert (cokernel*row-expected).applyfunc(sp.expand).is_zero_matrix
        v0, v1, v2 = kernel[:4,:], kernel[4:8,:], kernel[8:12,:]
        obstacle = (a*xi*p*v1+h0*p*v2-h2*p*v0
                    +(b*xi-h0)*q*v1+c*xi*q*v2+h1*q*v0)
        parameters = [*h0, *h1, *h2, b, c]
        if case_index == 0:
            obstacle = obstacle[:, :1].subs(c, 0)
            parameters = [*h0, *h1, *h2]
        else:
            obstacle = obstacle.subs(a, 0)
        coefficients = sp.Matrix(list(obstacle)).jacobian([*p, *q])
        equations = sp.Matrix(list(coefficients)).jacobian(parameters)
        assert rank(equations) == len(parameters)
        if case_index == 1:
            assert rank(equations.subs(k, 0)) == len(parameters)
    return len(cases)


def check_four_span_quadratic_nets():
    """Verify all linear syzygy nets and the two rank-eight quotient charts."""
    x, y, z, ell, m = sp.symbols("x y z ell m")
    linear = (x, y, z)
    cases = (
        ((x*y, x*z, y*y, y*z),
         [[-z,y,0,0], [-y,0,x,0], [-z,0,0,x], [0,0,-z,y]], 11),
        ((x*x, x*y, x*z, y*y),
         [[-y,x,0,0], [-z,0,x,0], [0,-z,y,0], [0,-y,0,x]], 11),
        ((x*x-y*y, x*y, x*z, y*z),
         [[0,-z,y,0], [0,-z,0,x], [z,0,-x,y]], 9),
        ((x*x-y*z, x*y, x*z, y*y),
         [[0,-z,y,0], [0,-y,0,x], [y,-x,0,z]], 9),
    )
    contractions = []
    for forms, rows, expected_rank in cases:
        net = sp.Matrix(rows)
        assert (net*sp.Matrix(forms)).applyfunc(sp.expand).is_zero_matrix
        a, b, c = (net.diff(t) for t in linear)
        assert rank(sp.Matrix.hstack(a,b,c)) == net.rows
        products = [sp.Poly(t*f, *linear) for f in forms for t in linear]
        cubics = [(i,j,3-i-j) for i in range(4) for j in range(4-i)]
        multiplication = sp.Matrix([[p.coeff_monomial(mon) for p in products]
                                    for mon in cubics])
        assert rank(multiplication) == 12-net.rows
        zero = sp.zeros(*net.shape)
        contraction = sp.BlockMatrix(
            [[zero,-c,b], [c,zero,-a], [-b,a,zero]]).as_explicit()
        assert rank(contraction) == expected_rank
        contractions.append(contraction)
    dual_rows = ([0,0,0,-1, 2,0,-1,0, 0,1,0,0],
                 [0,0,0,-1, 1,0,0,0, 0,0,0,0])
    for contraction, dual_row in zip(contractions, dual_rows):
        assert (sp.Matrix([dual_row])*contraction).is_zero_matrix

    quotients = (
        (sp.Matrix([[-y,0,x,0], [0,0,-z,y], [-z,2*y,0,-x]]), 2*y),
        (sp.Matrix([[-y,x,0,0], [0,-y,0,x], [-ell*z,-m*z,ell*x+m*y,0]]),
         -(ell*x+m*y)),
    )
    for (quotient, factor), (forms, _, _) in zip(quotients, cases):
        cofactors = sp.Matrix([
            (-1)**i*quotient[:, [j for j in range(4) if j != i]].det()
            for i in range(4)])
        assert (cofactors-factor*sp.Matrix(forms)).applyfunc(sp.expand).is_zero_matrix
    return [case[-1] for case in cases]


def check_four_four_tangent_first_row():
    """Check the first row at the rank-one evaluation of a tangent net."""
    x, y, z, m, a, b, c = sp.symbols("x y z m a b c")
    cases = (
        (1, m,
         [[0,0,0,0, 0,0,0,1, 0,0,0,0], [0,0,1,0, -1,0,0,0, -2*m,1,0,0],
          [0,0,0,0, 0,0,1,0, 0,0,m,0], [0,0,m,0, 0,-1,0,0, -m*m,0,0,1]],
         [[0,a], [b+2*c*m,-c], [0,0], [-a+c*m*m,b]]),
        (0, 1,
         [[0,0,0,0, 0,0,0,1, 0,0,0,0], [0,0,0,0, 0,0,0,0, 1,0,0,0],
          [0,0,-1,0, -1,0,0,0, 0,1,0,0], [0,0,0,0, 0,0,0,0, 0,0,1,0]],
         [[0,a], [-c,0], [b,-c], [0,0]]),
    )
    for ell, slope, basis, expected in cases:
        net = sp.Matrix([[-y,x,0,0], [0,-y,0,x],
                         [-ell*z,-slope*z,ell*x+slope*y,0]])
        p, first, second = (net.diff(t) for t in (z,x,y))
        zero = sp.zeros(3,4)
        contraction = sp.BlockMatrix(
            [[zero,second,-first], [-second,zero,p], [first,-p,zero]]).as_explicit()
        kernel = sp.Matrix(basis).T
        assert (contraction*kernel).applyfunc(sp.expand).is_zero_matrix
        row = (a*first+b*second)*kernel[4:8,:]+c*second*kernel[8:12,:]
        assert (row[:2,:].T-sp.Matrix(expected)).applyfunc(sp.expand).is_zero_matrix
    return len(cases)


def check_four_four_mixed_obstruction():
    """Check the dual rows and the residual on third-coordinate extensions."""
    x, y, z, m = sp.symbols("x y z m")
    e1, e2, e3 = (sp.eye(3)[i,:] for i in range(3))
    zero_row = sp.zeros(1,3)
    cases = (
        (1,m,0,-m,1,e1+m*e2,zero_row,e3,m*e3),
        (1,m,m*m,-2*m,1,e1,-m*e1,e3,m*e3),
        (0,1,1,0,0,e1,zero_row,zero_row,e3),
        (0,1,0,1,0,e2,zero_row,zero_row,-e3),
    )
    for ell,slope,a,b,c,xi,h0,h1,h2 in cases:
        net = sp.Matrix([[-y,x,0,0], [0,-y,0,x],
                         [-ell*z,-slope*z,ell*x+slope*y,0]])
        p, first, second = (net.diff(t) for t in (z,x,y))
        zero = sp.zeros(3,4)
        contraction = sp.BlockMatrix(
            [[zero,second,-first], [-second,zero,p], [first,-p,zero]]).as_explicit()
        phi = sp.Matrix.hstack(zero_row,-e2,e1)
        assert (phi*contraction).is_zero_matrix
        h = sp.Matrix.hstack(h0,h1,h2)
        row = sp.Matrix.hstack(sp.zeros(1,4),xi*(a*first+b*second),c*xi*second)
        assert (h*contraction-row).applyfunc(sp.expand).is_zero_matrix
        assert (xi*p).is_zero_matrix
        assert h0[2] == 0
        assert h1[2] == 1 or h2[2] in (1,-1)
    return len(cases)


def check_four_four_double_rank_two():
    """Check the first extension restrictions for all rank-two evaluation charts."""
    x, y, z, m, t, a, b, c = sp.symbols("x y z m t a b c")
    reduced = sp.Matrix([[-y,0,x,0], [0,0,-z,y], [-z,2*y,0,-x]])
    tangent = sp.Matrix([[-y,x,0,0], [0,-y,0,x], [-z,-m*z,x+m*y,0]])
    tangent_infinity = sp.Matrix([[-y,x,0,0], [0,-y,0,x], [0,-z,y,0]])
    cases = (
        (reduced, ((1,0,t), (0,0,1), (0,1,0)), False),
        (reduced, ((0,0,1), (1,0,0), (0,1,0)), False),
        (tangent, ((-m,1,t), (0,0,1), (1,0,0)), True),
        (tangent_infinity, ((1,0,t), (0,0,1), (0,1,0)), True),
    )
    u_rows = (
        ([t,1,0], [t,-1,0,1,0,0,0,0,1], [0,0,0,0,0,0,1,0,0]),
        ([1,0,0], [1,0,0,0,-1,0,0,0,1], [0,0,0,0,0,0,0,1,0]),
        ([-t,0,1], [-1,-m,0,0,0,0,0,1,0], [0,0,0,0,0,0,-1,0,0]),
        ([t,0,1], [0,-1,0,0,0,0,1,0,0], [0,0,0,0,0,0,1,0,0]),
    )
    for (net, directions, is_tangent), (xi_data, phi_data, h_data) in zip(cases,u_rows):
        for transposed in (False, True):
            arrows = net.T if transposed else net
            p, first, second = (
                arrows.subs(dict(zip((x,y,z), direction)), simultaneous=True)
                for direction in directions)
            zero = sp.zeros(*arrows.shape)
            contraction = sp.BlockMatrix(
                [[zero,second,-first], [-second,zero,p], [first,-p,zero]]).as_explicit()
            if not transposed:
                xi, phi, h = (sp.Matrix([row]) for row in (xi_data,phi_data,h_data))
                assert (xi*p).is_zero_matrix
                assert (phi*contraction).is_zero_matrix
                wanted_row = sp.Matrix.hstack(sp.zeros(1,4),xi*first,sp.zeros(1,4))
                assert (h*contraction-wanted_row).is_zero_matrix
            for specialization in ({}, {t:0}, {m:0}, {t:0,m:0}):
                kernel = sp.Matrix.hstack(*contraction.subs(specialization).nullspace())
                dual = sp.Matrix.vstack(*(v.T for v in p.subs(specialization).T.nullspace()))
                n = arrows.cols
                row = ((a*first+b*second).subs(specialization)*kernel[n:2*n,:]
                       +c*second.subs(specialization)*kernel[2*n:,:])
                coefficients = sp.Matrix(list(dual*row)).jacobian([a,b,c])
                wanted = sp.diag(0,0,1) if transposed and is_tangent else sp.diag(0,1,1)
                assert coefficients.nullspace() == wanted.nullspace()
                if transposed:
                    tensor = kernel.T.reshape(3,3)
                    assert rank(tensor) == (2 if is_tangent else 3)
                    if is_tangent:
                        assert tensor[1,:].is_zero_matrix
    return len(cases)


def check_three_span_fixed_first_row():
    """Verify the trace and determinant description of the fixed first row."""
    u, d, v, e, r, s = sp.symbols("u d v e r s")
    j = sp.Matrix([[u,d],[v,e]])
    b = sp.Matrix([[0,0,0],[0,0,1]])
    x = sp.eye(3)[:2,:]
    y = sp.Matrix([[u,v,r],[d,e,s]])
    zero = sp.zeros(2,3)
    contraction = sp.BlockMatrix([[zero,y,-x],[-y,zero,b],[x,-b,zero]]).as_explicit()
    xi = sp.Matrix([[1,0]])
    h0 = (-j[:,0]).T
    h1 = sp.Matrix([[-s,r]])
    h2 = (j*h1.T).T
    expected = sp.Matrix.hstack(sp.zeros(1,3),
                               xi*(j.det()*x-j.trace()*y), xi*y)
    actual = sp.Matrix.hstack(h0,h1,h2)*contraction
    assert (actual-expected).applyfunc(sp.expand).is_zero_matrix
    return 2


def check_three_four_middle_extension():
    """Check the gauge image and the first-row functional on the middle extension."""
    u, d, v, e, r, s = sp.symbols("u d v e r s")
    j = sp.Matrix([[u,d],[v,e]])
    xi = sp.Matrix([[1,0]])
    a, b = j.det(), -j.trace()
    h0 = -j[:,0].T
    eta = b*xi-h0
    assert eta == sp.Matrix([[-e,v]])
    assert (eta*j.T).applyfunc(sp.expand) == sp.Matrix([[-a,0]])
    k = sp.Matrix(sp.symbols("k:2"))
    gauge_y = sp.Matrix([[u,v,0],[d,e,0]])*k.col_join(sp.zeros(1,1))
    assert gauge_y == j.T*k
    q = sp.Matrix(sp.symbols("q:2"))
    h = sp.Matrix.hstack(h0,sp.Matrix([[-s,r]]),(j*sp.Matrix([-s,r])).T)
    actual = b*xi*q-h*q.col_join(sp.zeros(4,1))
    assert (actual-eta*q).applyfunc(sp.expand).is_zero_matrix
    return eta.cols


def check_three_four_final_deformation():
    """Check the partial-net invariant and the coefficient used for compensation."""
    b, d, r, s, sigma, tau, nu = sp.symbols("b d r s sigma tau nu")
    basis = sp.Matrix([[sigma,tau],[0,nu]])
    j = sp.Matrix([[-b,d],[0,0]])
    normal = (basis*j*basis.inv()).applyfunc(sp.cancel)
    bottom = (nu*sp.Matrix([[r,s]])*basis.inv()).applyfunc(sp.cancel)
    assert sp.cancel(normal[0,1]*bottom[0]+b*bottom[1]-d*r-b*s) == 0
    v0 = sp.Matrix(sp.symbols("v0_:3"))
    v2 = sp.Matrix(sp.symbols("v2_:3"))
    q = sp.Matrix(2,3,sp.symbols("q:6"))
    xi = sp.Matrix([[1,0]])
    h1 = sp.Matrix([[-s,r]])
    coefficients = (xi*q*v2+h1*q*v0).jacobian(list(q))
    expected = sp.Matrix.hstack((v2-s*v0).T,(r*v0).T)
    assert (coefficients-expected).is_zero_matrix
    return len(list(q))


def check_linear_side_deformation():
    """Check the first-row factorization and compensation at a linear kernel."""
    d, r = sp.symbols("d r")
    b = sp.Matrix([[0,0,0],[0,0,1]])
    x = sp.eye(3)[:2,:]
    y = sp.Matrix([[0,0,r],[d,0,0]])
    zero = sp.zeros(2,3)
    contraction = sp.BlockMatrix([[zero,y,-x],[-y,zero,b],[x,-b,zero]]).as_explicit()
    xi, second = sp.eye(2)[0,:], sp.eye(2)[1,:]
    h = sp.Matrix.hstack(sp.zeros(1,2),r*second,d*r*xi)
    row = sp.Matrix.hstack(sp.zeros(1,6),xi*y)
    assert h*contraction == row

    p = sp.Matrix(2,4,sp.symbols("p:8"))
    q = sp.Matrix(2,4,sp.symbols("q:8"))
    v0 = sp.Matrix(sp.symbols("v0_:4"))
    v2 = sp.Matrix(sp.symbols("v2_:4"))
    moved = q + d*second.T*xi*p
    residual = xi*moved*v2+r*second*moved*v0-d*r*xi*p*v0
    assert (residual-xi*q*v2-r*second*q*v0).applyfunc(sp.expand).is_zero_matrix
    return len(v0)


def check_two_three_pairing_jordan_types():
    """Check the contraction certificates for the three non-rank-one types."""
    q = sp.Matrix(sp.symbols("q:3"))
    r = sp.Matrix(sp.symbols("r:3"))
    t = sp.Symbol("t")
    cubic = [(i,j,3-i-j) for i in range(4) for j in range(4-i)]
    quadratic = [(i,j,2-i-j) for i in range(3) for j in range(3-i)]
    operators = (
        sp.diag(0,1,t),
        sp.Matrix([[0,1,0],[0,0,0],[0,0,1]]),
        sp.Matrix([[0,1,0],[0,0,1],[0,0,0]]),
    )
    rows = [1,2,4,5,6,7,8,12,14,15,16,17,18,21,24,25,26,28]
    ranks = []
    for index, operator in enumerate(operators):
        dual = sp.Matrix.hstack(q,r,operator*q).det()
        coefficients = []
        for i,j in ((1,2), (2,0), (0,1)):
            pairing = sp.Poly(dual*(q[i]*r[j]-q[j]*r[i]), *q, *r)
            coefficients.append(sp.Matrix(10,6,lambda u,w:
                pairing.coeff_monomial(cubic[u]+quadratic[w])))
        a,b,c = coefficients
        zero = sp.zeros(10,6)
        contraction = sp.BlockMatrix([[zero,-c,b],[c,zero,-a],[-b,a,zero]]).as_explicit()
        if index == 0:
            minor = contraction[rows,:].det(method="domain-ge")
            assert sp.expand(minor-27*t**6*(t-1)**5) == 0
            ranks.append(contraction.cols)
        else:
            ranks.append(rank(contraction))
    assert ranks == [18,18,18]
    return ranks


def check_higher_three_five_residual():
    """Check that the residual forces all contraction kernels onto one coefficient line."""
    u, d, v, e, r, s = sp.symbols("u d v e r s")
    w0, w1, w2 = sp.symbols("w0 w1 w2")
    j = sp.Matrix([[u,d],[v,e]])
    xi = sp.Matrix([[1,0]])
    h0 = -j[:,0].T
    h1 = sp.Matrix([[-s,r]])
    h2 = (j*h1.T).T
    a, b = j.det(), -j.trace()
    q_coefficients = (b*xi-h0)*w1+xi*w2+h1*w0
    expected = sp.Matrix([[w2-e*w1-s*w0,v*w1+r*w0]])
    assert (q_coefficients-expected).applyfunc(sp.expand).is_zero_matrix
    p_coefficients = a*xi*w1+h0*w2-h2*w0
    expected_p = -j[:,0].T*expected[0]-j[:,1].T*expected[1]
    assert (p_coefficients-expected_p).applyfunc(sp.expand).is_zero_matrix
    return expected.cols


def check_cubic_rank_one_first_row():
    """Check the projected hyperplane and the first-row binary cubic coefficients."""
    beta = sp.Matrix(1,4,sp.symbols("beta:4"))
    gamma = sp.Matrix(1,4,sp.symbols("gamma:4"))
    delta = sp.Matrix(1,4,sp.symbols("delta:4"))
    a0,b0,c0,d0,mu,nu,rho = sp.symbols("A B C D mu nu rho")
    v1 = sp.Matrix((a0,b0,c0,mu))
    v2 = sp.Matrix((b0,c0,d0,nu))
    equations = sp.Matrix([(beta*v1)[0]-gamma[3]*rho,
                           (beta*v2)[0]-delta[3]*rho,
                           (delta*v1-gamma*v2)[0]])
    left = sp.Matrix([[delta[3],-gamma[3],-beta[3]]])
    assert (left*equations.jacobian([mu,nu,rho])).applyfunc(sp.expand).is_zero_matrix
    expected = sp.Matrix([[
        delta[3]*beta[0]-beta[3]*delta[0],
        delta[3]*beta[1]-gamma[3]*beta[0]-beta[3]*(delta[1]-gamma[0]),
        delta[3]*beta[2]-gamma[3]*beta[1]-beta[3]*(delta[2]-gamma[1]),
        -gamma[3]*beta[2]+beta[3]*gamma[2]]])
    assert (left*equations.jacobian([a0,b0,c0,d0])-expected).is_zero_matrix
    a,b,c,s,t,l0,l1 = sp.symbols("a b c s t l0 l1")
    row = l0*(a*a0+b*b0+c*c0)+l1*(a*b0+b*c0+c*d0)
    coefficients = sp.Matrix([row]).jacobian([a0,b0,c0,d0])
    cubic = sp.Poly((l0*s+l1*t)*(a*s*s+b*s*t+c*t*t),s,t)
    assert coefficients == sp.Matrix([[cubic.coeff_monomial(s**(3-i)*t**i)
                                         for i in range(4)]])
    return coefficients.cols


def check_cubic_mixed_split_obstruction():
    """Check the mixed split obstruction in the cubic rank-one normal form."""
    beta = sp.Matrix(1,4,sp.symbols("beta:4"))
    gamma = sp.Matrix(1,4,sp.symbols("gamma:4"))
    delta = sp.Matrix(1,4,sp.symbols("delta:4"))
    p = sp.Matrix.vstack(sp.zeros(2,4),beta)
    x = sp.Matrix.vstack(sp.eye(4)[0,:],sp.eye(4)[1,:],gamma)
    y = sp.Matrix.vstack(sp.eye(4)[1,:],sp.eye(4)[2,:],delta)
    zero = sp.zeros(3,4)
    contraction = sp.BlockMatrix([[zero,y,-x],[-y,zero,p],[x,-p,zero]]).as_explicit()
    e1, e2 = sp.eye(3)[0,:], sp.eye(3)[1,:]
    phi = sp.Matrix.hstack(sp.zeros(1,3),e1,e2)
    assert (phi*contraction).is_zero_matrix

    a,b,c,l,m = sp.symbols("a b c l m")
    xi = sp.Matrix([[l,m,0]])
    h0 = sp.Matrix([[0,-c*l,0]])
    second = xi*(a*x+b*y)-h0*y
    third = c*xi*y+h0*x
    assert second == sp.Matrix([[a*l,a*m+b*l,b*m+c*l,0]])
    assert third == sp.Matrix([[0,0,c*m,0]])
    return 4


def check_degree_six_pairing_forms():
    """Check the diagonal-vanishing spaces at the marked point."""
    x,y,z,r0,r1,r2 = sp.symbols("x y z r0 r1 r2")
    q = (x,y,z)
    r = (r0,r1,r2)
    forms = (
        (tuple(x**i*y**j*z**(3-i-j) for i in range(4) for j in range(4-i)
               if i+j >= 2), r, 9),
        ((x*x,x*y,y*y), (r0*r0,r0*r1,r0*r2,r1*r1,r1*r2,r2*r2), 6),
    )
    at_base = (x*z,y*z,x*x,x*y,y*y)
    forms += ((at_base, tuple(f.xreplace(dict(zip(q,r))) for f in at_base), 13),)
    for left, right, expected in forms:
        diagonal = sp.Matrix([l*f.subs(dict(zip(r,q))) for l in left for f in right])
        degree = sp.Poly(diagonal[0],*q).total_degree()
        monomials = [(i,j,degree-i-j) for i in range(degree+1)
                     for j in range(degree-i+1)]
        polynomials = [sp.Poly(f,*q) for f in diagonal]
        coefficients = sp.Matrix([[p.coeff_monomial(m) for p in polynomials]
                                  for m in monomials])
        assert len(diagonal)-rank(coefficients) == expected
    return [item[-1] for item in forms]


def check_two_four_pairing_contraction():
    """Check the four coefficient blocks and the proportional-case equations."""
    x,y,z,u,v,w = sp.symbols("x y z u v w")
    p = sp.Matrix(sp.symbols("k:18"))
    a0,a1,a2,b0,b1,b2 = sp.symbols("a0 a1 a2 b0 b1 b2")
    a = a0*x*x+a1*x*y+a2*y*y
    b = b0*x*x+b1*x*y+b2*y*y
    q_vars, r_vars = (x,y,z), (u,v,w)
    quartic = [(i,j,4-i-j) for i in range(5) for j in range(5-i)]
    quadratic = [(i,j,2-i-j) for i in range(3) for j in range(3-i)]

    def coefficient_contraction(h):
        matrices = []
        for i,j in ((1,2), (2,0), (0,1)):
            form = sp.Poly(h*(q_vars[i]*r_vars[j]-q_vars[j]*r_vars[i]),
                           *q_vars,*r_vars)
            matrices.append(sp.Matrix(15,6,lambda i,j:
                form.coeff_monomial(quartic[i]+quadratic[j])))
        first,second,third = matrices
        zero = sp.zeros(15,6)
        return sp.BlockMatrix([[zero,-third,second],[third,zero,-first],
                               [-second,first,zero]]).as_explicit()

    contraction = coefficient_contraction(z*(a*u+b*v)-(x*a+y*b)*w)
    supports = (
        ([34,38,41,43,44], [0,6]),
        ([4,8,11,13,14,19,23,26,28,29,33,37,40,42], [1,3,7,9,12]),
        ([3,7,10,12,18,22,25,27,32,36,39], [2,4,5,8,10,11,13,15]),
        ([2,6,9,17,21,24], [14,16,17]),
    )
    for rows,cols in supports:
        other_rows = sorted(set(range(contraction.rows))-set(rows))
        assert contraction.extract(other_rows,cols).is_zero_matrix

    f = x*a+y*b
    degree_four = sp.Matrix([y**4,x*y**3,x*x*y*y,x**3*y,x**4])
    l0,l1,l2 = sp.symbols("l0 l1 l2")
    first = (contraction.extract(*supports[0])*sp.Matrix([l0,l1])).T*degree_four
    assert sp.expand(first[0]+f*(x*l0+y*l1)) == 0
    last = contraction.extract(*supports[3])*sp.Matrix([l0,l1,l2])
    degree_two = sp.Matrix([y*y,x*y,x*x])
    assert sp.expand((last[:3,0].T*degree_two)[0]-b*l1-a*l2) == 0
    assert sp.expand((last[3:,0].T*degree_two)[0]-b*l0-a*l1) == 0

    block = contraction.extract(*supports[1])
    alpha,beta,gamma,delta,epsilon = sp.symbols("alpha beta gamma delta epsilon")
    values = block*sp.Matrix([alpha,beta,gamma,delta,epsilon])
    assert sp.expand((values[:5,0].T*degree_four)[0]-f*(x*(gamma+epsilon)-y*delta)) == 0
    assert sp.expand((values[5:10,0].T*degree_four)[0]-f*(y*(beta+epsilon)-x*alpha)) == 0
    tail = values[10:,0].subs({alpha:0,delta:0,beta:-epsilon,gamma:-epsilon})
    assert (tail+3*epsilon*sp.Matrix([b2,a2+b1,a1+b0,a0])).applyfunc(sp.expand).is_zero_matrix

    block = contraction.extract(*supports[2])
    u0,u1,u2,v0,v1,v2,w0,w1 = sp.symbols("u0 u1 u2 v0 v1 v2 w0 w1")
    values = block*sp.Matrix([u0,u1,u2,v0,v1,v2,w0,w1])
    degree_three = sp.Matrix([y**3,x*y*y,x*x*y,x**3])
    link = x*(u1-w0)-y*(u2+w1)
    reduced = values.subs({v0:-u1,v1:-u2})
    assert sp.expand((values[8:,0].T*degree_two)[0]+b*(u1+v0)+a*(u2+v1)) == 0
    assert sp.expand((reduced[:4,0].T*degree_three)[0]
                     -a*(y*v2+x*(u2-2*w1))-b*link) == 0
    assert sp.expand((reduced[4:8,0].T*degree_three)[0]
                     -a*link-b*(x*u0-y*(u1+2*w0))) == 0

    contraction = coefficient_contraction(a*(z*u-x*w)+b*(x*v-y*u))
    # Reassemble the three quartic outputs, then inspect their z coefficients.
    values = contraction*p
    monomials = sp.Matrix([x**i*y**j*z**k for i,j,k in quartic])
    outputs = [(values[15*i:15*(i+1),0].T*monomials)[0].expand() for i in range(3)]
    lead = [p[17],p[16],-p[10]-p[5]]
    assert all(sp.expand(f.coeff(z,2)-a*l) == 0 for f,l in zip(outputs,lead))
    reduced = [f.subs({p[17]:0,p[16]:0,p[10]:-p[5]}) for f in outputs]
    assert sp.expand(reduced[0].coeff(z,1)-a*((p[5]-2*p[15])*x+p[11]*y)) == 0
    sub = {p[5]:2*p[15],p[11]:0}
    expected = (a*((p[4]-p[13])*x-3*p[15]*y)+b*p[14]*x,
                a*((2*p[3]+p[7])*x+p[9]*y)-b*(p[4]+p[8])*x)
    assert all(sp.expand(f.coeff(z,1).subs(sub)-g) == 0
               for f,g in zip(reduced[1:],expected))
    sub.update({p[14]:0,p[8]:-p[4],p[13]:p[4],p[15]:0,p[7]:-2*p[3],p[9]:0,
                p[5]:0})
    low = [f.coeff(z,0).subs(sub, simultaneous=True) for f in reduced]
    assert sp.expand(low[0]-a*(p[12]-2*p[3])*x*x) == 0
    expected = (x*(a*(-p[1]*x+3*p[3]*y)+b*(p[2]*x-3*p[4]*y)),
                x*(a*(-p[0]*x-p[6]*y)+b*(p[1]*x-3*p[3]*y)))
    assert all(sp.expand(f.subs(p[12],2*p[3])-g) == 0 for f,g in zip(low[1:],expected))
    return [len(cols) for _,cols in supports]


def bicubic_coefficient_contraction(form,q,r):
    cubics = [(i,j,3-i-j) for i in range(4) for j in range(4-i)]
    matrices = []
    for i,j in ((1,2), (2,0), (0,1)):
        polynomial = sp.Poly(form*(q[i]*r[j]-q[j]*r[i]), *q,*r)
        matrices.append(sp.Matrix(10,10,lambda u,v:
            polynomial.coeff_monomial(cubics[u]+cubics[v])))
    a,b,c = matrices
    zero = sp.zeros(10)
    return sp.BlockMatrix([[zero,-c,b],[c,zero,-a],[-b,a,zero]]).as_explicit()


def check_bicubic_double_base_contraction():
    """Verify coefficient ranks on the rank-two bilinear charts."""
    q = sp.symbols("q:3")
    r = sp.symbols("r:3")
    t = sp.Symbol("t")
    wedge = q[0]*r[1]-q[1]*r[0]

    def contraction(bilinear):
        return bicubic_coefficient_contraction(wedge*bilinear,q,r)

    matrix = contraction(q[0]*r[1]+t*q[1]*r[0])
    indices = [2,3,5,6,7,8,9,13,16,17,18,19,22,23,25,26,27,28,29]
    minor = matrix.extract(indices,indices).det(method="domain-ge")
    assert sp.expand(minor+3*t**6*(t-3)*(t-1)**5*(3*t-1)) == 0
    exceptional = [rank(matrix.subs(t,k)) for k in (1,3,sp.Rational(1,3))]
    assert exceptional == [18,18,18]
    remaining = [
        rank(contraction(q[0]*r[2]+q[1]*r[0])),
        rank(contraction(q[0]*r[2]+q[1]*r[1])),
        rank(contraction(q[0]*r[0]+q[0]*r[1]-q[1]*r[0])),
    ]
    assert remaining == [20,21,19]
    return exceptional + remaining


def check_bicubic_leading_coefficient():
    """Verify the pivot elimination and the three minors over Q."""
    x,y,z = q = sp.symbols("x y z")
    u,v,w = r = sp.symbols("u v w")
    e,f,g,i,j,k,l,m = sp.symbols("e f g i j k l m")
    b0,b1,b2,b3 = sp.symbols("b:4")
    delta = x*v-y*u
    quadratic = x*(e*u*u+f*u*v+g*v*v)+y*(i*u*u+j*u*v+k*v*v)
    swapped = quadratic.xreplace(dict(zip(q+r,r+q)))
    leading = z*w*delta
    binary = delta*(b0*x*u+b1*x*v+b2*y*u+b3*y*v)
    form = leading+z*quadratic-w*swapped+w*delta*(l*x+m*y)+binary
    pivot = [1,2,4,5,7,12,14,15,17,21,22,24,25,27]
    constant = bicubic_coefficient_contraction(leading,q,r).extract(pivot,pivot)
    assert constant.det() == 9
    inverse = constant.inv()
    matrix = bicubic_coefficient_contraction(form,q,r)
    perturbation = inverse*(matrix.extract(pivot,pivot)-constant)
    assert (perturbation**3).applyfunc(sp.expand).is_zero_matrix

    def residual(matrix, perturbation, rows, columns):
        pivot_inverse = (sp.eye(len(pivot))-perturbation+perturbation**2)*inverse
        return (matrix.extract(rows,columns)
                -matrix.extract(rows,pivot)*pivot_inverse*matrix.extract(pivot,columns)
                ).applyfunc(sp.expand)

    cubic = residual(matrix,perturbation,[9,11,29],[11,19,29])
    assert sp.expand(cubic.det()-2*e**4/3) == 0
    no_quadratic = dict.fromkeys((e,f,g,i,j,k),0)
    matrix = matrix.subs(no_quadratic)
    perturbation = perturbation.subs(no_quadratic)
    diagonal = [8,9,16,18]
    assert sp.expand(residual(matrix,perturbation,diagonal,diagonal).det()-4*b0**4) == 0
    alternating = [6,8,16,18]
    minor = residual(matrix,perturbation,alternating,alternating)
    assert sp.expand(minor.subs({b0:0,b3:0,b2:-b1}).det()-81*b1**4) == 0
    return 3


def check_bicubic_linear_coefficient():
    """Verify the Sylvester determinant and the inner-block rank certificates."""
    x,y,z = q = sp.symbols("x y z")
    u,v,w = r = sp.symbols("u v w")
    e,f,g,i,j,k,l,m = sp.symbols("e f g i j k l m")
    first = e*u*u+f*u*v+g*v*v
    second = i*u*u+j*u*v+k*v*v
    quadratic = x*first+y*second
    form = z*quadratic-w*quadratic.xreplace(dict(zip(q+r,r+q)))+w*(x*v-y*u)*(l*x+m*y)
    matrix = bicubic_coefficient_contraction(form,q,r)
    sylvester = matrix.extract([1,4,11,14],[23,26,28,29])
    resultant = sp.resultant(first.subs(v,1),second.subs(v,1),u)
    assert sp.expand(sylvester.det()+resultant) == 0
    inner = matrix.extract([2,5,7,12,15,17,21,24],[3,6,8,9,13,16,18,19])
    assert sp.expand(inner.det(method="domain-ge")-resultant**2) == 0
    common = inner.subs({g:0,k:0})
    d = e*j-f*i
    columns = [1,2,3,5,6,7]
    minor = common.extract([0,1,2,3,4,5],columns)
    assert sp.expand(minor.det(method="domain-ge")-(f-i)**2*d**2) == 0
    symmetric = common.subs(i,f)
    minor = symmetric.extract([0,1,3,4,6,7],columns)
    assert sp.expand(minor.det(method="domain-ge")+j**2*(e*j-f*f)**2) == 0
    minor = symmetric.subs(j,0).extract([0,2,3,5,6,7],columns)
    assert sp.expand(minor.det(method="domain-ge")+f**6) == 0
    return 5


def check_bicubic_mixed_linear_coefficients():
    """Check the marked evaluation and the mixed-case rank-eight certificates."""
    x,y,z = q = sp.symbols("x y z")
    u,v,w = r = sp.symbols("u v w")
    e,f,i,j,l,m = sp.symbols("e f i j l m")
    delta = x*v-y*u
    quadratic = u*(x*(e*u+f*v)+y*(i*u+j*v))
    evaluation = bicubic_coefficient_contraction(z*quadratic,q,r)
    minor = evaluation.extract([2,5,7],[16,18,19])
    assert sp.expand(minor.det()**2-((f-i)*(e*j-f*i))**2) == 0

    quadratic = quadratic.subs(i,f)
    swapped = quadratic.xreplace(dict(zip(q+r,r+q)))
    form = z*quadratic-w*swapped+w*delta*(l*x+m*y)
    contraction = bicubic_coefficient_contraction(form,q,r)
    block = contraction.extract([2,5,7,12,15,17,21,24],
                                [3,6,8,9,13,16,18,19,22,25,27])
    rows = sp.Matrix([[e,-f,j,0,0,0,0,0],[0,0,0,e,-f,j,0,0]])
    c,d = f*m-j*l, 2*(e*j-f*f)+e*m-f*l
    expected = sp.zeros(2,8).row_join(sp.Matrix([[0,-c,-d],[-c,-d,0]]))
    assert (rows*block-expected).applyfunc(sp.expand).is_zero_matrix
    selected = block[:,[1,2,3,5,6,7,9,10]].subs({j:0,m:0})
    assert sp.expand(selected.subs(l,f).det(method="domain-ge")-9*f**8) == 0
    assert sp.expand(selected.subs(l,-f).det(method="domain-ge")-f**8) == 0
    return 4


def check_bicubic_last_pairing_forms():
    """Verify the rank bounds and the residual minors in the four last charts."""
    x,y,z = q = sp.symbols("x y z")
    u,v,w = r = sp.symbols("u v w")
    b0,b1,b2,b3 = sp.symbols("b:4")
    delta = x*v-y*u
    excluded = (z*x*v*v-w*u*y*y, z*x*(v*v-u*u)-w*u*(y*y-x*x))
    for form in excluded:
        assert rank(bicubic_coefficient_contraction(form,q,r)) == 18

    charts = (
        (x*u*(z*u-w*x), b0, (
            ((3,6,12),(16,23,26),{},4*b3**4/3),
            ((13,16,25),(23,25,26),{b3:0},-b1*b2**2*(b1-b2)**2),
            ((6,16,25),(16,23,26),{b3:0,b2:0},-3*b1**5),
            ((6,16,23),(16,25,26),{b3:0,b1:0},-3*b2**5),
            ((6,16,23),(16,23,26),{b3:0,b2:b1},2*b1**6/3),
        )),
        (x*u*(z*v-w*y), b0, (
            ((2,3,13),(9,19,29),{},-b2**3),
            ((3,13,23),(13,23,27),{b2:0},-4*b3**5/9),
            ((9,19,27),(3,13,23),{b2:0,b3:0},3*b1**4),
        )),
        (x*v*(z*u-w*x), b1, (
            ((2,3,6),(19,27,29),{},b2**3),
            ((6,16,23),(13,22,23),{b2:0},-3*b3**5),
            ((6,16,25),(9,19,29),{b2:0,b3:0},3*b0**4),
        )),
        (x*v*(z*(u+v)-w*(x+y)), b1, (
            ((2,3,13),(8,18,28),{},-b3**3),
            ((2,3,12),(19,28,29),{b3:0},-b2**3),
            ((9,19,27),(8,18,28),{b3:0,b2:0},-3*b0**4),
        )),
    )
    binary = b0*x*u+b1*x*v+b2*y*u+b3*y*v
    for leading, removable, minors in charts:
        top = bicubic_coefficient_contraction(leading,q,r)
        _, columns = top.rref()
        _, rows = top.extract(range(30),columns).T.rref()
        assert len(rows) == len(columns) == 14
        matrix = bicubic_coefficient_contraction(leading+delta*binary.subs(removable,0),q,r)
        constant = top.extract(rows,columns)
        inverse = constant.inv()
        perturbation = inverse*(matrix.extract(rows,columns)-constant)
        assert (perturbation**4).applyfunc(sp.expand).is_zero_matrix
        pivot_inverse = (sp.eye(14)-perturbation+perturbation**2-perturbation**3)*inverse
        for minor_rows, minor_columns, specialization, expected in minors:
            assert set(minor_rows).isdisjoint(rows) and set(minor_columns).isdisjoint(columns)
            residual = (matrix.extract(minor_rows,minor_columns)
                        -matrix.extract(minor_rows,columns)*pivot_inverse
                        *matrix.extract(rows,minor_columns))
            assert sp.expand(residual.subs(specialization).det()-expected) == 0
    return [len(excluded),sum(len(minors) for _,_,minors in charts)]


def quadratic_bezout_arrows(f,g,q,r):
    x,y,_ = q
    u,v,_ = r
    monomials = [(i,j,2-i-j) for i in range(3) for j in range(3-i) if i+j >= 1]
    swap = dict(zip(q,r))
    h = sp.cancel((f*g.xreplace(swap)-g*f.xreplace(swap))/(x*v-y*u))
    arrows = []
    for i,j in ((1,2),(2,0),(0,1)):
        polynomial = sp.Poly(h*(q[i]*r[j]-q[j]*r[i]),*q,*r)
        arrows.append(sp.Matrix(5,5,lambda i,j:
            polynomial.coeff_monomial(monomials[i]+monomials[j])))
    return arrows


def check_quadratic_bezout_five_extensions():
    """Check the two connecting conditions and the quotient action."""
    x,y,z = q = sp.symbols("x y z")
    u,v,w = r = sp.symbols("u v w")
    extension = sp.Matrix(5,2,sp.symbols("E:10"))
    variables = list(extension)
    zero = sp.zeros(5)
    identity = sp.eye(2)
    cases = (
        (y*y-x*x, x*y, (1,0,-1), (identity,-identity,sp.diag(1,-1))),
        (x*x, y*y, (0,0,1), (sp.zeros(2),sp.Matrix([[0,1],[0,0]]))),
    )
    checked = 0
    for f,g,(a,b,c),matrices in cases:
        X,Y,B = quadratic_bezout_arrows(f,g,q,r)
        contraction = sp.BlockMatrix([[zero,Y,-X],[-Y,zero,B],[X,-B,zero]]).as_explicit()
        kernel, = contraction.nullspace()
        assert kernel[:5,:].is_zero_matrix
        lift, parameters = contraction.gauss_jordan_solve(
            sp.Matrix.vstack(-extension,sp.zeros(10,2)))
        lift = lift.subs(dict.fromkeys(parameters,0))
        project = sp.Matrix.vstack(*(row.T for row in B.T.nullspace()))
        for M in matrices:
            gauges = []
            for v0 in B.nullspace():
                for j in range(2):
                    change = sp.zeros(5,2)
                    change[:,j] = v0
                    gauges.append(sp.Matrix(list(Y*change-X*change*M)))
            gauge = sp.Matrix.hstack(*gauges)
            sub = project*((a*X+b*Y)*lift[5:10,:]+c*Y*lift[10:15,:]
                           +b*extension+c*extension*M)
            quo = ((b*identity+c*M.T)*extension.T*kernel[5:10,:]
                   +c*extension.T*kernel[10:15,:])
            sub_map = sp.linear_eq_to_matrix(list(sub),variables)[0]
            quo_map = sp.linear_eq_to_matrix(list(quo),variables)[0]
            assert (rank(gauge),rank(sub_map),rank(quo_map)) == (6,4,2)
            assert (sub_map*gauge).is_zero_matrix and (quo_map*gauge).is_zero_matrix
            allowed = sp.Matrix.hstack(*quo_map.nullspace())
            action = sp.kronecker_product(sp.eye(5),M.T)
            if M == sp.diag(1,-1):
                for eigenvalue in (-1,1):
                    assert rank(gauge.row_join((action-eigenvalue*sp.eye(10))*allowed)) == 7
            if M == sp.Matrix([[0,1],[0,0]]):
                assert rank(gauge.row_join(action*allowed)) == 7
            if M in (sp.diag(1,-1),sp.Matrix([[0,1],[0,0]])):
                representative = sp.zeros(5,2)
                representative[1,:] = sp.Matrix([[1,int(M == sp.diag(1,-1))]])
                vector = sp.Matrix(list(representative))
                assert (quo_map*vector).is_zero_matrix
                assert rank(gauge.row_join(vector).row_join(action*vector)) == 8
                beta = [
                    upper.row_join(non_diagonal).col_join(sp.zeros(2,5).row_join(lower)).T
                    for upper, non_diagonal, lower in zip(
                        (B,X,Y), (sp.zeros(5,2),sp.zeros(5,2),representative),
                        (sp.zeros(2),identity,M))
                ]
                skew = (
                    sp.Matrix([[0,0,0],[0,0,1],[0,-1,0]]),
                    sp.Matrix([[0,0,-1],[0,0,0],[1,0,0]]),
                    sp.Matrix([[0,1,0],[-1,0,0],[0,0,0]]),
                )
                first = [
                    arrow.row_join(sp.zeros(3,1)).col_join(sp.Matrix([row]))
                    for arrow, row in zip(skew,((0,0,0,1),(0,a,0,0),(0,b,c,0)))
                ]
                total = sum((sp.kronecker_product(t,arrow) for t,arrow in zip(first,beta)),
                            sp.zeros(28))
                assert rank(total) == 20
                source = sp.Matrix.hstack(*total.nullspace())
                target = sp.Matrix.vstack(*(v0.T for v0 in total.T.nullspace()))
                petri = []
                for t in first:
                    for i in range(7):
                        for j in range(7):
                            matrix = sp.zeros(7)
                            matrix[i,j] = 1
                            petri.append((target*sp.kronecker_product(t,matrix)*source).reshape(64,1))
                assert rank(sp.Matrix.hstack(*petri)) == 36
            checked += 1
    return checked


def check_quadratic_bezout_cubic_kernels():
    """Check the two decisive residual entries in the three outer charts."""
    x,y,z = q = sp.symbols("x y z")
    r = sp.symbols("u v w")
    p0,p1,q0,q1,rho = variables = sp.symbols("p0 p1 q0 q1 rho")
    zero = sp.zeros(5,1)
    skew = (
        sp.Matrix([[0,0,0],[0,0,1],[0,-1,0]]),
        sp.Matrix([[0,0,-1],[0,0,0],[1,0,0]]),
        sp.Matrix([[0,1,0],[-1,0,0],[0,0,0]]),
    )
    charts = (
        (y*y-x*x,x*y,(1,0,-1),1,1,(21,25),20),
        (y*y-x*x,x*y,(1,0,-1),1,-1,(21,25),20),
        (x*x,y*y,(0,0,1),0,0,(23,24),13),
    )
    for f,g,(a,b,c),alpha,beta,rows,column in charts:
        X,Y,B = quadratic_bezout_arrows(f,g,q,r)
        second = (
            B.row_join(sp.zeros(5,2)).col_join(sp.zeros(2,7)),
            X.row_join(sp.zeros(5,2)).col_join(
                sp.zeros(2,5).row_join(sp.Matrix([[0,1],[1,0]]))),
            Y.row_join(zero).row_join(sp.Matrix([p0,p1,0,0,0])).col_join(
                sp.Matrix([[0,0,0,0,0,0,alpha],
                           [q0,q1,0,0,0,beta,rho if alpha == beta else 0]])),
        )
        first = [
            arrow.row_join(sp.zeros(3,1)).col_join(sp.Matrix([row]))
            for arrow,row in zip(skew,((0,0,0,1),(0,a,0,0),(0,b,c,0)))
        ]
        total = sum((sp.kronecker_product(t,arrow) for t,arrow in zip(first,second)),
                    sp.zeros(28))
        constant = total.subs(dict.fromkeys(variables,0))
        _, pivot_columns = constant.rref()
        _, pivot_rows = constant.extract(range(28),pivot_columns).T.rref()
        assert len(pivot_rows) == len(pivot_columns) == 20
        assert set(rows).isdisjoint(pivot_rows) and column not in pivot_columns
        base = constant.extract(pivot_rows,pivot_columns)
        inverse = base.inv()
        perturbation = inverse*(total.extract(pivot_rows,pivot_columns)-base)
        assert (perturbation**4).is_zero_matrix
        pivot_inverse = (sp.eye(20)-perturbation+perturbation**2-perturbation**3)*inverse
        residual = (total.extract(rows,[column])
                    -total.extract(rows,pivot_columns)*pivot_inverse
                    *total.extract(pivot_rows,[column]))
        assert residual.applyfunc(sp.expand) == sp.Matrix([-p0,-p1])
    return len(charts)


def check_rank_two_linear_kernel_terminal():
    """Verify the first connecting row and both remaining terminal ranks."""
    B = sp.Matrix([[0,0,0],[0,0,1],[0,-1,0]])
    X = sp.Matrix([[0,0,-1],[0,0,0],[1,0,0]])
    Y = sp.Matrix([[0,1,0],[-1,0,0],[0,0,0]])
    zero = sp.zeros(3)
    contraction = sp.BlockMatrix([[zero,Y,-X],[-Y,zero,B],[X,-B,zero]]).as_explicit()
    u,v,a,b,c,m = sp.symbols("u v a b c m")
    extension = sp.Matrix([u,0,v])
    lift = contraction.inv()*sp.Matrix.vstack(-extension,sp.zeros(6,1))
    residual = (a*X+b*Y)*lift[3:6,:]+c*Y*lift[6:9,:]+(b+c*m)*extension
    assert sp.expand(residual[0]-u*(b/2+c*m)) == 0

    jordan = sp.Matrix([[0,1],[0,0]])
    cases = (
        ((1,0,-1),sp.diag(1,1,-1,-1),[1,0,1,0],[0,1,0,1]),
        ((0,0,1),sp.diag(jordan,jordan),[1,0,0,0],[0,0,1,0]),
    )
    for (a,b,c),M,u,v in cases:
        E = sp.Matrix([u,[0]*4,v])
        second = [
            left.row_join(off).col_join(sp.zeros(4,3).row_join(right))
            for left,off,right in zip((B,X,Y),(sp.zeros(3,4),sp.zeros(3,4),E),
                                      (sp.zeros(4),sp.eye(4),M))
        ]
        first = [
            arrow.row_join(sp.zeros(3,1)).col_join(sp.Matrix([row]))
            for arrow,row in zip((B,X,Y),((0,0,0,1),(0,a,0,0),(0,b,c,0)))
        ]
        total = sum((sp.kronecker_product(t,arrow) for t,arrow in zip(first,second)),
                    sp.zeros(28))
        assert rank(total) == 20
        source = sp.Matrix.hstack(*total.nullspace())
        target = sp.Matrix.vstack(*(w.T for w in total.T.nullspace()))
        petri = []
        for t in first:
            for i in range(7):
                for j in range(7):
                    matrix = sp.zeros(7)
                    matrix[i,j] = 1
                    petri.append((target*sp.kronecker_product(t,matrix)*source).reshape(64,1))
        assert rank(sp.Matrix.hstack(*petri)) == 32
    return len(cases)


def check_linear_bezout_exact_residual():
    """Verify the lift over the coefficient ring and sample the rank formula."""
    B = sp.Matrix([[0,0,0],[0,0,1],[0,-1,0]])
    X = sp.Matrix([[0,0,-1],[0,0,0],[1,0,0]])
    Y = sp.Matrix([[0,1,0],[-1,0,0],[0,0,0]])
    u,v,a,b,c = sp.symbols("u v a b c")
    E = sp.Matrix([u,0,v])
    t0 = sp.Matrix([u/2,0,0])
    t1 = sp.Matrix([0,-u/2,0])
    t2 = sp.Matrix([v,0,-u/2])
    assert Y*t1-X*t2 == -E and -Y*t0+B*t2 == sp.zeros(3,1)
    assert X*t0-B*t1 == sp.zeros(3,1)
    assert ((a*X+b*Y)*t1+c*Y*t2+b*E)[0] == b*u/2

    identity = sp.eye(4)
    for p0,q0 in ((0,0),(1,0),(0,1),(1,1)):
        u = sp.Matrix([[0,0,p0,2*p0]])
        v = sp.Matrix([[0,0,1,0]])
        q = sp.Matrix([q0,2*q0,0,0])
        w = sp.Matrix([0,1,0,0])
        P = u.col_join(sp.zeros(1,4)).col_join(v)
        Q = q.row_join(sp.zeros(4,1)).row_join(w)
        M = sp.Matrix([[1,1,2,3],[0,-1,4,1],[0,0,1,2],[0,0,0,-1]])
        second = [
            T.row_join(upper).col_join(lower.row_join(W))
            for T,upper,lower,W in zip(
                (B,X,Y),(sp.zeros(3,4),sp.zeros(3,4),P),
                (sp.zeros(4,3),sp.zeros(4,3),Q),(sp.zeros(4),identity,M))
        ]
        for a,b,c in ((1,0,-1),(0,0,1),(1,2,3)):
            first = [
                T.row_join(sp.zeros(3,1)).col_join(sp.Matrix([row]))
                for T,row in zip((B,X,Y),((0,0,0,1),(0,a,0,0),(0,b,c,0)))
            ]
            total = sum((sp.kronecker_product(t,arrow) for t,arrow in zip(first,second)),
                        sp.zeros(28))
            regular = a*identity+b*M+c*M**2+c*(q*v-w*u/2)
            residual = (q*u/2).col_join(regular).col_join(u*(b*identity/2+c*M))
            assert rank(total) == 19+rank(residual)
    return 12


def check_square_quotient_connecting_conditions():
    """Check the remaining quotient kernel and its first connecting row."""
    alpha,gamma,a,b,c = sp.symbols("alpha gamma a b c")
    skew = (
        sp.Matrix([[0,0,0],[0,0,1],[0,-1,0]]),
        sp.Matrix([[0,0,-1],[0,0,0],[1,0,0]]),
        sp.Matrix([[0,1,0],[-1,0,0],[0,0,0]]),
    )
    B,X,Y = [
        arrow.row_join(sp.Matrix([0,coefficient,0])).col_join(sp.Matrix([[0,0,0,last]]))
        for arrow,coefficient,last in zip(skew,(gamma,alpha,0),(0,0,1))
    ]
    v0 = sp.Matrix([-gamma/2,0,0,0])
    v1 = sp.Matrix([-alpha,gamma/2,0,0])
    v2 = sp.Matrix([0,0,-gamma/2,1])
    zero = sp.zeros(4)
    contraction = sp.BlockMatrix([[zero,Y,-X],[-Y,zero,B],[X,-B,zero]]).as_explicit()
    assert (contraction*sp.Matrix.vstack(v0,v1,v2)).applyfunc(sp.expand).is_zero_matrix
    assert rank(contraction)==11
    residual = (a*X+b*Y)*v1+c*Y*v2
    assert residual[[0,3],:] == sp.Matrix([gamma*b/2,c])
    assert v0.subs(gamma,0).is_zero_matrix
    assert (B*v1).subs(gamma,0).is_zero_matrix
    assert (B*v2).subs(gamma,0).is_zero_matrix
    return 2


def check_linear_core_rank_one_quotient():
    """Check the connecting row and centralizer dimensions over Q."""
    B = sp.Matrix([[0,0,0],[0,0,1],[0,-1,0]])
    X = sp.Matrix([[0,0,-1],[0,0,0],[1,0,0]])
    Y = sp.Matrix([[0,1,0],[-1,0,0],[0,0,0]])
    zero = sp.zeros(3)
    contraction = sp.BlockMatrix([[zero,Y,-X],[-Y,zero,B],[X,-B,zero]]).as_explicit()
    a,b,c = sp.symbols("a b c")
    current = sp.Matrix(sp.symbols("u v w"))
    at_r = sp.Matrix(sp.symbols("ur vr wr"))
    at_m = sp.Matrix(sp.symbols("um vm wm"))
    lift = contraction.inv()*sp.Matrix.vstack(-current,at_r,sp.zeros(3,1))
    value = (a*X+b*Y)*lift[3:6,:]+c*Y*lift[6:9,:]+b*current+c*at_m
    expected = b*(current[0]-at_r[1])/2+c*(at_m[0]-at_r[2])
    assert sp.expand(value[0]-expected) == 0

    def unit(row,column):
        matrix = sp.zeros(4)
        matrix[row,column] = 1
        return matrix

    cases = (
        (unit(0,1)+sp.diag(0,0,0,1),unit(0,2),4),
        (unit(0,1)+unit(1,2),unit(0,3),4),
        (unit(0,2)+unit(1,3),unit(0,2),6),
        (unit(0,1),unit(2,1),7),
        (unit(0,2),unit(1,3),6),
    )
    generic = sp.Matrix(4,4,sp.symbols("s:16"))
    for M,R,dimension in cases:
        assert M*R == R*M
        equations = list(generic*M-M*generic)+list(generic*R-R*generic)
        matrix = sp.linear_eq_to_matrix(equations,list(generic))[0]
        assert 16-rank(matrix) == dimension
    return len(cases)


def check_moving_image_terminal_petri():
    """Check the generic Petri rank for the moving-image linear Bezout net."""
    parameter = sp.Symbol('tau')
    skew = (
        sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]]),
        sp.Matrix([[0, 0, -1], [0, 0, 0], [1, 0, 0]]),
        sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]]),
    )
    e1, e2, e3 = (sp.eye(3)[:, index] for index in range(3))
    zero = sp.zeros(3)
    zero_column = sp.zeros(3, 1)
    first = [
        arrow.row_join(zero_column).col_join(sp.Matrix([row]))
        for arrow, row in zip(skew, ((0, 0, 0, 1), (0, 0, 0, 0), (0, 1, parameter, 0)))
    ]
    second = []
    directions = zip(
        skew,
        (e1*e3.T, sp.eye(3), e1*e2.T),
        (-e2*e3.T, zero, e3*e3.T),
        (zero_column, zero_column, e3),
        (zero_column, zero_column, parameter*e2),
    )
    for index, (middle, lower, extension, column, corner) in enumerate(directions):
        second.append(sp.BlockMatrix([
            [sp.Matrix([[int(index == 1)]]), sp.zeros(1, 3), sp.zeros(1, 3)],
            [column, middle, zero],
            [corner, extension, lower],
        ]).as_explicit())
    result = terminal_petri_rank(first, second)
    assert result == 37
    return result


def check_four_six_quadratic_terminal_petri():
    """Check the scalar quotient normal form for quadratic spans four and six."""
    skew = (
        sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]]),
        sp.Matrix([[0, 0, -1], [0, 0, 0], [1, 0, 0]]),
        sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]]),
    )
    e1, e2, e3 = (sp.eye(3)[:, index] for index in range(3))
    zero = sp.zeros(3)
    zero_column = sp.zeros(3, 1)
    first = [
        arrow.row_join(zero_column).col_join(sp.Matrix([row]))
        for arrow, row in zip(skew, ((0, 0, 0, 1), (0, 0, 0, 0), (0, -1, 1, 0)))
    ]
    second = []
    directions = zip(
        skew,
        (e1*e1.T+e2*e3.T, zero, e3*e3.T),
        (zero_column, zero_column, e3),
        (-e1, zero_column, zero_column),
    )
    for index, (middle, extension, column, corner) in enumerate(directions):
        second.append(sp.BlockMatrix([
            [sp.Matrix([[int(index != 0)]]), sp.zeros(1, 3), sp.zeros(1, 3)],
            [column, middle, zero],
            [corner, extension, int(index == 1)*sp.eye(3)],
        ]).as_explicit().T)
    result = terminal_petri_rank(first, second)
    assert result == 39
    return result


def check_four_six_distinct_cubic_terminal_petri():
    """Check the sole normal form with distinct cubic outer factors."""
    e1, e2, e3 = (sp.eye(3)[:, index] for index in range(3))
    skew = (e2*e3.T-e3*e2.T, e3*e1.T-e1*e3.T, e1*e2.T-e2*e1.T)
    zero = sp.zeros(3)
    zero_column = sp.zeros(3, 1)
    first = [
        arrow.row_join(zero_column).col_join(sp.Matrix([row]))
        for arrow, row in zip(skew, ((0, 0, 0, 1), (0, 0, 0, 0), (0, -1, 1, 0)))
    ]
    directions = zip(
        skew,
        (zero, sp.eye(3), e3*e3.T),
        ((e1+e3)*e3.T, zero, (e2-e3)*e3.T),
        (e1, zero_column, 2*e2+e3),
        (zero_column, zero_column, e1+e2),
    )
    second = []
    for index, (middle, lower, extension, column, corner) in enumerate(directions):
        second.append(sp.BlockMatrix([
            [sp.Matrix([[int(index != 2)]]), sp.zeros(1, 3), sp.zeros(1, 3)],
            [column, middle, zero],
            [corner, extension, lower],
        ]).as_explicit())
    result = terminal_petri_rank(first, second)
    assert result == 38
    return result


def check_four_six_square_cubic_sub_terminal_petri():
    """Check the sole normal form in the cubic square-factor sub orientation."""
    e1, e2, e3 = (sp.eye(3)[:, index] for index in range(3))
    skew = (e2*e3.T-e3*e2.T, e3*e1.T-e1*e3.T, e1*e2.T-e2*e1.T)
    zero = sp.zeros(3)
    zero_column = sp.zeros(3, 1)
    first = [
        arrow.row_join(zero_column).col_join(sp.Matrix([row]))
        for arrow, row in zip(skew, ((0, 0, 0, 1), (0, 0, 0, 0), (0, 0, 1, 0)))
    ]
    directions = zip(
        skew,
        (zero, sp.eye(3), e1*e2.T),
        (e2*e3.T, zero, e3*e3.T),
        (e1, zero_column, zero_column),
        (zero_column, zero_column, e3),
    )
    second = []
    for index, (middle, lower, extension, column, corner) in enumerate(directions):
        second.append(sp.BlockMatrix([
            [sp.Matrix([[int(index != 2)]]), sp.zeros(1, 3), sp.zeros(1, 3)],
            [column, middle, zero],
            [corner, extension, lower],
        ]).as_explicit())
    result = terminal_petri_rank(first, second)
    assert result == 37
    return result


def check_four_six_square_cubic_quotient_terminal_petri():
    """Check both zero-mark quotient families over the rational function field."""
    e1, e2, e3 = (sp.eye(3)[:, index] for index in range(3))
    skew = (e2*e3.T-e3*e2.T, e3*e1.T-e1*e3.T, e1*e2.T-e2*e1.T)
    zero = sp.zeros(3)
    zero_column = sp.zeros(3, 1)
    first = [
        arrow.row_join(zero_column).col_join(sp.Matrix([row]))
        for arrow, row in zip(skew, ((0, 0, 0, 1), (0, 0, 0, 0), (0, 0, 1, 0)))
    ]
    d, u, v, w = sp.symbols('d u v w')
    cases = (
        ((0, 1, 1), (sp.Matrix([-d, -d, u/2]), zero_column, zero_column)),
        ((1, 1, 0), (zero_column, zero_column, sp.Matrix([0, d, (v-u)/2]))),
    )
    results = []
    for scalars, corners in cases:
        directions = zip(
            scalars, skew, (zero, sp.eye(3), e1*e2.T),
            (e3*e3.T, zero, e2*e3.T),
            (d*e1, zero_column, sp.Matrix([u, v, w])), corners,
        )
        second = [
            sp.BlockMatrix([
                [sp.Matrix([[scalar]]), sp.zeros(1, 3), sp.zeros(1, 3)],
                [column, middle, zero],
                [corner, extension, lower],
            ]).as_explicit().T
            for scalar, middle, lower, extension, column, corner in directions
        ]
        results.append(terminal_petri_rank(first, second))
    assert results == [36, 36]
    return results


def check_four_five_quadratic_terminal_petri():
    """Check the nonsplit doubled quotient normal form, over the rationals."""
    e1, e2, e3 = (sp.eye(3)[:, index] for index in range(3))
    skew = (e2*e3.T-e3*e2.T, e3*e1.T-e1*e3.T, e1*e2.T-e2*e1.T)
    zero_column = sp.zeros(3, 1)
    first = [
        arrow.row_join(zero_column).col_join(sp.Matrix([row]))
        for arrow, row in zip(skew, ((0, 0, 0, 1), (0, 0, 0, 0), (0, -1, 1, 0)))
    ]
    extension = sp.Matrix([[0, 0, 1], [1, 0, 0]])
    directions = zip(
        (sp.Matrix([[0, 0], [1, 0]]), sp.eye(2), sp.eye(2)), skew,
        (e1*sp.Matrix([[1, 0]]), sp.zeros(3, 2), sp.zeros(3, 2)),
        (sp.Matrix([[-1, 0], [0, 0]]), sp.zeros(2), sp.zeros(2)),
        (sp.zeros(2, 3), sp.zeros(2, 3), extension),
    )
    second = []
    for index, (quotient, middle, column, corner, edge) in enumerate(directions):
        second.append(sp.BlockMatrix([
            [quotient, sp.zeros(2, 3), sp.zeros(2)],
            [column, middle, sp.zeros(3, 2)],
            [corner, edge, int(index == 1)*sp.eye(2)],
        ]).as_explicit())
    result = terminal_petri_rank(first, second)
    assert result == 36
    return result


def check_hankel_terminal_overlap():
    """Verify the generic dimension of the Hankel adjoint-pair space."""
    moments = (
        (-2, 0, 0, 1, 1, 2, 1),
        (-2, -2, 1, 1, -2, 2, -1),
        (-1, 0, 0, -2, 1, 2, -2),
    )
    entries = sp.symbols('adjoint:15')
    operator = sp.Matrix(5, 3, entries)
    products = [
        sp.Matrix([[row[i+j] for j in range(5)] for i in range(3)])*operator
        for row in moments
    ]
    ranks = []
    for sign in (1, -1):
        equations = [entry for matrix in products for entry in matrix-sign*matrix.T]
        system, _ = sp.linear_eq_to_matrix(equations, entries)
        ranks.append(rank(system))
    assert ranks == [9, 15]
    return ranks


def check_hankel_flag_symmetry_ranks():
    """Verify the symmetric connecting rank and the skew Hom equation rank."""
    moments = (
        (-2, 0, 0, 1, 1, 2, 1),
        (-2, -2, 1, 1, -2, 2, -1),
        (-1, 0, 0, -2, 1, 2, -2),
    )
    relations = sp.Matrix([
        [row[i+j] for j in range(5)] for row in moments for i in range(3)
    ])
    assert rank(relations) == 5
    quotient = sp.Matrix.vstack(*(v.T for v in relations.T.nullspace()))
    partial = [quotient[:, 3*b:3*b+3] for b in range(3)]
    entries = sp.symbols('alternating:12')
    operator = sp.Matrix(4, 3, entries)
    products = [arrow.T*operator for arrow in partial]
    equations = [entry for matrix in products for entry in matrix+matrix.T]
    system, _ = sp.linear_eq_to_matrix(equations, entries)
    alternating_rank = rank(system)
    assert alternating_rank == 12

    first = [sp.Matrix([[row[i+j] for j in range(4)] for i in range(4)]) for row in moments]
    contraction = sum(
        (sp.kronecker_product(a, b) for a, b in zip(first, partial)), sp.zeros(16, 12)
    )
    assert rank(contraction) == 10
    kernel = sp.Matrix.hstack(*contraction.T.nullspace())
    columns = []
    for arrow in first:
        for row in range(4):
            for column in range(row, 4):
                variation = sp.zeros(4)
                variation[row, column] = variation[column, row] = 1
                columns.append(
                    (kernel.T*sp.kronecker_product(arrow, variation)*kernel).reshape(36, 1)
                )
    result = rank(sp.Matrix.hstack(*columns))
    assert result == 18
    return result, alternating_rank


def check_hankel_central_correction():
    """Check the correction and the degree-ten rank pencil over Q."""
    from itertools import combinations

    moments = (
        (-2, 0, 0, 1, 1, 2, 1),
        (-2, -2, 1, 1, -2, 2, -1),
        (-1, 0, 0, -2, 1, 2, -2),
    )
    relations = sp.Matrix([
        [row[i+j] for j in range(5)] for row in moments for i in range(3)
    ])
    quotient = sp.Matrix.vstack(*(v.T for v in relations.T.nullspace()))
    partial = [quotient[:, 3*b:3*b+3] for b in range(3)]
    first = [sp.Matrix([[row[i+j] for j in range(4)] for i in range(4)]) for row in moments]

    entries = sp.symbols('pairing:12')
    pairing = sp.Matrix(3, 4, entries)
    products = [pairing*h for h in partial]
    equations = [entry for matrix in products for entry in matrix-matrix.T]
    system, _ = sp.linear_eq_to_matrix(equations, entries)
    basis = [sp.Matrix(3, 4, list(v)) for v in system.nullspace()]
    assert len(basis) == 3
    v0, v1 = basis[:2]
    assert rank(v0) == 3

    def contraction(block):
        terms = [sp.kronecker_product(n, block*h) for n, h in zip(first, partial)]
        return sum(terms, sp.zeros(4*block.rows, 12))

    a0, a1 = contraction(v0), contraction(v1)
    row = next(sp.eye(4)[i,:] for i in range(4) if v0.col_join(sp.eye(4)[i,:]).det())
    bottom = contraction(row)
    assert rank(a0.col_join(bottom)) == 10
    pivots = list(a0.rref()[1])
    minor0, minor1 = [a.extract(pivots, pivots) for a in (a0, a1)]
    assert minor0.shape == (10, 10) and minor0.det()
    border = bottom[:, pivots]
    correction = border*minor0.inv()*border.T
    assert all(correction[i, j] == correction[k, l]
               for i in range(4) for j in range(4)
               for k in range(4) for l in range(4) if i+j == k+l)
    span = sp.Matrix.hstack(*(n.reshape(16, 1) for n in first))
    assert rank(span.row_join(correction.reshape(16, 1))) == 4

    t = sp.Symbol('t')
    samples = [(j, (minor0+j*minor1).det()) for j in range(11)]
    polynomial = sp.Poly(sp.interpolate(samples, t), t)
    assert polynomial.degree() == 10
    assert sp.gcd(polynomial, polynomial.diff()).degree() == 0
    pencil = v0+t*v1
    minors = [pencil[:, list(columns)].det() for columns in combinations(range(4), 3)]
    assert sp.Poly(sp.gcd_list(minors), t).degree() == 0
    check_rank_nine_evaluation_parametrization(moments, first, partial, basis)
    return [rank(a0), rank(span.row_join(correction.reshape(16, 1))), polynomial.degree()]


def check_rank_nine_evaluation_parametrization(moments, first, partial, pairings):
    """Certify both pointwise ranks of the rational rank-nine parametrization."""
    from itertools import combinations

    def transpose_contraction(degree):
        catalecticants = [
            sp.Matrix([[row[i+j] for j in range(degree+1)] for i in range(7-degree)])
            for row in moments
        ]
        terms = [sp.kronecker_product(a, h.T) for a, h in zip(catalecticants, partial)]
        return sum(terms, sp.zeros(3*(7-degree), 4*(degree+1)))

    assert rank(transpose_contraction(1)) == 8
    kernel = [sp.Matrix(3, 4, list(v)) for v in transpose_contraction(2).nullspace()]
    assert len(kernel) == 3

    def evaluation(row):
        return sp.Matrix.vstack(*(row*operator for operator in kernel))

    def annihilator(matrix):
        return sp.Matrix([(-1)**j*matrix[:, [i for i in range(4) if i != j]].det()
                          for j in range(4)])

    t = sp.Symbol('t')
    pointwise = evaluation(sp.Matrix([[1, t, t**2]]))
    line = annihilator(pointwise)
    assert sp.Poly(sp.gcd_list(list(line)), t).degree() == 0
    infinity = annihilator(evaluation(sp.Matrix([[0, 0, 1]])))
    assert any(infinity)

    def pairing_evaluation(vector):
        return sp.Matrix.hstack(*(pairing*vector for pairing in pairings))

    system = pairing_evaluation(line)
    assert sp.expand(system.det()) == 0
    pairs = list(combinations(range(3), 2))
    minors = [system.extract(rows, columns).det() for rows in pairs for columns in pairs]
    assert sp.Poly(sp.gcd_list(minors), t).degree() == 0
    assert rank(pairing_evaluation(infinity)) == 2

    parameters, = system.subs(t, 0).nullspace()
    pairing = sum((c*v for c, v in zip(parameters, pairings)), sp.zeros(3, 4))
    contraction = sum((sp.kronecker_product(n, pairing*h) for n, h in zip(first, partial)),
                      sp.zeros(12))
    assert rank(pairing) == 3 and rank(contraction) == 9


def check_hankel_nine_border_linear_test():
    """Check the open pencil conditions used for the rank-nine borders."""
    from sympy.polys.matrices import DomainMatrix

    moments = (
        (-2, 0, 0, 1, 1, 2, 1),
        (-2, -2, 1, 1, -2, 2, -1),
        (-1, 0, 0, -2, 1, 2, -2),
    )
    first = [sp.Matrix([[row[i+j] for j in range(4)] for i in range(4)]) for row in moments]
    entries = sp.symbols('border:12')
    operator = sp.Matrix(3, 4, entries)
    x, y = sp.symbols('x y')
    multiplication = sp.Matrix([[x, 0, 0], [y, x, 0], [0, y, x], [0, 0, y]])
    products = [operator*n*multiplication for n in first]
    symmetric, skew = [
        sp.linear_eq_to_matrix(
            [entry for matrix in products for entry in matrix-sign*matrix.T], entries
        )[0] for sign in (1, -1)
    ]
    stacked = symmetric.subs({x: 1, y: 0}).col_join(symmetric.subs({x: 0, y: 1}))
    assert rank(stacked) == 10

    prime = 101
    field = sp.GF(prime)

    def reduce(matrix):
        return DomainMatrix.from_Matrix(matrix).convert_to(field)

    pivot_rows = list(reduce(skew.subs({x: 1, y: 0})).transpose().rref()[1])
    assert len(pivot_rows) == 12 and 18 not in pivot_rows
    alternate_rows = [18, *pivot_rows[1:]]

    def minor_polynomial(rows):
        minor = skew[rows, :]
        polynomial = sp.Poly(0, y, modulus=prime)
        basis = sp.Poly(1, y, modulus=prime)
        for point in range(13):
            value = int(reduce(minor.subs({x: 1, y: point})).det())
            weight = (value-int(polynomial.eval(point)))*pow(int(basis.eval(point)) % prime, -1, prime)
            polynomial += basis*(weight % prime)
            basis *= sp.Poly(y-point, y, modulus=prime)
        return polynomial

    common = sp.gcd(minor_polynomial(pivot_rows), minor_polynomial(alternate_rows))
    assert common.degree() == 0
    assert reduce(skew.subs({x: 0, y: 1})).rank() == 12
    return [rank(stacked), common.degree(), 12]


def check_two_hankel_cross_overlap():
    """Check sharpness of the cross-relation dimension on first-net data."""
    moments = (
        (-12, -24, 16, 32, 0, 0, 0),
        (-22, 80, -8, 0, 32, 0, 0),
        (29, 16, -4, 0, 0, 32, 0),
    )
    basis = sp.Matrix([[2, 0, 0, -2], [1, 0, 2, 1], [2, 2, -1, -1], [-2, 1, 0, 0]])
    first = [sp.Matrix([[row[i+j] for j in range(4)] for i in range(4)]) for row in moments]
    other = [basis.T*n*basis for n in first]
    entries_hankel = sp.symbols('hankel_intersection:7')
    hankel = sp.Matrix(4, 4, lambda i, j: entries_hankel[i+j])
    transformed = basis.T*hankel*basis
    constraints = [transformed[i, j]-transformed[k, l]
                   for i in range(4) for j in range(i, 4)
                   for k in range(i+1, 4) for l in range(k, 4) if i+j == k+l]
    space_map, _ = sp.linear_eq_to_matrix(constraints, entries_hankel)
    assert rank(space_map) == 3

    def twisted_cubic_equations(vector):
        a, b, c, d = vector
        return [a*c-b*b, a*d-b*c, b*d-c*c]

    t = sp.Symbol('t')
    affine_covector = basis.T*sp.Matrix([1, t, t**2, t**3])
    infinity_covector = basis.T*sp.Matrix([0, 0, 0, 1])
    assert sp.Poly(sp.gcd_list(twisted_cubic_equations(affine_covector)), t).degree() == 0
    assert any(twisted_cubic_equations(infinity_covector))
    other_moments = [list(n[0, :])+[n[1, 3], n[2, 3], n[3, 3]] for n in other]
    assert all(n == sp.Matrix([[row[i+j] for j in range(4)] for i in range(4)])
               for n, row in zip(other, other_moments))

    entries = sp.symbols('cross:30')
    left, right = sp.Matrix(5, 3, entries[:15]), sp.Matrix(5, 3, entries[15:])
    equations = []
    for row, other_row in zip(moments, other_moments):
        a = sp.Matrix([[row[i+j] for j in range(5)] for i in range(3)])
        b = sp.Matrix([[other_row[i+j] for j in range(5)] for i in range(3)])
        equations.extend(a*left-(b*right).T)
    system, _ = sp.linear_eq_to_matrix(equations, entries)
    assert rank(system) == 26

    coordinates = sp.symbols('x y z')
    evaluation = sum((x*n for x, n in zip(coordinates, first)), sp.zeros(4))
    determinant = evaluation.det()
    derivatives = [sp.diff(determinant, x) for x in coordinates]
    for x in coordinates:
        other_coordinates = [y for y in coordinates if y != x]
        chart = sp.groebner([d.subs(x, 1) for d in derivatives], *other_coordinates, modulus=101)
        assert list(chart) == [1]
    return [rank(system), 30-rank(system)]


def check_rank_nine_common_point_gluing():
    """Exclude gluing at the sole common evaluation of two Hankel structures."""
    moments = (
        (12, 16, -55, -28, -12, 12, -36),
        (12, -24, 51, 60, 36, 36, 36),
        (12, 56, -65, -20, -12, 36, -12),
    )
    change = sp.Matrix([[1, 0, 0, 0], [-2, 0, -2, 2], [2, 2, 0, 0], [1, -1, 1, -2]])
    entries = sp.symbols('marked_hankel:7')
    universal = sp.Matrix(4, 4, lambda i, j: entries[i+j])
    transformed = change.T*universal*change
    constraints = [transformed[0, 2]-transformed[1, 1],
                   transformed[0, 3]-transformed[1, 2],
                   transformed[1, 3]-transformed[2, 2]]
    constraint_matrix, _ = sp.linear_eq_to_matrix(constraints, entries)
    assert rank(constraint_matrix) == 3
    first = [sp.Matrix([[m[i+j] for j in range(4)] for i in range(4)]) for m in moments]
    other = [change.T*n*change for n in first]
    other_moments = [list(n[0, :])+[n[1, 3], n[2, 3], n[3, 3]] for n in other]
    assert all(n == sp.Matrix([[m[i+j] for j in range(4)] for i in range(4)])
               for n, m in zip(other, other_moments))

    def curve_equations(vector):
        a, b, c, d = vector
        return [a*c-b*b, a*d-b*c, b*d-c*c]

    t = sp.Symbol('t')
    common = sp.Poly(sp.gcd_list(curve_equations(change.T*sp.Matrix([1, t, t**2, t**3]))), t)
    assert common.degree() == 1 and common.eval(0) == 0
    assert any(curve_equations(change.T*sp.Matrix([0, 0, 0, 1])))

    def correction(rows, coordinate_basis, other_coordinate_basis):
        relations = sp.Matrix([[m[i+j] for j in range(5)] for m in rows for i in range(3)])
        quotient = sp.Matrix.vstack(*(v.T for v in relations.T.nullspace()))
        assert quotient.shape == (4, 9)
        flag = [quotient[:, 3*b:3*b+3] for b in range(3)]
        catalecticants = [sp.Matrix([[m[i+j] for j in range(3)] for i in range(5)]) for m in rows]
        degree_two = sum((sp.kronecker_product(a, h.T) for a, h in zip(catalecticants, flag)),
                         sp.zeros(15, 12))
        degree_two_kernel = degree_two.nullspace()
        evaluated = sp.Matrix.vstack(*(v[:4, :].T for v in degree_two_kernel))
        assert evaluated.shape == (3, 4) and rank(evaluated) == 3
        line, = evaluated.nullspace()

        entries = sp.symbols('common_pairing:12')
        operator = sp.Matrix(3, 4, entries)
        equations = list(operator*line)
        for h in flag:
            equations.extend(operator*h-(operator*h).T)
        pairing_matrix, _ = sp.linear_eq_to_matrix(equations, entries)
        vector, = pairing_matrix.nullspace()
        pairing = sp.Matrix(3, 4, list(vector))
        assert rank(pairing) == 3
        row = next(sp.eye(4)[i, :] for i in range(4)
                   if pairing.col_join(sp.eye(4)[i, :]).det())
        diagonal = sum((sp.kronecker_product(n, pairing*h) for n, h in zip(first, flag)),
                       sp.zeros(12))
        border = sum((sp.kronecker_product(n, row*h) for n, h in zip(first, flag)), sp.zeros(4, 12))
        pivots = list(diagonal.rref()[1])
        assert len(pivots) == 9 and rank(diagonal.col_join(border)) == 10
        assert border[1:, :]*sp.Matrix.hstack(*diagonal.nullspace()) == sp.zeros(3, 3)
        reduced_border = border[1:, pivots]
        inverse_correction = reduced_border*diagonal.extract(pivots, pivots).inv()*reduced_border.T

        coordinate_change = pairing.col_join(row).inv()
        lifts = [sp.Matrix(3, 4, list(v))*coordinate_change for v in degree_two_kernel]
        central = sp.Matrix.hstack(*(v[:, 3] for v in lifts))
        assert central[0, :] == sp.zeros(1, 3)
        selected = list(central.rref()[1])
        lift_basis = sp.Matrix.hstack(*(lifts[j][:, :3].reshape(9, 1) for j in selected))
        lifted = lift_basis*central[1:, selected].inv()
        v0, v1 = lifted[:, 0], lifted[:, 1]
        zero = sp.zeros(3, 1)
        cubic = v0.col_join(zero).row_join(zero.col_join(v0)).row_join(zero.col_join(v1))
        first_side = sp.kronecker_product(coordinate_basis, sp.eye(3))
        central_side = coordinate_basis[1:, 1:]
        assert -central_side.T*border[1:, :]*first_side*cubic == (
            central_side.T*inverse_correction*central_side
        )
        # Evaluate the quartic obstruction without a Schur inverse.
        other_basis = central_side.inv()*other_coordinate_basis
        other_points = sp.Matrix([[1, t, t**2]])*other_basis
        quartic = sp.Poly(other_points[0]*other_points[2]-other_points[1]**2, t)
        first_lift = sp.Matrix([[1, t, t**2]])*v0.reshape(3, 3)
        second_lift = sp.Matrix([[1, t, t**2]])*v1.reshape(3, 3)
        difference = t*first_lift-second_lift

        def evaluate(moment, polynomial):
            return sum(coefficient*moment[power[0]]
                       for power, coefficient in sp.Poly(polynomial, t).terms())

        kernel_vector = sp.zeros(4, 1)
        for moment, h in zip(rows, flag):
            assert evaluate(moment, t**2*quartic.as_expr()) == 0
            vector = sp.Matrix([
                evaluate(moment, quartic.as_expr())*s0
                + evaluate(moment, t*quartic.as_expr())*sp.expand(lift).coeff(t, 1)
                + quartic.eval(0)*evaluate(moment, delta)
                for s0, lift, delta in zip(second_lift.subs(t, 0), second_lift, difference)
            ])
            kernel_vector += h*vector
        assert pairing*kernel_vector == sp.zeros(3, 1)
        adapted = central_side.T*inverse_correction*central_side
        assert - (row*kernel_vector)[0] == sum(
            quartic.nth(i)*adapted[min(i, 2), max(i-2, 0)] for i in range(5)
        )
        return inverse_correction

    central_change = change[1:, 1:]
    left = correction(moments, sp.eye(4), central_change)
    right = correction(other_moments, change, sp.eye(3))
    left_in_other = central_change.T*left*central_change
    assert left_in_other[0, 2] != left_in_other[1, 1]
    assert right[0, 2] != right[1, 1]
    span = sp.Matrix.hstack(*(n[1:, 1:].reshape(9, 1) for n in first))
    assert rank(span) == 3 and rank(span.row_join(left.reshape(9, 1)).row_join(right.reshape(9, 1))) == 5

    # The correction-annihilating quartic is the ramification member in this example.
    central_moments = sp.Matrix([m[2:] for m in other_moments])
    adapted_right = central_change.T*right*central_change
    correction_moments = sp.Matrix([[adapted_right[0, 0], adapted_right[0, 1], adapted_right[0, 2],
                                     adapted_right[1, 2], adapted_right[2, 2]]])
    g_vector, = central_moments.col_join(correction_moments).nullspace()
    g = sum(k*t**i for i, k in enumerate(g_vector))
    h_vector = next(v for v in central_moments.nullspace() if sp.Matrix.hstack(g_vector, v).rank() == 2)
    h = sum(k*t**i for i, k in enumerate(h_vector))
    h += 2*g
    assert sp.degree(g, t) == sp.degree(h, t) == 4 and g.subs(t, 0) and h.subs(t, 0)
    assert all(sp.degree(sp.gcd(f, sp.diff(f, t)), t) == 0 for f in (g, h, g+h))
    assert sp.degree(sp.gcd(g, h), t) == 0
    u, free = central_moments.gauss_jordan_solve(sp.Matrix([m[1] for m in other_moments]))
    u = sum(k.subs(dict.fromkeys(free, 0))*t**i for i, k in enumerate(u))

    def residue_sum(numerator, denominator):
        reduced = sp.rem(numerator*sp.invert(denominator, h, t), h, t)
        return sp.Poly(reduced, t).nth(3)/sp.Poly(h, t).LC()

    a0, a1, a2 = [-residue_sum((t*u-1)*t**max(k-1, 0), g*t**int(k == 0))
                  for k in range(3)]
    for quartic in (g, g+h):
        reduced = sp.rem((t*u-1)*sp.invert(t*h, quartic, t), quartic, t)
        b0, b1, b2 = [sp.Poly(sp.rem(t**k*reduced, quartic, t), t).nth(3)/sp.Poly(quartic, t).LC()
                      for k in range(3)]
        linear_test = quartic.subs(t, 0)*(a0*a2-a1*a1)+a2/h.subs(t, 0)
        assert quartic.subs(t, 0)*(b0*b2-b1*b1) == linear_test
        assert (linear_test == 0) == (quartic == g)
        if quartic == g:
            assert b1 or b2
            assert b0 == 0 or g.subs(t, b1/b0) != 0

    coordinates = sp.symbols('x y z')
    determinant = sum((x*n for x, n in zip(coordinates, first)), sp.zeros(4)).det()
    for x in coordinates:
        others = [y for y in coordinates if y != x]
        chart = sp.groebner([sp.diff(determinant, y).subs(x, 1) for y in coordinates],
                            *others, modulus=101)
        assert list(chart) == [1]
    return [common.degree(), rank(span), 5]


def check_rank_nine_lift_line():
    """Compute constant correction directions over the rational function field."""
    from sympy.polys.matrices import DomainMatrix

    u = sp.Symbol('u')
    moments = (
        (12+u, 16, -55, -28, -12, 12, -36),
        (12, -24, 51, 60, 36, 36, 36),
        (12, 56, -65, -20, -12, 36, -12),
    )
    change = sp.Matrix([[1, 0, 0, 0], [-2, 0, -2, 2], [2, 2, 0, 0], [1, -1, 1, -2]])
    first = [sp.Matrix([[m[i+j] for j in range(4)] for i in range(4)]) for m in moments]
    other = [change.T*n*change for n in first]
    other_moments = [list(n[0, :])+[n[1, 3], n[2, 3], n[3, 3]] for n in other]
    field = sp.QQ.frac_field(u)

    def over_field(matrix):
        return DomainMatrix.from_Matrix(matrix).convert_to(field)

    def polynomial_kernel(matrix):
        result = []
        for row in over_field(matrix).nullspace().to_Matrix().tolist():
            fractions = [sp.fraction(sp.cancel(value)) for value in row]
            denominator = sp.lcm_list([b for _, b in fractions])
            cleared = [sp.cancel(denominator*a/b) for a, b in fractions]
            divisor = sp.gcd_list(cleared)
            result.append([sp.cancel(value/divisor) for value in cleared])
        return result

    def correction(rows):
        relations = sp.Matrix([[m[i+j] for j in range(5)] for m in rows for i in range(3)])
        quotient = sp.Matrix(polynomial_kernel(relations.T))
        assert quotient.shape == (4, 9)
        flag = [quotient[:, 3*b:3*b+3] for b in range(3)]
        catalecticants = [sp.Matrix([[m[i+j] for j in range(3)] for i in range(5)]) for m in rows]
        degree_two = sum((sp.kronecker_product(a, h.T) for a, h in zip(catalecticants, flag)),
                         sp.zeros(15, 12))
        evaluated = sp.Matrix([v[:4] for v in polynomial_kernel(degree_two)])
        assert evaluated.shape == (3, 4)
        line, = polynomial_kernel(evaluated)

        entries = sp.symbols('lift_pairing:12')
        operator = sp.Matrix(3, 4, entries)
        equations = list(operator*sp.Matrix(line))
        for h in flag:
            equations.extend(operator*h-(operator*h).T)
        system, _ = sp.linear_eq_to_matrix(equations, entries)
        vector, = polynomial_kernel(system)
        pairing = sp.Matrix(3, 4, vector)
        at_origin = pairing.subs(u, 0)
        row = next(sp.eye(4)[i, :] for i in range(4)
                   if at_origin.col_join(sp.eye(4)[i, :]).det())
        diagonal = sum((sp.kronecker_product(n, pairing*h) for n, h in zip(first, flag)),
                       sp.zeros(12))
        border = sum((sp.kronecker_product(n, row*h) for n, h in zip(first, flag)), sp.zeros(4, 12))
        pivots = list(diagonal.subs(u, 0).rref()[1])
        assert len(pivots) == 9 and over_field(diagonal).rank() == 9
        assert over_field(diagonal.col_join(border)).rank() == 10
        assert over_field(diagonal.col_join(border[1:, :])).rank() == 9
        reduced_border = over_field(border[1:, pivots])
        inverse = over_field(diagonal.extract(pivots, pivots)).inv()
        return (reduced_border*inverse*reduced_border.transpose()).to_Matrix()

    span = sp.Matrix.hstack(*(n[1:, 1:].reshape(9, 1) for n in first))
    annihilator = sp.Matrix.vstack(*(v.T for v in span.T.nullspace()))
    directions = []
    for rows in (moments, other_moments):
        image = annihilator*correction(rows).reshape(9, 1)
        pivot = next(value for value in image if value)
        directions.append([sp.cancel(value/pivot) for value in image])
    assert directions == [[0, 0, 1, 0, 1, 0], [0, 1, -1, 0, -1, -4]]
    return directions


def terminal_petri_rank(first, second):
    from sympy.polys.matrices import DomainMatrix

    contraction = sum(
        (sp.kronecker_product(arrow, evaluation) for arrow, evaluation in zip(first, second)),
        sp.zeros(28),
    )
    source = sp.Matrix.hstack(*contraction.nullspace())
    target = sp.Matrix.vstack(*(vector.T for vector in contraction.T.nullspace()))
    assert source.shape == (28, 8) and target.shape == (8, 28)
    columns = []
    for arrow in first:
        for row in range(7):
            for column in range(7):
                variation = sp.zeros(7)
                variation[row, column] = 1
                columns.append(
                    (target*sp.kronecker_product(arrow, variation)*source).reshape(64, 1)
                )
    petri = DomainMatrix.from_Matrix(sp.Matrix.hstack(*columns)).to_field()
    return petri.rank()


def check_rank_three_quadratic_system_first():
    """Check the first connecting map of the six-by-five coefficient net."""
    Kx = sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]])
    Ky = sp.Matrix([[0, 0, -1], [0, 0, 0], [1, 0, 0]])
    Kz = sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]])
    U = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 0], [0, 0, 1], [0, 0, 0]])
    V = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 0], [0, 0, 1]])
    B, X, Y = [(K*U.T).col_join(K*V.T) for K in (Kz, Kx, Ky)]

    def contraction(B, X, Y):
        zero = sp.zeros(B.rows, B.cols)
        return sp.BlockMatrix([[zero, Y, -X], [-Y, zero, B], [X, -B, zero]]).as_explicit()

    a, b, c = sp.symbols('a b c')
    transpose_kernel = contraction(B.T, X.T, Y.T).nullspace()
    values = [
        ((a*X.T+b*Y.T)*v[6:12, 0]+c*Y.T*v[12:18, 0])[3:5, 0]
        for v in (transpose_kernel[0], transpose_kernel[2])
    ]
    assert values == [sp.Matrix([b, -2*a]), sp.Matrix([-2*c, b])]

    h0, h1, h2, h3 = sp.symbols('h0:4')
    Cx = sp.Matrix([-h1/2, -2*h3, 0, h0, h1, 0])
    Cy = sp.Matrix([0, h2, 0, 0, h3, 0])
    corner = contraction(sp.zeros(6, 1), Cx, Cy)
    core = contraction(B, X, Y)
    lift = sp.Matrix.hstack(*(core.gauss_jordan_solve(-corner[:, i])[0] for i in range(3)))
    projector = sp.Matrix.vstack(*(v.T for v in B.T.nullspace()))
    connecting = projector*((a*X+b*Y)*lift[5:10, :]+c*Y*lift[10:15, :]
                           +(a*Cx+b*Cy)*sp.eye(3)[1, :]+c*Cy*sp.eye(3)[2, :])
    d1 = a*h1/2+b*h3-c*h2
    d2 = -a*h0-b*h1/2-c*h3
    assert connecting.applyfunc(sp.expand) == sp.Matrix([[d1, 0, 0], [0, d1, d2], [d2, 0, 0]])

    column_embedding = sp.eye(6).col_join(sp.zeros(12, 6))
    lifts = column_embedding.row_join(core).nullspace()
    expected_inputs = (0, 3, 1, 4)
    assert [vector[:6, 0] for vector in lifts] == [sp.eye(6)[:, i] for i in expected_inputs]
    values = [projector*(Y*vector[11:16, 0]+vector[:6, 0]) for vector in lifts]
    assert all(value.is_zero_matrix for value in values[:3])
    assert not values[3].is_zero_matrix
    return 2


def check_rank_three_quadratic_five_rows():
    """Verify the five-row contraction ranks and the special first maps."""
    x, y, z, u, v, w = sp.symbols('x y z u v w')
    left, right = (x, y, z), (u, v, w)
    monomials = [(i, j, 2-i-j) for i in range(3) for j in range(3-i)]
    for form, expected_rank in ((x*u+z*v, 15), (x*v+z*u, 14)):
        arrows = []
        for i, j in ((1, 2), (2, 0), (0, 1)):
            product = sp.Poly(form*(left[i]*right[j]-left[j]*right[i]), *left, *right)
            arrows.append(sp.Matrix(6, 6, lambda a, b: product.coeff_monomial(
                monomials[a]+monomials[b])))
        X, Y, B = arrows
        zero = sp.zeros(6)
        contraction = sp.BlockMatrix([[zero, Y, -X], [-Y, zero, B], [X, -B, zero]])
        assert contraction.as_explicit().rank() == expected_rank

    U = sp.Matrix([[1, 0], [0, 1], [0, 0]])
    V = sp.Matrix([[0, 0], [1, 0], [0, 1]])
    H = sp.Matrix([[0, 1], [2, 0]])
    B = sp.diag(U*H*V.T-V*H*U.T, sp.zeros(2))
    X = sp.BlockMatrix([[sp.zeros(3), V*H], [-H*V.T, sp.zeros(2)]]).as_explicit()
    Y = sp.BlockMatrix([[sp.zeros(3), -U*H], [H*U.T, sp.zeros(2)]]).as_explicit()
    zero = sp.zeros(5)
    contraction = sp.BlockMatrix([[zero, Y, -X], [-Y, zero, B], [X, -B, zero]]).as_explicit()
    assert contraction.rank() == 13
    alpha, eta, gamma = sp.symbols('alpha eta gamma')
    # Transposing the arrows negates the transpose of the contraction.
    source = contraction.nullspace()[0]
    value = ((alpha*X+eta*Y)*source[5:10, 0]+gamma*Y*source[10:15, 0])[3:5, 0]
    assert value == sp.Matrix([-eta, 2*alpha])
    source = contraction.T.nullspace()[0]
    value = ((alpha*X.T+eta*Y.T)*source[5:10, 0]+gamma*Y.T*source[10:15, 0])[3:5, 0]
    assert value == sp.Matrix([-2*gamma, eta])
    return [15, 14, 13]


def check_rank_three_higher_system_left_quadratic():
    """Check the coefficient nets and allowed extra rows for cubic right systems."""
    x, y, z, u, v, w = sp.symbols('x y z u v w')
    left, right = (x, y, z), (u, v, w)

    def monomials(degree):
        return [(i, j, degree-i-j) for i in range(degree+1) for j in range(degree-i+1)]

    def contraction(X, Y, B):
        zero = sp.zeros(B.rows, B.cols)
        return sp.BlockMatrix([[zero, Y, -X], [-Y, zero, B], [X, -B, zero]]).as_explicit()

    for form in (z*u*v-x*u**2+y*v**2, z*u**2+y*u*v+x*v**2):
        arrows = []
        for i, j in ((1, 2), (2, 0), (0, 1)):
            polynomial = sp.Poly(form*(left[i]*right[j]-left[j]*right[i]), *left, *right)
            arrows.append(sp.Matrix(6, 10, lambda a, b: polynomial.coeff_monomial(
                monomials(2)[a]+monomials(3)[b])))
        assert sp.Matrix.hstack(*arrows).rank() == 6
        rows = sp.Matrix.vstack(*arrows)
        basis = sp.Matrix.hstack(*rows.T.columnspace()).T
        assert basis.rows == 6
        indices = list(rows.rref()[1])
        change = basis[:, indices].inv()
        X, Y, B = [arrow[:, indices]*change for arrow in arrows]
        core = contraction(X, Y, B)
        assert B.rank() == 3 and core.rank() == 17

        right_monomials = sp.Matrix([u**i*v**j*w**k for i, j, k in monomials(3)])
        kernel_entries = basis*right_monomials
        coefficients = sp.symbols('e:18')
        Ez, Ex, Ey = [sp.Matrix(1, 6, coefficients[i:i+6]) for i in (0, 6, 12)]
        syzygy = ((Ez*w+Ex*u+Ey*v)*kernel_entries)[0]
        equations = sp.Poly(syzygy, u, v, w).coeffs()
        equations.extend(list(Ez*sp.Matrix.hstack(*B.nullspace())))
        equations.extend(list(contraction(Ex, Ey, Ez)*sp.Matrix.hstack(*core.nullspace())))
        constraint = sp.linear_eq_to_matrix(equations, coefficients)[0]
        assert 18-constraint.rank() == 6
    return 2


def check_rank_three_cubic_system_projection():
    """Check rank and admissible relation lines in the abstract eight-row net."""
    x, y, z, u, v, w = sp.symbols('x y z u v w')
    left, right = (x, y, z), (u, v, w)

    def monomials(degree):
        return [(i, j, degree-i-j) for i in range(degree+1) for j in range(degree-i+1)]

    forms = ((u*v, -x*u**2+y*v**2), (u**2, y*u*v+x*v**2))
    for index, (P, h0) in enumerate(forms):
        arrows = []
        for i, j in ((1, 2), (2, 0), (0, 1)):
            determinant_coefficient = left[i]*right[j]-left[j]*right[i]
            linear_rows = sp.Poly(P*determinant_coefficient, *left, *right)
            quadratic_rows = sp.Poly(h0*determinant_coefficient, *left, *right)
            arrows.append(sp.Matrix(3, 10, lambda a, b: linear_rows.coeff_monomial(
                monomials(1)[a]+monomials(3)[b])).col_join(
                sp.Matrix(5, 10, lambda a, b: quadratic_rows.coeff_monomial(
                    monomials(2)[a+1]+monomials(3)[b]))))
        X, Y, B = arrows
        zero = sp.zeros(8, 10)
        contraction = sp.BlockMatrix([[zero, B, -Y], [-B, zero, X], [Y, -X, zero]]).as_explicit()
        assert contraction.rank() == 20
        target = sp.Matrix.vstack(*(v.T for v in contraction.T.nullspace()))
        coordinates = sp.symbols('r:8')
        relation = sp.kronecker_product(sp.eye(3), sp.Matrix(coordinates))
        constraints = sp.linear_eq_to_matrix(list(target*relation), coordinates)[0]
        assert constraints.nullspace() == [sp.eye(8)[:, 6+index]]
    return 2


def check_rank_three_five_row_invertible_corner():
    """Check the complementary syzygies and the nonalternating correction."""
    x, y, z, u, v, w = sp.symbols('x y z u v w')
    left, right = (x, y, z), (u, v, w)
    left_forms = (x*x, x*z, z*z, x*y, y*z)
    right_forms = (u*u, u*v, v*v, u*w, v*w)
    arrows = []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        polynomial = sp.Poly((x*u+z*v)*(left[i]*right[j]-left[j]*right[i]), *left, *right)
        arrows.append(sp.Matrix(5, 5, lambda a, b: polynomial.coeff_monomial(
            left_forms[a]*right_forms[b])))

    def contraction(B, X, Y):
        zero = sp.zeros(B.rows, B.cols)
        return sp.BlockMatrix([[zero, Y, -X], [-Y, zero, B], [X, -B, zero]]).as_explicit()

    e1, e2 = (sp.eye(5)[:, i] for i in range(2))
    row = (sp.zeros(1, 5), -e2.T, e1.T)
    column = (-e1, e2, sp.zeros(5, 1))
    assert sp.Matrix.hstack(*arrows).col_join(sp.Matrix.hstack(*row)).rank() == 6
    transposed_rows = sp.Matrix.hstack(*(arrow.T for arrow in arrows))
    assert transposed_rows.col_join(sp.Matrix.hstack(*(arrow.T for arrow in column))).rank() == 6
    correction = contraction(*row)*contraction(*arrows).inv()*contraction(*column)
    assert correction == sp.Matrix([[0, 0, 1], [0, -2, 0], [0, 0, 0]])
    return 2


def check_rank_three_five_row_rank_thirteen_outer():
    """Check the residual maps for the two complementary quadratic syzygies."""
    U = sp.Matrix([[1, 0], [0, 1], [0, 0]])
    V = sp.Matrix([[0, 0], [1, 0], [0, 1]])
    H = sp.Matrix([[0, 1], [2, 0]])
    B = sp.diag(U*H*V.T-V*H*U.T, sp.zeros(2))
    X = sp.BlockMatrix([[sp.zeros(3), V*H], [-H*V.T, sp.zeros(2)]]).as_explicit()
    Y = sp.BlockMatrix([[sp.zeros(3), -U*H], [H*U.T, sp.zeros(2)]]).as_explicit()

    def contraction(B, X, Y):
        zero = sp.zeros(B.rows, B.cols)
        return sp.BlockMatrix([[zero, Y, -X], [-Y, zero, B], [X, -B, zero]]).as_explicit()

    core = contraction(B, X, Y)
    e4, e5 = sp.eye(5)[:, 3], sp.eye(5)[:, 4]
    row = (sp.zeros(1, 5), -e5.T, e4.T)
    column = tuple(arrow.T for arrow in row)
    right = contraction(*row)*sp.Matrix.hstack(*core.nullspace())
    left = sp.Matrix.vstack(*(v.T for v in core.T.nullspace()))*contraction(*column)
    assert right.rank() == left.rank() == 2
    assert right.T.nullspace() == [sp.eye(3)[:, 1]]
    assert left.nullspace() == [sp.eye(3)[:, 2]]
    bottom = (sp.zeros(2), sp.Matrix([[0, 1], [0, 0]]), sp.Matrix([[0, 0], [1, 0]]))
    arrows = [
        sp.BlockMatrix([[A, c.row_join(sp.zeros(5, 1))],
                        [r.col_join(sp.zeros(1, 5)), W]]).as_explicit()
        for A, r, c, W in zip((B, X, Y), row, column, bottom)
    ]
    assert contraction(*arrows).rank() == 18

    # Mixed spans: lift the x-supported quotient kernel through the core.
    projection = sp.Matrix.vstack(*(v.T for v in B.T.nullspace()))
    embedding = sp.eye(5).col_join(sp.zeros(10, 5))
    equations = embedding.row_join(core).col_join(
        sp.zeros(2, 15).row_join(projection*Y))
    possible_columns = sp.Matrix.hstack(*(v[:5, 0] for v in equations.nullspace()))
    assert possible_columns.columnspace() == [
        2*sp.eye(5)[:, 1], sp.eye(5)[:, 0], 2*sp.eye(5)[:, 2]]
    lift = sp.zeros(10, 1).col_join(e4/2)
    assert core*lift == -embedding*sp.eye(5)[:, 2]
    assert all(v[13] == 0 for v in core.nullspace())
    assert (row[2]*lift[10:15, 0])[0] == sp.Rational(1, 2)
    return 18


def check_rank_three_triangular_terminal():
    """Compute the four extension spaces and the last terminal Petri rank."""
    U = sp.Matrix([[1, 0], [0, 1], [0, 0]])
    V = sp.Matrix([[0, 0], [1, 0], [0, 1]])
    H = sp.Matrix([[0, 1], [2, 0]])
    B = sp.diag(U*H*V.T-V*H*U.T, sp.zeros(2))
    X = sp.BlockMatrix([[sp.zeros(3), V*H], [-H*V.T, sp.zeros(2)]]).as_explicit()
    Y = sp.BlockMatrix([[sp.zeros(3), -U*H], [H*U.T, sp.zeros(2)]]).as_explicit()

    def contraction(B, X, Y):
        zero = sp.zeros(B.rows, B.cols)
        return sp.BlockMatrix([[zero, Y, -X], [-Y, zero, B], [X, -B, zero]]).as_explicit()

    def unit(row, column):
        entry = sp.zeros(5, 2)
        entry[row, column] = 1
        return entry

    zero = sp.zeros(5, 2)
    e = sp.symbols('e:10')
    E = sp.Matrix(5, 2, e)
    projection = sp.Matrix.vstack(*(v.T for v in B.T.nullspace()))
    for sub in (True, False):
        for nilpotent in (False, True):
            M = sp.Matrix([[0, int(nilpotent)], [0, 0]])
            if sub:
                inputs = sp.zeros(2).col_join(sp.eye(2)).col_join(M)
                lift = sp.Matrix(15, 2, sp.symbols('t:30'))
                equations = list(contraction(B, X, Y)*lift+contraction(zero, zero, E)*inputs)
                equations.extend(list(projection*(Y*lift[10:15, :]+E*M)))
                gauge = [Y*S-X*S*M for S in (unit(i, j) for i in (3, 4) for j in range(2))]
                representatives = [unit(2, 0), unit(2, 1)]
            else:
                inputs = sp.Matrix.hstack(*contraction(B.T, X.T, Y.T).nullspace())
                lift = sp.Matrix(6, 2, sp.symbols('t:12'))
                equations = list(contraction(sp.zeros(2), M.T, sp.eye(2))*lift
                                 + contraction(zero.T, E.T, zero.T)*inputs)
                equations.extend(list(M.T*lift[2:4, :]+E.T*inputs[5:10, :]))
                gauge = [X*S-Y*S*M for S in (unit(i, j) for i in (3, 4) for j in range(2))]
                representatives = [unit(4, 1)] if nilpotent else [unit(4, 0), unit(4, 1)]
            constraints = sp.linear_eq_to_matrix(equations, list(e)+list(lift))[0]
            allowed = sp.Matrix.hstack(*(v[:10, 0] for v in constraints.nullspace()))
            quotient_basis = sp.Matrix.hstack(*(sp.Matrix(list(v)) for v in gauge+representatives))
            assert quotient_basis.rank() == 4+len(representatives)
            assert allowed.rank() == quotient_basis.row_join(allowed).rank() == quotient_basis.rank()

    skew = (
        sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]]),
        sp.Matrix([[0, 0, -1], [0, 0, 0], [1, 0, 0]]),
        sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]]),
    )
    first = [
        arrow.row_join(sp.zeros(3, 1)).col_join(sp.Matrix([row]))
        for arrow, row in zip(skew, ((0, 0, 0, 1), (0, 0, 0, 0), (0, 0, 1, 0)))
    ]
    second = [
        arrow.row_join(extension).col_join(sp.zeros(2, 5).row_join(quotient))
        for arrow, extension, quotient in zip(
            (B, X, Y), (zero, zero, unit(2, 0)), (sp.zeros(2), sp.eye(2), M))
    ]
    total = sum((sp.kronecker_product(a, b) for a, b in zip(first, second)), sp.zeros(28))
    assert total.rank() == 20
    source = sp.Matrix.hstack(*total.nullspace())
    target = sp.Matrix.vstack(*(v.T for v in total.T.nullspace()))
    petri = []
    for arrow in first:
        for i in range(7):
            for j in range(7):
                variation = sp.eye(7)[:, i]*sp.eye(7)[j, :]
                petri.append((target*sp.kronecker_product(arrow, variation)*source).reshape(64, 1))
    assert sp.Matrix.hstack(*petri).rank() == 37
    return 37


def check_linear_bezout_scalar_six_span_terminal():
    """Compute the terminal obstruction for the scalar outer three-space."""
    from sympy.polys.matrices import DomainMatrix

    m = sp.Symbol('m')
    skew = (
        sp.Matrix([[0, 0, 0], [0, 0, 1], [0, -1, 0]]),
        sp.Matrix([[0, 0, -1], [0, 0, 0], [1, 0, 0]]),
        sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]]),
    )
    e1, e2, e3 = (sp.eye(3)[:, index] for index in range(3))
    zero = sp.zeros(3)
    zero_column = sp.zeros(3, 1)
    first = [
        arrow.row_join(zero_column).col_join(sp.Matrix([row]))
        for arrow, row in zip(skew, ((0, 0, 0, 1), (0, 0, 0, 0), (0, -m, 1, 0)))
    ]
    second = [
        sp.BlockMatrix([
            [sp.Matrix([[scalar]]), sp.zeros(1, 3), sp.zeros(1, 3)],
            [column, middle, zero],
            [corner, extension, lower],
        ]).as_explicit().T
        for scalar, column, middle, corner, extension, lower in zip(
            (0, 1, m), (zero_column, zero_column, m*e3), skew,
            (e1, zero_column, zero_column), (-e2*e3.T-e1*e1.T, zero, e3*e3.T),
            (zero, sp.eye(3), zero))
    ]
    total = sum((sp.kronecker_product(a, b) for a, b in zip(first, second)), sp.zeros(28))
    source = sp.Matrix.hstack(*total.nullspace())
    target = sp.Matrix.vstack(*(v.T for v in total.T.nullspace()))
    assert source.shape == (28, 8) and target.shape == (8, 28)
    petri = []
    for arrow in first:
        for i in range(7):
            for j in range(7):
                variation = sp.eye(7)[:, i]*sp.eye(7)[j, :]
                petri.append((target*sp.kronecker_product(arrow, variation)*source).reshape(64, 1))
    rank = DomainMatrix.from_Matrix(sp.Matrix.hstack(*petri)).to_field().rank()
    assert rank == 39
    return rank


def main(rational=False):
    beta, n2, point, other, n4 = data()
    x, y, z = sp.symbols('x y z')
    weights = [1, 2, 3, 5, 7, 11, 13]
    lines = [x + i*y + i*i*z for i in range(7)]
    polynomial = sp.expand(sp.prod(lines) + z*sum(
        weights[i]*sp.prod(lines[j] for j in range(7) if j != i)
        for i in range(7)))
    pencil = sum((c*m for c, m in zip([x, y, z], beta)), sp.zeros(7))
    assert sp.expand(pencil.det(method='domain-ge')-polynomial) == 0
    for coordinate in [x, y, z]:
        variables = [v for v in [x, y, z] if v != coordinate]
        derivatives = [sp.diff(polynomial, v).subs(coordinate, 1)
                       for v in [x, y, z]]
        options = {'domain': sp.QQ} if rational else {'modulus': 101}
        basis = sp.groebner(derivatives, *variables, **options)
        assert list(basis) == [1]

    kappa2 = sum((sp.kronecker_product(a, b) for a, b in zip(n2, beta)),
                 sp.zeros(14))
    assert rank(kappa2) == 8
    point_ranks = [rank(sum((p[b]*beta[b] for b in range(3)), sp.zeros(7)))
                   for p in [point, other]]
    assert point_ranks == [6, 6]
    kappa4 = sum((sp.kronecker_product(a, b) for a, b in zip(n4, beta)),
                 sp.zeros(28))
    assert rank(kappa4) == 20

    h = sp.Matrix(4, 4, sp.symbols('h0:16'))
    g = sp.Matrix(4, 4, sp.symbols('g0:16'))
    endomorphism = sp.linear_eq_to_matrix(
        [entry for matrix in n4 for entry in g*matrix-matrix*h],
        list(h)+list(g))[0]
    assert rank(endomorphism) == 29
    end_dimension = 32-rank(endomorphism)
    assert end_dimension == 3
    assert rank(sp.Matrix.vstack(*n4)) == 4
    kernel = sp.Matrix.hstack(*kappa4.nullspace())
    cokernel = sp.Matrix.hstack(*kappa4.T.nullspace()).T
    petri_columns = []
    for arrow in range(3):
        for i in range(4):
            for j in range(4):
                delta = sp.zeros(4)
                delta[i, j] = 1
                petri_columns.append(sp.Matrix(list(
                    cokernel*sp.kronecker_product(delta, beta[arrow])*kernel)))
    petri_rank = rank(sp.Matrix.hstack(*petri_columns))
    assert petri_rank == 17
    print(json.dumps({
        'smoothness_field': 'Q' if rational else 'F_101',
        'smooth_septic_over_Q': True,
        'characteristic_zero_reason':
            'direct Jacobian ideals' if rational else
            'the projective singular locus has closed image in Spec Z',
        'weights': weights,
        'kappa_ranks': [8, 6, 6],
        'kappa_total_rank': 20,
        'first_net_polystable_partition': [2, 1, 1],
        'first_net_endomorphism_dimension': end_dimension,
        'initial_epsilon1_rank': 16-end_dimension,
        'initial_Ext1_dimension': end_dimension-1,
        'initial_epsilon2_rank': petri_rank,
        'initial_Ext2_dimension': 32-(16-end_dimension)-petri_rank,
        'cross_extension_checks': check_septic_cross_extensions(),
        'rank_three_extension_witness': check_rank_three_extension_witness(),
        'maximal_double_embedding_tangent_ranks_F101': check_maximal_double_embedding_fibers(),
        'positive_two_three_flag_tangent_ranks_Q': check_positive_two_three_flag_tangents(),
        'positive_three_four_flag_tangent_ranks_Q': check_positive_three_four_flag_tangents(),
        'skew_factor_singular_pivot_residual_rank_Q': check_skew_factor_pivots(),
        'skew_three_one_polynomial_extension_checked': check_skew_three_one_extension(),
        'skew_three_one_mobius_deformation_checks': check_skew_three_one_mobius_deformations(),
        'skew_three_one_shear_checked': check_skew_three_one_shear(),
        'skew_three_one_graded_block_ranks_Q': check_skew_three_one_graded_blocks(),
        'skew_three_one_terminal_weight_counts': check_skew_three_one_terminal_weights(),
        'singular_skew_factor_borders_Q': check_singular_skew_factor_border_ranks(),
        'skew_three_one_right_block_ranks_Q': check_skew_three_one_right_block(),
        'skew_three_one_connecting_kernel_dimensions_Q': check_skew_three_one_connecting_rows(),
        'fixed_tensor_symmetric_deformation_dimensions_Q': check_fixed_tensor_symmetric_deformations(),
        'index_two_operator_graph_evaluation_kernel_dimension_Q': check_index_two_operator_graph(),
        'jordan_projection_away_from_socle_line_rank_Q': check_jordan_projection_away_from_socle_line(),
        'long_jordan_commutator_entry_checks_Q': check_long_jordan_commutator_entry(),
        'repeated_root_centralizer_dimensions_Q': check_repeated_root_centralizer_coefficients(),
        'three_two_centralizer_dimension_Q': check_three_two_centralizer_determinants(),
        'rank_three_operator_polynomial_domain_dimension_Q': check_rank_three_operator_polynomial(),
        'rank_three_scalar_invariant_Q': check_rank_three_scalar_invariant(),
        'index_two_rank_three_initial_petri_ranks_Q': check_index_two_rank_three_initial_petri(),
        'index_three_quotient_graph_domain_dimension_Q': check_index_three_quotient_graph_equations(),
        'index_three_two_row_obstruction_dimension_Q': check_index_three_two_row_obstructions(),
        'rank_six_five_dimensional_residual_ranks_Q': check_rank_six_five_dimensional_residual(),
        'linear_kernel_skew_subquotient_ranks_Q': check_linear_kernel_skew_subquotient_ranks(),
        'linear_kernel_rank_one_evaluation_and_contraction_Q': check_linear_kernel_rank_one_evaluation_row(),
        'both_linear_middle_polynomial_dimension_Q': check_both_linear_middle_polynomial(),
        'both_linear_mixed_outer_obstruction_rank_Q': check_both_linear_mixed_outer_obstruction(),
        'both_linear_middle_evaluation_residual_size_Q': check_both_linear_middle_evaluation_pivots(),
        'both_linear_final_extension_obstruction_cases_Q': check_both_linear_final_extension_obstruction(),
        'quadratic_kernel_pairing_ranks_Q': check_quadratic_kernel_pairing(),
        'mixed_quadratic_connection_target_dimension_Q': check_mixed_quadratic_connection(),
        'dependent_quadratic_deformation_obstruction_rank_Q': check_dependent_quadratic_connection(),
        'invertible_quadratic_middle_hom_dimensions_Q': check_invertible_quadratic_middle(),
        'quadratic_hyperplane_contraction_ranks_Q': check_quadratic_hyperplane_quotients(),
        'three_five_quotient_first_row_charts_Q': check_three_five_quotient_first_row(),
        'four_span_quadratic_syzygy_contraction_ranks_Q': check_four_span_quadratic_nets(),
        'four_four_tangent_first_row_charts_Q': check_four_four_tangent_first_row(),
        'four_four_mixed_obstruction_cases_Q': check_four_four_mixed_obstruction(),
        'four_four_double_rank_two_cases_Q': check_four_four_double_rank_two(),
        'three_span_fixed_first_row_conditions_Q': check_three_span_fixed_first_row(),
        'three_four_middle_extension_target_dimension_Q': check_three_four_middle_extension(),
        'three_four_final_deformation_coefficients_Q': check_three_four_final_deformation(),
        'linear_side_deformation_coefficient_dimension_Q': check_linear_side_deformation(),
        'two_three_pairing_jordan_contraction_ranks_Q': check_two_three_pairing_jordan_types(),
        'higher_three_five_residual_conditions_Q': check_higher_three_five_residual(),
        'cubic_rank_one_first_row_coefficients_Q': check_cubic_rank_one_first_row(),
        'cubic_mixed_split_obstruction_coefficients_Q': check_cubic_mixed_split_obstruction(),
        'degree_six_pairing_form_dimensions_Q': check_degree_six_pairing_forms(),
        'two_four_pairing_contraction_block_columns_Q': check_two_four_pairing_contraction(),
        'bicubic_double_base_contraction_ranks_Q': check_bicubic_double_base_contraction(),
        'bicubic_leading_coefficient_minors_Q': check_bicubic_leading_coefficient(),
        'bicubic_linear_coefficient_minors_Q': check_bicubic_linear_coefficient(),
        'bicubic_mixed_linear_coefficient_checks_Q': check_bicubic_mixed_linear_coefficients(),
        'bicubic_last_pairing_forms_Q': check_bicubic_last_pairing_forms(),
        'quadratic_bezout_five_extension_cases_Q': check_quadratic_bezout_five_extensions(),
        'quadratic_bezout_cubic_kernel_cases_Q': check_quadratic_bezout_cubic_kernels(),
        'rank_two_linear_kernel_terminal_cases_Q': check_rank_two_linear_kernel_terminal(),
        'linear_bezout_exact_residual_cases_Q': check_linear_bezout_exact_residual(),
        'square_quotient_connecting_conditions_Q': check_square_quotient_connecting_conditions(),
        'linear_core_rank_one_quotient_checks_Q': check_linear_core_rank_one_quotient(),
        'moving_image_terminal_petri_rank_Q_tau': check_moving_image_terminal_petri(),
        'four_six_quadratic_terminal_petri_rank_Q': check_four_six_quadratic_terminal_petri(),
        'four_six_distinct_cubic_terminal_petri_rank_Q': check_four_six_distinct_cubic_terminal_petri(),
        'four_six_square_cubic_sub_terminal_petri_rank_Q': check_four_six_square_cubic_sub_terminal_petri(),
        'four_six_square_cubic_quotient_terminal_petri_ranks_Q': check_four_six_square_cubic_quotient_terminal_petri(),
        'four_five_quadratic_terminal_petri_rank_Q': check_four_five_quadratic_terminal_petri(),
        'hankel_terminal_overlap_equation_ranks_Q': check_hankel_terminal_overlap(),
        'hankel_symmetric_connection_and_skew_hom_equation_ranks_Q': check_hankel_flag_symmetry_ranks(),
        'hankel_correction_and_rank_pencil_Q': check_hankel_central_correction(),
        'hankel_nine_border_linear_test': check_hankel_nine_border_linear_test(),
        'hankel_two_cross_overlap_Q': check_two_hankel_cross_overlap(),
        'hankel_common_point_gluing_Q': check_rank_nine_common_point_gluing(),
        'hankel_lift_line_correction_directions_Q': check_rank_nine_lift_line(),
        'rank_three_quadratic_system_first_Q': check_rank_three_quadratic_system_first(),
        'rank_three_quadratic_five_row_ranks_Q': check_rank_three_quadratic_five_rows(),
        'rank_three_higher_system_left_quadratic_Q': check_rank_three_higher_system_left_quadratic(),
        'rank_three_cubic_system_projection_Q': check_rank_three_cubic_system_projection(),
        'rank_three_five_row_invertible_corner_Q': check_rank_three_five_row_invertible_corner(),
        'rank_three_five_row_rank_thirteen_outer_Q': check_rank_three_five_row_rank_thirteen_outer(),
        'rank_three_triangular_terminal_petri_Q': check_rank_three_triangular_terminal(),
        'linear_bezout_scalar_six_span_terminal_Q_m': check_linear_bezout_scalar_six_span_terminal(),
        'AS': False,
    }, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rational-smoothness', action='store_true')
    main(parser.parse_args().rational_smoothness)
