#!/usr/bin/env python3
"""Exact example for the smooth-quartic endpoint recognition theorem.

Checks a nonsymmetrizable 4 x 4 net with smooth determinant over Q, constructs
one stable (3,2) endpoint, and checks kappa rank 7 and tangent dimension 1.
This illustrates the theorem; it does not prove AS existence for this net.
Dependency: sympy.  No generated output or caches are required.
"""
import json
import sympy as sp


def main():
    x, y, z = sp.symbols('x y z')
    n = [
        sp.diag(0, 1, 2, 3),
        sp.Matrix([[1, 1, 0, 1], [0, 0, 1, -1],
                   [0, 1, 1, 0], [0, 0, 1, 1]]),
        sp.Matrix([[0, 0, 1, 1], [1, 1, 0, 0],
                   [0, 1, -1, 1], [0, 1, 1, 0]]),
    ]
    determinant = sp.expand((x*n[0] + y*n[1] + z*n[2]).det())
    for coordinate in [x, y, z]:
        variables = [v for v in [x, y, z] if v != coordinate]
        derivatives = [sp.diff(determinant, v).subs(coordinate, 1)
                       for v in [x, y, z]]
        basis = sp.groebner(derivatives, *variables, domain=sp.QQ)
        assert list(basis) == [1]

    m = sp.Matrix(4, 4, sp.symbols('m0:16'))
    equations = []
    for matrix in n:
        skew = m*matrix - (m*matrix).T
        equations += [skew[i, j] for i in range(4) for j in range(i+1, 4)]
    symmetrizer, _ = sp.linear_eq_to_matrix(equations, list(m))
    assert symmetrizer.rank() == 16

    q = sp.eye(4)[:, 0]
    image = sp.Matrix.hstack(*[matrix*q for matrix in n])
    assert image.rank() == 2
    f = sp.Matrix.hstack(*image.T.nullspace())
    psi = sp.Matrix.hstack(*[matrix.T*f for matrix in n])
    assert psi.rank() == 3
    c = sp.Matrix.hstack(*psi.nullspace())
    beta = [c[2*i:2*i+2, :] for i in range(3)]
    assert sp.Matrix.vstack(*beta).rank() == 3  # no common kernel
    assert sp.Matrix.hstack(*beta).rank() == 2  # total surjectivity

    s, t = sp.symbols('s t')
    rows = sp.Matrix.vstack(*[sp.Matrix([[s, t]])*b for b in beta])
    minors = [sp.expand(rows.extract(ii, jj).det())
              for ii in [(0, 1), (0, 2), (1, 2)]
              for jj in [(0, 1), (0, 2), (1, 2)]]
    for fixed, variable in [(s, t), (t, s)]:
        basis = sp.groebner([v.subs(fixed, 1) for v in minors],
                            variable, domain=sp.QQ)
        assert list(basis) == [1]

    kappa = sum((sp.kronecker_product(a, b) for a, b in zip(n, beta)),
                sp.zeros(8, 12))
    assert kappa.rank() == 7
    kernel = sp.Matrix.hstack(*kappa.nullspace())
    cokernel = sp.Matrix.hstack(*kappa.T.nullspace()).T
    petri_columns = []
    for b in range(3):
        for entry in range(6):
            delta = sp.zeros(2, 3)
            delta[entry//3, entry % 3] = 1
            value = cokernel*sp.kronecker_product(n[b], delta)*kernel
            petri_columns.append(sp.Matrix(list(value)))
    petri = sp.Matrix.hstack(*petri_columns)
    assert petri.rank() == 5

    gauge_columns = []
    for size, is_source in [(3, True), (2, False)]:
        for entry in range(size*size):
            elementary = sp.zeros(size)
            elementary[entry//size, entry % size] = 1
            variations = [-b*elementary if is_source else elementary*b
                          for b in beta]
            gauge_columns.append(sp.Matrix([v for b in variations for v in b]))
    gauge = sp.Matrix.hstack(*gauge_columns)
    assert gauge.rank() == 12
    assert petri*gauge == sp.zeros(5, 13)
    assert 18 - petri.rank() - gauge.rank() == 1
    print(json.dumps({
        'field': 'Q',
        'smooth_quartic': True,
        'smoothness_certificate': 'three affine Jacobian ideals equal (1) over Q',
        'symmetrizer_dimension': 0,
        'endpoint_dimension_vector': [3, 2],
        'endpoint_stable': True,
        'kappa_rank': 7,
        'petri_rank': 5,
        'moduli_tangent_dimension': 1,
        'AS_existence_claimed': False,
    }, indent=2))


if __name__ == '__main__':
    main()
