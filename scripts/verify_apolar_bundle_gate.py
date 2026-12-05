#!/usr/bin/env python3
"""Exact checks of the finite apolar bundle criterion and its two obstructions.

The general equivalence is proved in papers/sections/apolar-completion.tex.
These independent polynomial checks distinguish the Pfaffian obstruction from
the rank-two-quadric obstruction.  All calculations are over Q.
"""
from itertools import combinations
import json
import sympy as s
import verify_apolar_completion as ap
import verify_classification as cl


def integrability_matrix(q):
    zero = s.zeros(4)
    return s.BlockMatrix([[zero, q[2], -q[1]],
                          [-q[2], zero, q[0]],
                          [q[1], -q[0], zero]]).as_explicit()


def pfaffian(m):
    if m.rows == 0:
        return s.Integer(1)
    return sum((-1)**(j+1)*m[0, j]*pfaffian(
        m.extract([i for i in range(m.rows) if i not in (0, j)],
                  [i for i in range(m.rows) if i not in (0, j)]))
        for j in range(1, m.rows) if m[0, j])


def rank_two_charts(q):
    """True means the rank <= 2 locus is empty on that affine chart of P^2."""
    b = s.symbols('b0:3')
    matrix = sum((b[i]*q[i] for i in range(3)), s.zeros(4))
    triples = list(combinations(range(4), 3))
    minors = [s.expand(matrix.extract(i, j).det())
              for i in triples for j in triples]
    return [list(s.groebner([v.subs(b[a], 1) for v in minors],
                            *[b[i] for i in range(3) if i != a])) == [1]
            for a in range(3)]


def polar_space_dimension(d, p):
    """Dimension of {f cubic : partial_u f is in the net for u in ker p}."""
    x = s.symbols('x0:4')
    directions = cl.kernel(s.Matrix([p]))
    equations = []
    for monomial in ap.TRIPLES:
        f = s.prod(x[i] for i in monomial)
        column = []
        for u in directions.columnspace():
            hessian = s.hessian(sum(u[i]*s.diff(f, x[i]) for i in range(4)), x)
            row = s.Matrix([[hessian[i, j] for i, j in ap.PAIRS]])*d['V']
            column.extend(list(row))
        equations.append(s.Matrix(column))
    return 20-cl.rank_q(s.Matrix.hstack(*equations))


def check(name, q, p, expected_pf, expected_charts, expected_rank):
    d = ap.data(q)
    assert cl.rank_q(d['mu']) == 20
    assert cl.rank_q(ap.common_symmetrizer_map(q)) == 15
    matrix = integrability_matrix(q)
    assert matrix.T == -matrix
    pf = pfaffian(matrix)
    assert pf == expected_pf
    assert pf**2 == matrix.det()
    charts = rank_two_charts(q)
    assert charts == expected_charts
    value = sum((p[i]*d['Z'][7*i:7*(i+1), :] for i in range(4)), s.zeros(7, 8))
    rank = cl.rank_q(value)
    assert rank == expected_rank
    polar_dimension = polar_space_dimension(d, p)
    assert rank + polar_dimension == 7
    print(json.dumps({'case': name, 's': 0, 't': 0,
                      'Pfaffian': str(pf), 'integrability_rank': cl.rank_q(matrix),
                      'rank_two_empty_charts': charts, 'point': p,
                      'syzygy_rank_at_point': rank,
                      'polar_cubic_space_dimension': polar_dimension}), flush=True)


def main():
    # The MU net in the fixed symmetric frame of verify_apolar_completion.py.
    mu = [s.Matrix([[0,0,0,0],[0,0,0,-1],[0,0,2,0],[0,-1,0,0]]),
          s.Matrix([[0,0,0,1],[0,0,-1,0],[0,-1,0,0],[1,0,0,0]]),
          s.Matrix([[0,0,-1,0],[0,2,0,0],[-1,0,0,0],[0,0,0,0]])]
    check('Mukai_Umemura', mu, [1,0,0,0], 5, [True]*3, 6)

    # Pfaffian is nonzero, but Q0 is a rank-two quadric.
    rank_two = [s.diag(1,1,0,0), s.eye(4),
                s.Matrix([[1,1,1,0],[1,2,0,1],[1,0,5,1],[0,1,1,4]])]
    check('rank_two_only', rank_two, [1,0,0,0], -1,
          [False,False,True], 5)

    # Let f=(sum x_i^3+(sum x_i)^3)/6 and p=(1,2,3,4).
    # These are Hessians of partial_{(-2,1,0,0)}, partial_{(-3,0,1,0)},
    # partial_{(-4,0,0,1)} of f.  All three directions annihilate p.
    polar = [s.diag(-2,1,0,0)-s.ones(4),
             s.diag(-3,0,1,0)-2*s.ones(4),
             s.diag(-4,0,0,1)-3*s.ones(4)]
    check('polar_only', polar, [1,2,3,4], 0, [True]*3, 5)


if __name__ == '__main__':
    main()
