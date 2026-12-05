#!/usr/bin/env python3
"""Exact normal form for the regular (J7,J7) Jordanian completion chart.

All calculations are over Q or Q[b0,...,b6].  The rank-20 ideal is
certified by a constant invertible pivot and six triangular identities,
not by random samples.  The final check identifies the representative
with the existing Jordanian product.  No arbitrary Jordan type is claimed.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import factorial
from pathlib import Path
import sys
import json
import sympy as sp


def sl2_operators():
    e, f = sp.zeros(7), sp.zeros(7)
    h = sp.diag(*[3-i for i in range(7)])
    for i in range(1,7):
        e[i-1,i], f[i,i-1] = i, 7-i
    assert e*f-f*e == 2*h
    return e,h,f


def polynomial_coefficients(matrix,e):
    coefficients = [matrix[0,i]/sp.Integer(factorial(i)) for i in range(7)]
    assert matrix == sum((coefficients[i]*e**i for i in range(7)),sp.zeros(7))
    return coefficients


def normalise(beta,e,h,f):
    # The caller has conjugated both Ga actions to e.
    p = polynomial_coefficients(beta[0],e)
    assert p[0] == 0 and p[1] != 0
    unit = sum((p[i+1]*e**i for i in range(6)),sp.zeros(7))
    beta = [unit.inv()*x for x in beta]
    assert beta[0] == e
    a = polynomial_coefficients(beta[1]+h/2,e)
    assert a[0] == 0
    z = -2*sum((a[i]*e**i/sp.Integer(i) for i in range(1,7)),sp.zeros(7))
    g = sum((z**i/sp.Integer(factorial(i)) for i in range(7)),sp.zeros(7))
    beta = [g*x*g.inv() for x in beta]
    assert beta[0] == e and beta[1] == -h/2
    b = polynomial_coefficients(beta[2]+f/4+h/2,e)
    return beta,b


def tangent_first_arrows(pencil, extension):
    middle = sp.Matrix([[0, 1], [1, 0]])
    return [sp.diag(sp.diag(1, 0), sp.eye(2)), sp.diag(middle, pencil),
            sp.diag(0, 1).row_join(extension).col_join(sp.zeros(2, 4))]


def check_tangent_first_lifts():
    """Check the nilpotent lifts in both tangent-dominant first-net forms."""
    parameter = sp.symbols('lambda_tangent')
    variants = [
        (sp.zeros(2), sp.eye(2),
         [[0, 0, 0, -2], [1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 3, 0]],
         [[0, -1, 0, -2], [0, 0, -2, 0], [0, 0, 0, 0], [0, 0, 3, 0]]),
        (sp.Matrix([[0, 1], [0, 0]]), sp.Matrix([[0, parameter], [1, 0]]),
         [[0, 0, -2, 0], [1, 0, 0, 0], [0, 0, 0, 3*parameter+3], [0, 0, 0, 0]],
         [[0, -1, -2, 0], [0, 0, 0, -2*parameter-2], [0, 0, 0, 3*parameter+2], [0, 0, 0, 0]]),
    ]
    for pencil, extension, target_rows, source_rows in variants:
        arrows = tangent_first_arrows(pencil, extension)
        target, source = sp.Matrix(target_rows), sp.Matrix(source_rows)
        for arrow, derivative in zip(arrows, [arrows[1], 2*arrows[2], sp.zeros(4)]):
            assert (target*arrow-arrow*source-derivative).applyfunc(sp.expand) == sp.zeros(4)
        assert target**4 == source**4 == sp.zeros(4)

    assert sp.Matrix(variants[0][2]).rank() == 3
    assert sp.Matrix(variants[0][3]).rank() == 2
    assert (sp.Matrix(variants[0][3])**2).rank() == 1
    target, source = map(sp.Matrix, variants[1][2:])
    assert target.subs(parameter, -1).rank() == 2
    assert (target.subs(parameter, -1)**2).rank() == 1
    assert (target**3)[1, 3] == -6*(parameter+1)
    assert source.subs(parameter, -sp.Rational(1, 2)).rank() == 2
    assert (source**2 - (-4*parameter-2)*sp.eye(4)[:, 0]*sp.eye(4)[3, :]).applyfunc(
        sp.expand) == sp.zeros(4)
    assert sp.gcd(source[1, 3], source[2, 3]) == 1


def check_tangent_small_factors():
    """Verify the rank cases without sampling either parameter."""
    x, y, z, a, lam = sp.symbols('x y z a lambda_tangent')
    fat = sp.Matrix([[z, 0], [-y, z], [0, -y]])
    curve = sp.Matrix([[z, 0], [a*y, z], [-x, -y]])
    line = sp.Matrix([[x, y], [z, 0], [0, z]])
    split = tangent_first_arrows(sp.zeros(2), sp.eye(2))
    nonsplit = tangent_first_arrows(sp.Matrix([[0, 1], [0, 0]]),
                                    sp.Matrix([[0, lam], [1, 0]]))

    def contraction(arrows, factor):
        return sum((sp.kronecker_product(n, factor.diff(variable))
                    for n, variable in zip(arrows, (x, y, z))),
                   sp.zeros(4 * factor.rows, 4 * factor.cols))

    def rank_minor(matrix):
        columns = matrix.rref()[1]
        rows = matrix[:, list(columns)].T.rref()[1]
        return len(columns), sp.factor(matrix.extract(rows, columns).det())

    for arrows, ranks in [(split, [4, 6, 6]), (nonsplit, [6, 6, 6])]:
        for factor, expected in zip((fat, curve, line), ranks):
            assert rank_minor(contraction(arrows, factor.T))[0] == expected

    assert rank_minor(contraction(split, fat)) == (6, 1)
    assert rank_minor(contraction(split, line)) == (7, 1)
    split_curve = contraction(split, curve)
    assert rank_minor(split_curve) == (7, a-1)
    assert rank_minor(split_curve.subs(a, 1))[0] == 7

    nonsplit_fat = contraction(nonsplit, fat)
    assert rank_minor(nonsplit_fat) == (7, lam)
    assert rank_minor(nonsplit_fat.subs(lam, 0))[0] == 7
    nonsplit_line = contraction(nonsplit, line)
    assert rank_minor(nonsplit_line) == (7, lam**2)
    assert rank_minor(nonsplit_line.subs(lam, 0))[0] == 6
    nonsplit_curve = contraction(nonsplit, curve)
    assert rank_minor(nonsplit_curve) == (7, lam*(a-1)*(a+lam))
    assert rank_minor(nonsplit_curve.subs(a, 1)) == (7, lam*(lam+1))
    assert rank_minor(nonsplit_curve.subs(lam, 0)) == (7, -a**2*(a-1))
    assert rank_minor(nonsplit_curve.subs({a: 1, lam: 0}))[0] == 7
    assert rank_minor(nonsplit_curve.subs(a, -lam)) == (6, -lam**2*(lam+1))
    assert rank_minor(nonsplit_curve.subs({a: 1, lam: -1}))[0] == 6


    # On the rank-seven stratum these derivatives specialize as bundle maps.
    def over_field(matrix):
        return sp.polys.matrices.DomainMatrix.from_Matrix(matrix).to_field()

    for arrows, factor, expected in (
        (split, curve, 3), (split, line, 3),
        (nonsplit, fat, 2), (nonsplit, curve, 3), (nonsplit, line, 3),
    ):
        kappa = over_field(contraction(arrows, factor))
        assert kappa.rank() == 7
        kernel = kappa.nullspace().to_Matrix().T
        cokernel = kappa.transpose().nullspace().to_Matrix()
        columns = [
            cokernel * sp.kronecker_product(arrow, sp.eye(3)[:, i]*sp.eye(2)[j, :])
            * kernel
            for arrow in arrows for i in range(3) for j in range(2)
        ]
        assert over_field(sp.Matrix.hstack(*columns)).rank() == expected


def check_tangent_four_three_pairs():
    """Check the factor ranks, Hom table and terminal obstruction for (4,4)."""
    x, y, z, a, b, lam = sp.symbols('x y z a b lambda_tangent')
    d = 2*a/(6-a)
    cross = sp.Matrix([[0, z, -y], [-z, 0, x], [y, -x, 0]])
    factors = [
        sp.Matrix([[-z, 0, 0], [0, -z, 0], [x, y, -z], [0, 2*x, y]]),
        sp.Matrix([[0, -z, 0], [-z, 0, 0], [y, 0, -z], [0, x, y]]),
        cross.col_join(sp.Matrix([[0, 0, z]])),
        cross.col_join(sp.Matrix([[2*z, -y, 2*x]])),
        sp.Matrix([[z, 0, 0], [-y, z, 0], [(a-d)*x, -y, z], [0, d*x, -y]]),
    ]
    split = tangent_first_arrows(sp.zeros(2), sp.eye(2))
    nonsplit = tangent_first_arrows(sp.Matrix([[0, 1], [0, 0]]),
                                    sp.Matrix([[0, lam], [1, 0]]))

    def field_matrix(matrix):
        return sp.polys.matrices.DomainMatrix.from_Matrix(matrix).to_field()

    def contraction(arrows, factor):
        return sum((sp.kronecker_product(n, factor.diff(variable))
                    for n, variable in zip(arrows, (x, y, z))),
                   sp.zeros(4 * factor.rows, 4 * factor.cols))

    for arrows in (split, nonsplit):
        for factor in (factors[1], factors[1].T):
            assert field_matrix(contraction(arrows, factor)).rank() <= 9
    assert field_matrix(contraction(split, factors[3])).rank() == 12
    nonsplit_quadratic = contraction(nonsplit, factors[3])
    over_field = field_matrix(nonsplit_quadratic)
    columns = over_field.rref()[1]
    rows = over_field.extract(range(nonsplit_quadratic.rows),
                              columns).transpose().rref()[1]
    assert len(columns) == 12
    assert sp.factor(nonsplit_quadratic.extract(rows, columns).det()) == -3*lam-1
    assert field_matrix(nonsplit_quadratic.subs(lam, -sp.Rational(1, 3))).rank() == 11

    source_map = sp.Matrix(4, 3, sp.symbols('source_map:12'))
    target_map = sp.Matrix(3, 4, sp.symbols('target_map:12'))
    hom_dimensions = []
    for dual_subnet in factors:
        row = []
        for quotient in factors:
            quotient = quotient.subs(a, b)
            equations = [entry for variable in (x, y, z)
                         for entry in target_map*quotient.diff(variable)
                         - dual_subnet.T.diff(variable)*source_map]
            differential, _ = sp.linear_eq_to_matrix(equations,
                                                       list(source_map)+list(target_map))
            row.append(24-field_matrix(differential).rank())
        hom_dimensions.append(row)
    assert hom_dimensions == [
        [4, 4, 3, 0, 2],
        [4, 5, 3, 1, 3],
        [3, 3, 4, 1, 2],
        [0, 1, 1, 4, 0],
        [2, 3, 2, 0, 2],
    ]


    # For the remaining (4,5) flag, compare the maximal quotient with
    # the minimal subnet. The parameters of the two factors are independent.
    small_quotients = [
        sp.Matrix([[z, 0], [b*y, z], [-x, -y]]),
        sp.Matrix([[x, y], [z, 0], [0, z]]),
    ]
    small_source = sp.Matrix(4, 2, sp.symbols('small_source:8'))
    small_target = sp.Matrix(3, 3, sp.symbols('small_target:9'))
    hom_dimensions = []
    for dual_subnet in factors:
        row = []
        for quotient in small_quotients:
            equations = [
                entry for variable in (x, y, z)
                for entry in small_target*quotient.diff(variable)
                - dual_subnet.T.diff(variable)*small_source
            ]
            differential, _ = sp.linear_eq_to_matrix(
                equations, list(small_source)+list(small_target))
            row.append(17-field_matrix(differential).rank())
        hom_dimensions.append(row)
    assert hom_dimensions == [[2, 4], [3, 4], [2, 3], [1, 1], [2, 2]]

    # The remaining pairs admit generic rank-preserving extension directions.
    for arrows, expected in ((split, 1), (nonsplit, 2)):
        kappa_subnet = field_matrix(contraction(arrows, factors[3].T))
        assert kappa_subnet.rank() == 10
        cokernel = kappa_subnet.transpose().nullspace().to_Matrix()
        for quotient in (factors[0], factors[4]):
            kappa_quotient = field_matrix(contraction(arrows, quotient))
            assert kappa_quotient.rank() == 10
            kernel = kappa_quotient.nullspace().to_Matrix().T
            assert cokernel.rows == kernel.cols == 2
            connecting_columns = [
                (cokernel * sp.kronecker_product(arrow, sp.eye(3)[:, i]*sp.eye(3)[j, :])
                 * kernel).reshape(4, 1)
                for arrow in arrows for i in range(3) for j in range(3)
            ]
            assert field_matrix(sp.Matrix.hstack(*connecting_columns)).rank() == expected


    # The nonsplit first net with quotient A1. Strip the common factor
    # from the function-field kernel and certify specialization by unit minors.
    subnet, quotient = factors[3].T, factors[0]
    subnet_contraction = contraction(nonsplit, subnet)
    quotient_contraction = contraction(nonsplit, quotient)
    kernel = field_matrix(quotient_contraction).nullspace().to_Matrix().T
    kernel = kernel.applyfunc(lambda entry: sp.cancel(entry/lam**2))
    cokernel = field_matrix(subnet_contraction.T).nullspace().to_Matrix()
    assert kernel.extract([1, 4], [0, 1]).det() == 6
    assert cokernel.extract([0, 1], [6, 9]).det() == -1
    assert (quotient_contraction*kernel).applyfunc(sp.expand) == sp.zeros(16, 2)
    assert (cokernel*subnet_contraction).applyfunc(sp.expand) == sp.zeros(2, 16)

    def rank_derivative(arrows, left, right, size):
        return sp.Matrix.hstack(*[
            (left * sp.kronecker_product(arrow, sp.eye(size)[:, i]*sp.eye(size)[j, :])
             * right).reshape(left.rows*right.cols, 1)
            for arrow in arrows for i in range(size) for j in range(size)
        ])

    mu = rank_derivative(nonsplit, cokernel, kernel, 3).applyfunc(sp.expand)
    assert not mu.has(lam)
    assert mu.rank() == 2
    extension = sp.eye(27)[:, 0]
    assert mu*extension == sp.zeros(4, 1)
    source_gauge = sp.Matrix(4, 3, sp.symbols('extension_source:12'))
    target_gauge = sp.Matrix(3, 4, sp.symbols('extension_target:12'))
    equations = [entry for variable in (x, y, z)
                 for entry in target_gauge*quotient.diff(variable)
                 - subnet.diff(variable)*source_gauge]
    gauge, _ = sp.linear_eq_to_matrix(equations, list(source_gauge)+list(target_gauge))
    assert gauge.row_join(extension).rank() == 25

    off_diagonal = x*sp.eye(3)[:, 0]*sp.eye(3)[0, :]
    net = subnet.row_join(off_diagonal).col_join(sp.zeros(4, 4).row_join(quotient))
    kappa = field_matrix(contraction(nonsplit, net))
    assert kappa.rank() == 20
    petri = rank_derivative(nonsplit, kappa.transpose().nullspace().to_Matrix(),
                            kappa.nullspace().to_Matrix().T, 7)
    assert field_matrix(petri).rank() == 26


def line_pencil_lift_systems(blocks, assignments, parameter=None, exceptional_edge=None):
    """Generate the lift systems with adjacent rank conditions imposed."""
    u = sp.Symbol('u')
    pencil = sp.diag(*blocks)
    Y, Z = pencil.diff(u), pencil.subs(u, 0)
    kernels = []
    cokernels = []
    for i in range(4):
        diagonal = pencil.subs(u, i)
        kernels.append(sp.Matrix.hstack(*diagonal.nullspace()))
        cokernels.append(sp.Matrix.vstack(*(v.T for v in diagonal.T.nullspace())))

    def graded_matrix(target_weights, source_weights, degree, name):
        positions = [(i, j) for i, target in enumerate(target_weights)
                     for j, source in enumerate(source_weights) if target-source == degree]
        variables = sp.symbols(f'{name}:{len(positions)}')
        matrix = sp.zeros(7)
        for (i, j), variable in zip(positions, variables):
            matrix[i, j] = variable
        return matrix, variables

    def linear_basis(equations, variables):
        differential, _ = sp.linear_eq_to_matrix(equations, variables)
        basis = differential.nullspace()
        if parameter is not None and differential.has(parameter):
            # A constant maximal minor keeps the same pivot columns at every root.
            _, pivots = differential.rref()
            _, rows = differential[:, list(pivots)].T.rref()
            minor = sp.factor(differential.extract(rows, pivots).det())
            assert minor.is_number and minor != 0
            assert all(entry.is_polynomial(parameter) for vector in basis for entry in vector)
        return [dict(zip(variables, vector)) for vector in basis]

    for weights in assignments:
        source = [w for w, block in zip(weights, blocks) for _ in range(block.cols)]
        target = [w for w, block in zip(weights, blocks) for _ in range(block.rows)]
        X, x_variables = graded_matrix(target, source, -1, 'variation')
        P, p_variables = graded_matrix(target, target, 1, 'target')
        Q, q_variables = graded_matrix(source, source, 1, 'source')
        lift_basis = linear_basis(list(P*Y-Y*Q)+list(P*Z-Z*Q),
                                  p_variables+q_variables)
        x_basis = linear_basis([entry for i in range(3) if i != exceptional_edge
                                for entry in cokernels[i+1]*X*kernels[i]], x_variables)
        x_matrices = [X.subs(variation) for variation in x_basis]
        columns = []
        for lift in lift_basis:
            p, q = P.subs(lift), Q.subs(lift)
            columns.extend((p*x-x*q).reshape(49, 1) for x in x_matrices)
        bilinear = sp.Matrix.hstack(*columns) if columns else sp.zeros(49, 0)
        a = sp.symbols(f'a:{len(lift_basis)}')
        b = sp.symbols(f'b:{len(x_basis)}')
        x = sum((bj*matrix for bj, matrix in zip(b, x_matrices)), sp.zeros(7))
        yield weights, bilinear, Y.reshape(49, 1), x, Z, a, b


def check_line_pencil_weights(blocks, assignments, require_singular=False):
    linear_exclusions = 0
    nonlinear_cases = []
    determinant_cases = []
    for weights, bilinear, rhs, x, Z, a, b in line_pencil_lift_systems(blocks, assignments):
        over_field = sp.polys.matrices.DomainMatrix.from_Matrix(bilinear).to_field()
        augmented = sp.polys.matrices.DomainMatrix.from_Matrix(
            bilinear.row_join(rhs)).to_field()
        if over_field.rank() != augmented.rank():
            linear_exclusions += 1
            continue

        equations = bilinear*sp.Matrix([ai*bj for ai in a for bj in b])-rhs
        groebner = sp.groebner(list(equations), *a, *b, order='grevlex', domain=sp.QQ)
        if list(groebner) == [1]:
            nonlinear_cases.append(weights)
            continue

        assert require_singular, weights
        # The marked second discriminant is identically zero, hence X+Z is singular.
        groebner_with_det = sp.groebner([*groebner, (x+Z).det()],
                                        *a, *b, order='grevlex', domain=sp.QQ)
        assert list(groebner_with_det) == [1], weights
        determinant_cases.append(weights)
    return linear_exclusions, nonlinear_cases, determinant_cases


def check_rank_six_line_pencil_weights():
    u = sp.Symbol('u')
    blocks = [sp.Matrix([1, u]), *(sp.Matrix([[u-i]]) for i in range(4)),
              sp.Matrix([[1, u]])]
    assignments = [(0, *weights, gap) for gap in (1, 2, 3)
                   for weights in product(sorted({1, gap-1}), repeat=4)]
    linear_exclusions, nonlinear_cases, determinant_cases = check_line_pencil_weights(
        blocks, assignments)
    assert linear_exclusions == 28
    assert nonlinear_cases == [
        (0, 0, 0, 0, 1, 1), (0, 0, 0, 1, 1, 1), (0, 0, 1, 0, 1, 1),
        (0, 0, 1, 1, 1, 1), (0, 1, 1, 1, 1, 2),
    ]
    assert not determinant_cases


def check_rank_five_purely_singular_pencils():
    u = sp.Symbol('u')
    left_one = sp.Matrix([1, u])
    left_two = sp.Matrix([[1, 0], [u, 1], [0, u]])
    assignments = []
    for weights in product(range(4), repeat=4):
        highest = max(weights)
        if min(weights) != 0 or highest == 0 or len(set(weights)) != highest+1:
            continue
        if all(sum(w <= cutoff for w in weights[:2])
               > sum(w <= cutoff for w in weights[2:]) for cutoff in range(highest)):
            assignments.append(weights)
    assert len(assignments) == 17

    for blocks, expected_determinant_cases in [
        ([left_one, left_one, left_one.T, left_two.T],
         [(0, 1, 3, 2), (1, 0, 3, 2)]),
        ([left_one, left_two, left_one.T, left_one.T],
         [(0, 1, 2, 3), (0, 1, 3, 2)]),
    ]:
        linear_exclusions, nonlinear_cases, determinant_cases = check_line_pencil_weights(
            blocks, assignments, require_singular=True)
        assert linear_exclusions == 11
        assert len(nonlinear_cases) == 4
        assert determinant_cases == expected_determinant_cases



def check_rank_five_regular_root():
    u, root, inverse = sp.symbols('u root inverse')
    left = sp.Matrix([1, u])
    assignments = []
    for weights in product(range(5), repeat=5):
        highest = max(weights)
        if min(weights) != 0 or highest == 0 or len(set(weights)) != highest+1:
            continue
        if weights[0] > weights[1] or weights[3] > weights[4]:
            continue
        if all(sum(w <= cutoff for w in weights[:2])
               > sum(w <= cutoff for w in weights[3:]) for cutoff in range(highest)):
            assignments.append(weights)
    assert len(assignments) == 31

    blocks = [left, left, sp.Matrix([[u-root]]), left.T, left.T]
    for weights, bilinear, rhs, _, _, a, b in line_pencil_lift_systems(
        blocks, assignments, parameter=root
    ):
        equations = list(bilinear*sp.Matrix([ai*bj for ai in a for bj in b])-rhs)
        equations.append(inverse*sp.prod(root-i for i in range(4))-1)
        groebner = sp.groebner(equations, *a, *b, root, inverse,
                              order='grevlex', domain=sp.QQ)
        assert list(groebner) == [1], weights

    blocks[2] = sp.ones(1)
    lift_exclusions = 0
    determinant_exclusions = 0
    rank_exclusions = 0
    for weights, bilinear, rhs, x, Z, a, b in line_pencil_lift_systems(blocks, assignments):
        equations = list(bilinear*sp.Matrix([ai*bj for ai in a for bj in b])-rhs)
        groebner = sp.groebner(equations, *a, *b, order='grevlex', domain=sp.QQ)
        if list(groebner) == [1]:
            lift_exclusions += 1
            continue
        groebner = sp.groebner([*groebner, (x+Z).det()], *a, *b,
                              order='grevlex', domain=sp.QQ)
        if list(groebner) == [1]:
            determinant_exclusions += 1
            continue

        assert weights == (0, 1, 2, 3, 4)
        expected = [b[2*i] for i in range(4)]
        expected += [a[i]*b[2*i+1]-value for i, value in enumerate((-1, -2, 2, 1))]
        assert list(groebner) == list(sp.groebner(expected, *a, *b,
                                                  order='grevlex', domain=sp.QQ))
        # The four nonzero entries link consecutive pencil blocks. Independent
        # scalar changes on those five blocks normalize all four entries.
        support = [(1, 1), (3, 2), (4, 4), (5, 6)]
        assert [(i, j) for i in range(7) for j in range(7)
                if x[i, j].subs(dict.fromkeys(b[::2], 0)) != 0] == support
        assert [x[i, j] for i, j in support] == list(b[1::2])
        normalized = x.subs(dict(zip(b, (0, -1, 0, -2, 0, 2, 0, 1))))
        Y = sp.diag(*blocks).diff(u)
        shift = sp.zeros(4)
        for i in range(3):
            shift[i+1, i] = 1
        contraction = (sp.kronecker_product(shift, normalized)
                       + sp.kronecker_product(sp.diag(0, 1, 2, 3), Y)
                       + sp.kronecker_product(sp.eye(4), Z))
        assert contraction.rank() == 22
        rank_exclusions += 1

    assert (lift_exclusions, determinant_exclusions, rank_exclusions) == (17, 13, 1)



    for marked, edge in product(range(4), range(3)):
        blocks[2] = sp.Matrix([[u-marked]])
        for weights, bilinear, rhs, x, Z, a, b in line_pencil_lift_systems(
            blocks, assignments, exceptional_edge=edge
        ):
            field = sp.polys.matrices.DomainMatrix.from_Matrix(bilinear).to_field()
            augmented = sp.polys.matrices.DomainMatrix.from_Matrix(
                bilinear.row_join(rhs)).to_field()
            if field.rank() != augmented.rank():
                continue
            equations = list(bilinear*sp.Matrix([ai*bj for ai in a for bj in b])-rhs)
            equations.append((x+Z).det())
            groebner = sp.groebner(equations, *a, *b, order='grevlex', domain=sp.QQ)
            assert list(groebner) == [1], (marked, edge, weights)



def check_rank_three_line_small_quotients():
    x, y, z, root = sp.symbols('x y z root')
    shift = sp.zeros(4)
    for i in range(3):
        shift[i+1, i] = 1
    first = [shift, sp.diag(0, 1, 2, 3), sp.eye(4)]
    repeated = sp.Matrix([[x, 0], [y-root*z, x], [0, y-root*z]])
    quotients = [
        sp.Matrix([[x, 0], [0, x], [y, z]]),
        sp.Matrix([[x, 0], [y-3*z, x], [0, z]]),
        repeated.subs(root, 2),
    ]

    def contraction(quotient):
        return sum((sp.kronecker_product(arrow, quotient.diff(variable))
                    for arrow, variable in zip(first, (x, y, z))), sp.zeros(12, 8))

    assert [contraction(repeated.subs(root, i)).rank() for i in range(4)] == [8, 8, 7, 6]
    for quotient, expected in zip(quotients, (1, 2, 3)):
        kappa = contraction(quotient)
        assert kappa.rank() == 7
        kernel = sp.Matrix.hstack(*kappa.nullspace())
        cokernel = sp.Matrix.vstack(*(entry.T for entry in kappa.T.nullspace()))
        petri_columns = [
            cokernel * sp.kronecker_product(arrow, sp.eye(3)[:, i]*sp.eye(2)[j, :])
            * kernel
            for arrow in first for i in range(3) for j in range(2)
        ]
        assert sp.Matrix.hstack(*petri_columns).rank() == expected

    maximal_quotient = quotients[-1]
    minimal_subnet = maximal_quotient.subs(y, -y+3*z).T
    elementary = sp.eye(3)[:, 0]*sp.eye(2)[0, :]
    for variable in (x, y, z):
        assert (elementary.T*maximal_quotient.diff(variable)
                == minimal_subnet.diff(variable)*elementary)



def check_rank_three_line_four_four_pencils():
    x, y, z, root = sp.symbols('x y z root')
    shift = sp.zeros(4)
    for i in range(3):
        shift[i+1, i] = 1
    first = [shift, sp.diag(0, 1, 2, 3), sp.eye(4)]
    linear = y-root*z
    finite = sp.Matrix([[x, 0, 0], [linear, x, 0], [0, linear, x], [0, 0, linear]])
    mixed = finite.copy()
    mixed[3, 2] = z
    right_index_two = sp.Matrix([[0, x, 0], [0, 0, x], [z, y, 0], [0, z, y]])

    def contraction(quotient):
        return sum((sp.kronecker_product(arrow, quotient.diff(variable))
                    for arrow, variable in zip(first, (x, y, z))), sp.zeros(16, 12))

    assert [contraction(finite.subs(root, i)).rank() for i in range(4)] == [12, 11, 10, 9]
    assert [contraction(mixed.subs(root, i)).rank() for i in range(4)] == [12, 12, 11, 10]
    assert contraction(right_index_two).rank() == 11

    for quotient, expected in ((finite.subs(root, 2), 8), (mixed.subs(root, 3), 6)):
        kappa = contraction(quotient)
        kernel = sp.Matrix.hstack(*kappa.nullspace())
        cokernel = sp.Matrix.vstack(*(entry.T for entry in kappa.T.nullspace()))
        petri_columns = [
            (cokernel * sp.kronecker_product(arrow, sp.eye(4)[:, i]*sp.eye(3)[j, :])
             * kernel).reshape(12, 1)
            for arrow in first for i in range(4) for j in range(3)
        ]
        assert sp.Matrix.hstack(*petri_columns).rank() == expected



def check_rank_three_line_four_four_residual_petri():
    x, y, z, a, b, c, d, root = sp.symbols('x y z a b c d root')
    shift = sp.zeros(4)
    for i in range(3):
        shift[i+1, i] = 1
    first = [shift, sp.diag(0, 1, 2, 3), sp.eye(4)]
    first_family = sp.Matrix([[x, 0, 0], [z, a*x, b*x],
                              [y, c*x, (-6*a+3*b+2*c)*x], [0, z, y]])

    def field(matrix):
        return sp.polys.matrices.DomainMatrix.from_Matrix(matrix).to_field()

    def petri_rank(quotient):
        kappa = field(sum(
            (sp.kronecker_product(arrow, quotient.diff(variable))
             for arrow, variable in zip(first, (x, y, z))), sp.zeros(16, 12)))
        assert kappa.rank() == 10
        kernel = kappa.nullspace().to_Matrix().T
        cokernel = kappa.transpose().nullspace().to_Matrix()
        columns = [
            (cokernel * sp.kronecker_product(arrow, sp.eye(4)[:, i]*sp.eye(3)[j, :])
             * kernel).reshape(12, 1)
            for arrow in first for i in range(4) for j in range(3)
        ]
        return field(sp.Matrix.hstack(*columns)).rank()

    assert petri_rank(first_family) == 5
    for parameter, expected in zip((root, 0, 1, 2, 3, None), (5, 5, 4, 4, 4, 5)):
        regular = z if parameter is None else y-parameter*z
        second_family = sp.Matrix([[x, 0, 0], [0, a*x, b*x],
                                   [regular, c*x, d*x], [0, z, y]])
        if parameter != 3:
            second_family = second_family.subs(b, 2*a)
        assert petri_rank(second_family) == expected



def check_rank_three_line_stable_factors():
    x, y, z, parameter = sp.symbols('x y z parameter')
    shift = sp.zeros(4)
    for i in range(3):
        shift[i+1, i] = 1
    first = [shift, sp.diag(0, 1, 2, 3), sp.eye(4)]
    factor = sp.Matrix([[z, 0, x], [y, -x, parameter*x], [0, z, y]])
    kappa = sum((sp.kronecker_product(arrow, factor.diff(variable))
                 for arrow, variable in zip(first, (x, y, z))), sp.zeros(12))
    assert shift.rank() == 3
    assert first[-1].rank() == 4
    assert kappa.subs(parameter, 1).rank() == 8
    over_field = sp.polys.matrices.DomainMatrix.from_Matrix(kappa).to_field()
    columns = over_field.rref()[1]
    rows = over_field.extract(range(12), columns).transpose().rref()[1]
    assert len(columns) == 11
    assert sp.factor(kappa.extract(rows, columns).det()) in {
        (parameter-1)**3, -(parameter-1)**3,
    }



def check_rank_three_line_repeated_three_factor():
    x, y, z = sp.symbols('x y z')
    factor = sp.Matrix([[z, 0, x], [y, -x, x], [0, z, y]])
    arrows = [factor.diff(variable) for variable in (x, y, z)]
    shift = sp.zeros(4)
    for i in range(3):
        shift[i+1, i] = 1
    first = [shift, sp.diag(0, 1, 2, 3), sp.eye(4)]

    def contraction(matrices):
        rows, cols = matrices[0].shape
        return sum((sp.kronecker_product(arrow, matrix)
                    for arrow, matrix in zip(first, matrices)), sp.zeros(4*rows, 4*cols))

    P, Q = sp.zeros(3), sp.zeros(3)
    P[2, 0] = Q[1, 0] = 1
    assert [P*arrow-arrow*Q for arrow in arrows] == [arrows[1], sp.zeros(3), sp.zeros(3)]
    contraction_factor = contraction(arrows)
    kernel = sp.Matrix.hstack(*contraction_factor.nullspace())
    cokernel = sp.Matrix.vstack(*(v.T for v in contraction_factor.T.nullspace()))
    source, target = (0, 1, 1), (0, 0, 1)

    def graded_matrix(target_weights, source_weights, degree, label):
        positions = [(i, j) for i, ti in enumerate(target_weights)
                     for j, sj in enumerate(source_weights) if ti-sj == degree]
        variables = sp.symbols(f'{label}:{len(positions)}')
        matrix = sp.zeros(3)
        for (i, j), variable in zip(positions, variables):
            matrix[i, j] = variable
        return matrix, variables

    for offset, expected in zip(range(-2, 2), (1, 2, 3, 4)):
        entries = [graded_matrix(target, source, degree-offset, label)
                   for degree, label in ((-1, 'x'), (0, 'y'), (0, 'z'))]
        extension = [matrix for matrix, _ in entries]
        lift_target, target_variables = graded_matrix(target, target, 1-offset, 'p')
        lift_source, source_variables = graded_matrix(source, source, 1-offset, 'q')
        variables = tuple(variable for _, uv in entries for variable in uv)
        variables += target_variables + source_variables
        equations = [
            entry for i, (arrow, block) in enumerate(zip(arrows, extension))
            for entry in (P*block-block*Q+lift_target*arrow-arrow*lift_source
                          -(extension[1] if i == 0 else sp.zeros(3)))
        ]
        differential, _ = sp.linear_eq_to_matrix(equations, variables)
        images = [
            cokernel*contraction([block.subs(dict(zip(variables, vector)))
                                  for block in extension])*kernel
            for vector in differential.nullspace()
        ]
        assert sp.Matrix.hstack(*(image.reshape(16, 1) for image in images)).rank() == 1
        assert next(image for image in images if image != sp.zeros(4)).rank() == expected

    off_diagonal = x*sp.eye(3)[:, 2]*sp.eye(3)[0, :]
    repeated = factor.row_join(off_diagonal).col_join(sp.zeros(3, 3).row_join(factor))
    repeated_arrows = [repeated.diff(variable) for variable in (x, y, z)]
    contraction_repeated = contraction(repeated_arrows)
    assert contraction_repeated.rank() == 17
    for subnet, quotient in ((contraction_repeated, shift), (shift, contraction_repeated)):
        left = sp.Matrix.vstack(*(v.T for v in subnet.T.nullspace()))
        right = sp.Matrix.hstack(*quotient.nullspace())
        m, n = subnet.rows//4, quotient.cols//4
        images = [
            (left*sp.kronecker_product(arrow, sp.eye(m)[:, i]*sp.eye(n)[j, :])
             *right).reshape(left.rows*right.cols, 1)
            for arrow in first for i in range(m) for j in range(n)
        ]
        assert sp.Matrix.hstack(*images).rank() == 1



def check_rank_three_line_last_partition():
    x, y, z = sp.symbols('x y z')
    factor = sp.Matrix([[z, 0, x], [y, -x, x], [0, z, y]])
    Xw, Yw, Zw = [factor.diff(variable) for variable in (x, y, z)]
    shift = sp.zeros(4)
    for i in range(3):
        shift[i+1, i] = 1
    first = [shift, sp.diag(0, 1, 2, 3), sp.eye(4)]

    def contraction(net):
        return sum((sp.kronecker_product(arrow, net.diff(variable))
                    for arrow, variable in zip(first, (x, y, z))),
                   sp.zeros(4*net.rows, 4*net.cols))

    alpha, beta, gamma, delta, lift = sp.symbols('alpha beta gamma delta lift')
    E, F = sp.Matrix([alpha, beta, 0]), sp.Matrix([gamma, delta, 0])
    small = contraction(factor)
    cokernel = sp.Matrix.vstack(*(vector.T for vector in small.T.nullspace()))
    variation = contraction(y*E+z*F)
    assert cokernel*variation*sp.eye(4)[:, 3] == sp.Matrix([
        0, 0, 0, -9*alpha+3*beta-3*gamma+delta])
    normal_f = {gamma: 0, delta: 9*alpha-3*beta}
    assert (cokernel*variation*sp.eye(4)[:, 2]).subs(normal_f).applyfunc(sp.expand) == (
        sp.Matrix([0, 0, 5*alpha-beta, 0]))

    q_top = sp.Matrix([0, gamma, alpha])
    p_top = E+Xw*q_top
    P = sp.eye(3)[:, 2]*sp.eye(3)[0, :]
    assert P*E == Yw*q_top and P*F == Zw*q_top
    q_low = lift*sp.eye(3)[:, 0]
    assert Xw*q_low == sp.zeros(3, 1)
    theta, yl, zl = sp.symbols('theta yl zl')
    ey = (-E*theta+p_top*yl-Yw*q_low).subs(normal_f)
    ez = (-F*theta+p_top*zl-Zw*q_low).subs(normal_f)
    assert ez[0] == 2*alpha*zl-lift
    relations = [sp.expand(expr.subs(lift, 2*alpha*zl))
                 for expr in (-ey[0], ez[1], ey[1])]
    relations.append((5*alpha-beta)*(zl+3*yl))
    expected = [alpha*(theta-2*yl), (alpha+beta)*zl-(9*alpha-3*beta)*theta,
                -beta*theta+(alpha+beta)*yl-2*alpha*zl, (5*alpha-beta)*(zl+3*yl)]
    assert relations == [sp.expand(expr) for expr in expected[:3]]+[expected[3]]

    scalar, _ = sp.linear_eq_to_matrix(relations, (theta, yl, zl))
    polynomial = alpha*(5*alpha-beta)*(7*alpha-beta)
    assert scalar[:3, :].det().expand() == polynomial.expand()
    directions = ((1, 5, 2, 2), (0, 1, 3, 1), (1, 7, 3, 2))
    for a, b, root, k in directions:
        specialized = scalar.subs({alpha: a, beta: b})
        assert specialized.rank() == 2
        assert specialized*sp.Matrix([k, 1, -root]) == sp.zeros(4, 1)

    y1, y2, z1, z2, q1, q2 = sp.symbols('y1 y2 z1 z2 q1 q2')
    vector_relations = (q1-2*y1, z1+z2-9*q1+3*q2,
                        -q2+y1+y2-2*z1, 5*z1-z2+15*y1-3*y2)
    vector, _ = sp.linear_eq_to_matrix(vector_relations, (q1, q2, y1, y2, z1, z2))
    assert vector.rank() == 3
    a, b, c = sp.symbols('a b c')
    assert vector*sp.Matrix([2*a/5-2*b/3+2*c/15, 6*a/5-7*b/3+c/15,
                             a/5-b/3+c/15, a, b, c]) == sp.zeros(4, 1)
    constrained, _ = sp.linear_eq_to_matrix((*vector_relations, q1+y1, q2+y2),
                                             (q1, q2, y1, y2, z1, z2))
    assert constrained.rank() == 5
    assert constrained*sp.Matrix([0, -1, 0, 1, 1, 2]) == sp.zeros(6, 1)

    def check(Y, Z, top_alpha, top_beta, expected_rank):
        ey = sp.Matrix.vstack(top_alpha, top_beta, sp.zeros(1, 4))
        ez = sp.Matrix.vstack(sp.zeros(1, 4), 9*top_alpha-3*top_beta, sp.zeros(1, 4))
        net = (factor.row_join(y*ey+z*ez)
               .col_join(sp.zeros(4, 3).row_join(x*sp.eye(4)+y*Y+z*Z)))
        kappa = sp.polys.matrices.DomainMatrix.from_Matrix(contraction(net)).to_field()
        assert kappa.rank() == 20
        right = kappa.nullspace().to_Matrix().T
        left = kappa.transpose().nullspace().to_Matrix()
        columns = [
            (left*sp.kronecker_product(arrow, sp.eye(7)[:, i]*sp.eye(7)[j, :])*right)
            .reshape(64, 1)
            for arrow in first for i in range(7) for j in range(7)
        ]
        petri = sp.Matrix.hstack(*columns).applyfunc(sp.expand)
        assert sp.polys.matrices.DomainMatrix.from_Matrix(petri).to_field().rank() == expected_rank

    for (a, b, root, _), expected in zip(directions, (41, 42, 42)):
        check(shift, -root*shift, sp.Matrix([[0, 0, 0, a]]),
              sp.Matrix([[0, 0, 0, b]]), expected)

    top_alpha, top_beta = sp.eye(4)[2, :], sp.eye(4)[3, :]
    Y, Z = sp.zeros(4), sp.zeros(4)
    for i in range(2):
        a, b, c = sp.symbols(f'a{i} b{i} c{i}')
        Y[2, i], Y[3, i], Z[2, i], Z[3, i] = a/5-b/3+c/15, a, b, c
    check(Y, Z, top_alpha, top_beta, 34)

    Y, Z = sp.zeros(4), sp.zeros(4)
    Y[1, 0], Z[1, 0] = sp.symbols('y_bottom z_bottom')
    Y[3, 1], Z[2, 1], Z[3, 1] = 1, 1, 2
    check(Y, Z, top_alpha, top_beta, 34)

    for (a, b, root, _), expected in zip(directions, (35, 37, 37)):
        Y = sp.zeros(4)
        Y[1, 0], Y[2, 1], Y[3, 1] = 1, a, b
        check(Y, -root*Y, top_alpha, top_beta, expected)



def check_four_lines_two_lines_one_generator():
    """Verify the contraction and terminal Petri ranks of all monogenic cases."""
    parameter = sp.Symbol('entry')
    shift = sp.zeros(6)
    for i in range(5):
        shift[i+1, i] = 1
    second_x = sp.diag(sp.eye(6), 0)
    second_y = shift.row_join(sp.eye(6)[:, 0]).col_join(sp.zeros(1, 7))
    second_source, second_target = (*range(1, 7), 0), (*range(6), 0)

    def field(matrix):
        return sp.polys.matrices.DomainMatrix.from_Matrix(matrix).to_field()

    def rank_pair(first, weights, second):
        source = [i+j for i in weights for j in second_source]
        target = [i+j for i in weights for j in second_target]
        contraction = sum((sp.kronecker_product(arrow, matrix)
                           for arrow, matrix in zip(first, second)), sp.zeros(28))
        assert all(contraction[i, j] == 0 for i, j in product(range(28), repeat=2)
                   if target[i] != source[j])
        right, left, right_weights, left_weights = [], [], [], []
        for weight in sorted(set(source) | set(target)):
            src = [i for i, w in enumerate(source) if w == weight]
            dst = [i for i, w in enumerate(target) if w == weight]
            part = contraction.extract(dst, src)
            for vectors, degrees, indices, matrix in (
                (right, right_weights, src, part), (left, left_weights, dst, part.T)
            ):
                basis = field(matrix).nullspace().to_Matrix()
                for vector in basis.tolist():
                    embedded = sp.zeros(28, 1)
                    for i, value in zip(indices, vector):
                        embedded[i] = value
                    vectors.append(embedded)
                    degrees.append(weight)
        rank = 28-len(right)
        if rank != 20:
            return rank, None

        kernel = sp.Matrix.hstack(*right)
        cokernel = sp.Matrix.vstack(*(vector.T for vector in left))
        positions = defaultdict(list)
        for i, j in product(range(8), repeat=2):
            positions[left_weights[i]-right_weights[j]].append((i, j))
        columns = defaultdict(list)
        for arrow, degree in zip(first, (1, 0, 0)):
            for i, j in product(range(7), repeat=2):
                weight = second_target[i]-second_source[j]+degree
                if weight in positions:
                    left_slice = cokernel[:, [7*k+i for k in range(4)]]
                    right_slice = kernel[[7*k+j for k in range(4)], :]
                    derivative = left_slice*arrow*right_slice
                    columns[weight].append(sp.Matrix([derivative[a, b]
                                                      for a, b in positions[weight]]))
        return rank, sum(field(sp.Matrix.hstack(*block)).rank() for block in columns.values())

    expected = Counter({
        ('star', 20, 32): 24, ('star', 20, 33): 4, ('star', 20, 38): 4,
        ('tree', 20, 33): 48, ('tree', 20, 34): 24, ('tree', 20, 38): 24,
        ('full', 20, 34): 12, ('full', 20, 38): 12, ('diamond', 21, None): 48,
    })
    for ratio in (sp.Integer(7), sp.Integer(2), sp.Rational(13, 11)):
        eigenvalues = (sp.S.One, -sp.S.One, ratio, -ratio)
        diagonal = sp.diag(*eigenvalues)
        forms = []
        for size in (1, 2, 3):
            for targets in combinations(range(4), size):
                edges = [(i, j) for i, j in product(targets, range(4)) if j not in targets]
                weights = [int(i in targets) for i in range(4)]
                central = sp.zeros(4)
                for edge in edges:
                    central[edge] = 1
                if size != 2:
                    forms.append(('star', central, weights))
                    continue
                for edge in edges:
                    tree = central.copy()
                    tree[edge] = 0
                    forms.append(('tree', tree, weights))
                central[edges[-1]] = parameter
                forms.append(('full', central, weights))
        for low, high in permutations(range(4), 2):
            middle = sorted(set(range(4))-{low, high})
            weights = [1]*4
            weights[low], weights[high] = 0, 2
            central = sp.zeros(4)
            m, n = middle
            central[m, low] = central[n, low] = central[high, m] = 1
            dl, dm, dn, dh = (eigenvalues[i] for i in (low, m, n, high))
            coefficient_m = 1/(dm-dh)-1/(dl-dm)
            coefficient_n = 1/(dn-dh)-1/(dl-dn)
            central[high, n] = -coefficient_m/coefficient_n
            forms.append(('diamond', central, weights))

        results = Counter()
        for label, central, weights in forms:
            first = (central, diagonal, sp.eye(4))
            for eigenvalue in eigenvalues:
                second = (second_x, second_y, sp.diag(-eigenvalue*shift, 1))
                rank, petri = rank_pair(first, weights, second)
                results[label, rank, petri] += 1
        assert results == expected, (ratio, results)



def check_four_lines_two_lines_two_generator_weights():
    """Compare the weight-one Petri dimensions for every possible block rank."""
    first_types = [
        ((0, 1, 1, 1), (1,)),
        ((0, 0, 0, 1), (1,)),
        ((0, 0, 1, 1), (1,)),
        ((0, 0, 1, 1), (2,)),
        ((0, 1, 1, 2), (1, 1)),
    ]
    expected = {
        (1, 2, 3): (1, [(0, None)]*4+[(1, 0)]),
        (1, 2, 2, 1): (3, [(1, 0)]*4+[(3, 0)]),
        (1, 2, 1, 1, 1): (5, [(4, 3), (4, 2), (13, 4), (6, 4), (8, 3)]),
    }
    for hilbert, (expected_ext, expected_rows) in expected.items():
        graded = [i for i, dimension in enumerate(hilbert) for _ in range(dimension)]
        source, target = [i+1 for i in graded]+[0], graded+[0]
        arrows = sum(f-c+d == 1 for f, c, d in product(target, source, (1, 0, 0)))
        gauge = sum(a-b == 1 for a, b in product(source, repeat=2))
        gauge += sum(a-b == 1 for a, b in product(target, repeat=2))
        ext = arrows-gauge
        assert ext == expected_ext

        for (weights, shift_ranks), expected_row in zip(first_types, expected_rows):
            c = Counter(i+j for i, j in product(source, weights))
            f = Counter(i+j for i, j in product(target, weights))
            lower = Counter(weights)  # The contraction of the scalar z quotient.
            for i, rank in enumerate(shift_ranks):
                for j, dimension in enumerate(hilbert):
                    lower[i+j+1] += rank*dimension
            grades = sorted(c.keys() | f.keys())
            dimensions = []
            for ranks in product(*(range(lower[w], min(c[w], f[w])+1) for w in grades)):
                if sum(ranks) != 20:
                    continue
                kernel = {w: c[w]-rank for w, rank in zip(grades, ranks)}
                cokernel = {w: f[w]-rank for w, rank in zip(grades, ranks)}
                dimensions.append(sum(k*cokernel.get(w+1, 0) for w, k in kernel.items()))
            assert (len(dimensions), max(dimensions, default=None)) == expected_row
            assert all(dimension < ext for dimension in dimensions)


def check_three_lines_two_lines_weights():
    """Exclude every rank distribution by a graded Petri dimension."""
    def compositions(total):
        if total == 0:
            yield ()
        else:
            for first in range(1, total + 1):
                for tail in compositions(total - first):
                    yield (first,) + tail

    expected = {
        (1, 1, 1, 1, 1, 1): 2840,
        (1, 1, 1, 1, 2): 670,
        (1, 1, 1, 2, 1): 540,
        (1, 1, 2, 1, 1): 443,
        (1, 1, 2, 2): 147,
        (1, 2, 1, 1, 1): 508,
        (1, 2, 1, 2): 212,
        (1, 2, 2, 1): 102,
        (1, 2, 3): 31,
    }
    counts = {}
    for tail in compositions(5):
        h = (1,) + tail
        if any(b > 2*a for a, b in zip(h, h[1:])):
            continue
        graded = [i for i, size in enumerate(h) for _ in range(size)]
        source, target = [i+1 for i in graded] + [0], graded + [0]
        ext = Counter(f-c+d for f, c, d in product(target, source, (1, 0, 0)))
        ext.subtract(a-b for a, b in product(source, repeat=2))
        ext.subtract(a-b for a, b in product(target, repeat=2))
        ext[0] += 1  # Scalar endomorphisms.
        counts[h] = 0
        for m in compositions(4):
            if len(m) not in (2, 3):
                continue
            weights = [i for i, size in enumerate(m) for _ in range(size)]
            c = Counter(i+j for i, j in product(source, weights))
            f = Counter(i+j for i, j in product(target, weights))
            grades = sorted(c.keys() | f.keys())
            for shifts in product(*(range(1, min(a, b)+1) for a, b in zip(m, m[1:]))):
                lower_x = Counter()
                for i, rank in enumerate(shifts):
                    for j, size in enumerate(h):
                        lower_x[i+j+1] += rank*size
                for d in product(*(range(size+1) for size in m)):
                    if sum(d) not in (2, 3):
                        continue
                    lower = lower_x + Counter(dict(enumerate(d)))
                    ranges = [range(lower[j], min(c[j], f[j])+1) for j in grades]
                    for ranks in product(*ranges):
                        if sum(ranks) != 20:
                            continue
                        counts[h] += 1
                        kernel = Counter({j: c[j]-r for j, r in zip(grades, ranks)})
                        cokernel = Counter({j: f[j]-r for j, r in zip(grades, ranks)})
                        assert any(dim > sum(k*cokernel[j+s] for j, k in kernel.items())
                                   for s, dim in ext.items() if dim > 0)
    assert counts == expected
    assert sum(counts.values()) == 5493


def main(repo_root):
    check_tangent_first_lifts()
    check_tangent_small_factors()
    check_tangent_four_three_pairs()
    check_rank_six_line_pencil_weights()
    check_rank_five_purely_singular_pencils()
    check_rank_five_regular_root()
    check_rank_three_line_small_quotients()
    check_rank_three_line_four_four_pencils()
    check_rank_three_line_four_four_residual_petri()
    check_rank_three_line_stable_factors()
    check_rank_three_line_repeated_three_factor()
    check_rank_three_line_last_partition()
    check_four_lines_two_lines_one_generator()
    check_four_lines_two_lines_two_generator_weights()
    check_three_lines_two_lines_weights()
    e,h,f = sl2_operators()
    b = sp.symbols('b0:7')
    beta = [e,-h/2,-f/4-h/2+sum((b[i]*e**i for i in range(7)),sp.zeros(7))]
    ad = lambda x:e*x-x*e
    assert ad(beta[0]) == sp.zeros(7)
    assert ad(beta[1]) == beta[0]/2
    assert ad(beta[2]) == beta[0]/2+beta[1]
    # Explicit net M_1 from Proposition net:jordanian, independent input.
    q=sp.Rational
    net=[sp.Matrix([[q(3,2),-q(3,4),-q(3,8),0],[1,0,0,0],[0,1,0,0],[0,0,1,0]]),
         sp.Matrix([[-1,q(7,4),-q(3,8),q(15,8)],[0,-q(1,2),q(9,4),-q(15,4)],
                    [0,0,1,-q(5,2)],[0,0,0,1]]),
         sp.Matrix([[0,-q(1,2),q(1,4),-q(3,4)],[0,0,-2,3],[0,0,0,-1],[0,0,0,0]])]
    kappa=sum((sp.kronecker_product(net[i],beta[i]) for i in range(3)),sp.zeros(28))
    pivot=[0,1,2,3,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20,27]
    rest=[i for i in range(28) if i not in pivot]
    p=kappa[pivot,pivot]
    determinant=sp.factor(p.det(method='domain-ge'))
    assert determinant == q(820125,256)
    obstruction=kappa[rest,rest]-kappa[rest,pivot]*p.inv(method='DM')*kappa[pivot,rest]
    obstruction=obstruction.applyfunc(sp.expand)
    # These six triangular reductions prove J is contained in the
    # determinantal ideal.  Substitution below proves the reverse inclusion.
    expected=[6,-5,2,-q(1,5),-q(2,15)]
    factors=[-q(5,4),-3,-3,-5,-9]
    substitution={}
    for j in range(5):
        remainder=sp.expand(obstruction[0,j+1].subs(substitution))
        assert remainder == factors[j]*(b[j]-expected[j])
        substitution[b[j]]=expected[j]
    last=sp.expand(obstruction[0,7].subs(substitution))
    assert last == 1920*(b[5]+b[6]/8-q(1,30))
    substitution[b[5]]=q(1,30)-b[6]/8
    assert obstruction.subs(substitution).applyfunc(sp.expand) == sp.zeros(8)
    # The same unipotent matrix acts on the left and the right.
    t=sp.symbols('t')
    g=sp.eye(7)+t*e**6
    assert g*beta[0]*g == beta[0] and g*beta[1]*g == beta[1]
    change=(g*beta[2]*g-beta[2]).applyfunc(sp.expand)
    assert change == -q(3,2)*t*e**5+2*b[0]*t*e**6
    representative={**dict(zip(b[:5],expected)),b[5]:q(1,30),b[6]:0}
    beta_star=[m.subs(representative) for m in beta]
    # The homogeneous septic of the second net in this fixed normal form.
    x, y, z = sp.symbols('x y z')
    septic_quadric = 4*x*z-y**2-2*y*z
    septic_determinant = sp.Rational(27, 8)*z*septic_quadric*\
        (septic_quadric+15*z**2)*(septic_quadric+120*z**2)
    assert sp.expand((x*beta_star[0]+y*beta_star[1]+z*beta_star[2]).det(
        method='domain-ge')-septic_determinant) == 0
    # The conic data on the two arrow planes are dual in this basis.
    first_quadric = sp.Matrix([[0, -q(1, 2), q(1, 2)],
                               [-q(1, 2), -1, 0], [q(1, 2), 0, 0]])
    first_tangent = sp.Matrix([1, 0, 0])
    second_tangent = sp.Matrix([0, 0, 1])
    first_square = first_tangent * first_tangent.T
    second_square = second_tangent * second_tangent.T
    dual_quadric = first_quadric.inv()
    assert dual_quadric * first_tangent == 2 * second_tangent
    coordinates = sp.Matrix([x, y, z])
    assert sp.expand((coordinates.T * dual_quadric * coordinates)[0]
                     + z**2 - septic_quadric) == 0
    for c in [0, 12]:
        assert (first_quadric + c * first_square).inv() == dual_quadric - 4 * c * second_square
    for d in [1, 16, 121]:
        assert (dual_quadric + d * second_square).inv() == first_quadric - q(d, 4) * first_square
    # In each tangent-dominant chart the first determinant starts in order two.
    u_var = sp.symbols('u_tangent')
    first_net = x * net[0] + y * net[1] + z * net[2]
    for c in (0, 12):
        normalized = first_net.subs(z, z + y - c * x)
        assert normalized.subs({x: 1, y: 0, z: 0}).rank() == 3
        moved = normalized.subs({y: u_var * y, z: u_var**2 * z}, simultaneous=True)
        first_det = sp.Poly(moved.det(method='domain-ge'), u_var)
        assert first_det.coeff_monomial(1) == 0 and first_det.coeff_monomial(u_var) == 0
        assert sp.expand(first_det.coeff_monomial(u_var**2)
                         - (6-c)*x**2*(x*z-y**2)) == 0
    # Check the existing Jordanian model has this exact normal form.
    sys.path.insert(0,str(repo_root/'scripts'))
    import verify_classification as vc
    hh=vc.load_model(repo_root)
    old=vc.build_fiber(hh,1)
    old_net=[sp.Matrix(4,4,lambda a,r:old['R'][3*a+i,r]) for i in range(3)]
    assert old_net == net
    n=sum((e**j/sp.Integer(2*j) for j in range(1,7)),sp.zeros(7))
    conjugator=sp.zeros(7)
    conjugator[6,6]=1
    for j in range(6,0,-1):conjugator[:,j-1]=n*conjugator[:,j]/j
    assert n*conjugator == conjugator*e and conjugator.det()!=0
    old_beta=[conjugator.inv()*old['bc'][:,7*i:7*(i+1)]*conjugator for i in range(3)]
    normal, old_b=normalise(old_beta,e,h,f)
    assert old_b[:5] == expected
    assert old_b[5]+old_b[6]/8 == q(1,30)
    final_g=sp.eye(7)-old_b[6]/12*e**6
    assert [final_g*x*final_g for x in normal] == beta_star
    print(json.dumps({
        'arithmetic':'exact Q and polynomial identities over Q',
        'pivot_size':20,'pivot_determinant':str(determinant),
        'rank20_ideal':['b0-6','b1+5','b2-2','b3+1/5','b4+2/15','b5+b6/8-1/30'],
        'triangular_pivot_factors':[str(x) for x in factors]+['1920'],
        'residual_gauge':'b5 -> b5-3*t/2, b6 -> b6+12*t',
        'canonical_b':[str(representative[x]) for x in b],
        'known_Jordanian_product_exactly_identified':True,
        'second_net_septic_factorization':str(septic_determinant),
        'dual_discriminant_conics_checked':True,
        'tangent_dominant_first_net_checked':True,
        'tangent_dominant_nilpotent_lifts_checked':True,
        'tangent_dominant_small_factors_checked':True,
        'tangent_dominant_four_three_pairs_checked':True,
        'rank_six_line_pencil_weight_assignments_excluded':33,
        'rank_five_purely_singular_pencil_weight_assignments_excluded':34,
        'rank_five_regular_root_off_marked_points_excluded':True,
        'rank_five_regular_root_marked_cases_excluded':4*3*31,
        'rank_three_line_small_quotients_petri_checked':True,
        'rank_three_line_four_four_pencils_checked':True,
        'rank_three_line_four_four_residual_petri_excluded':True,
        'rank_three_line_stable_factor_ranks_checked':True,
        'rank_three_line_repeated_three_factor_excluded':True,
        'rank_three_line_last_partition_excluded':True,
        'four_lines_two_lines_one_generator_cases_excluded':600,
        'four_lines_two_lines_two_generator_weight_distributions_excluded':43,
        'three_lines_two_lines_weight_distributions_excluded':5493,
        'scope':'all Schur Ga-equivariant completions with C=F=J7; other Jordan types excluded only by a separate theorem'
    },indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[1])
    main(parser.parse_args().repo_root)
