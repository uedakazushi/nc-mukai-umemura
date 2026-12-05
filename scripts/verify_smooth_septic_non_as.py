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
        'AS': False,
    }, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rational-smoothness', action='store_true')
    main(parser.parse_args().rational_smoothness)
