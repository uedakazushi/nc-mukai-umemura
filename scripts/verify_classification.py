#!/usr/bin/env python3
"""Exact finite checks for the Faenzi-type quadratic incidence model.

Install as scripts/verify_classification.py next to compute_hochschild.py.
For a scratch checkout pass --repo-root /absolute/path/to/nc-mukai-umemura.

The algebra table, kernels, tangent maps and orbit ranks are over Q.  For
the larger cyclic-overlap matrices, a rank computation over F_1009 gives
an upper bound on the characteristic-zero kernel dimension.  Explicit
rational contractions of the canonical tensor give the matching lower
bound; both containments are checked over Q.  Thus those reported
dimensions are also characteristic-zero statements, not observations
in one finite characteristic.  These finite checks do NOT certify
Koszul exactness of an arbitrary cyclic completion in every degree.

The degree-four Jacobi convention uses w-rho(w)+rho^2(w)-rho^3(w).
Each summand has a distinct initial vertex, so its overall sign does not
change any relation-support space or overlap computed below.

No generated matrix or large intermediate output is saved.
"""
import argparse
import importlib.util
from itertools import product
from pathlib import Path
import json
import time

import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix

PRIME = 1009
DIMS = [4, 3, 7, 8]


def load_model(repo_root):
    path = repo_root / 'scripts/compute_hochschild.py'
    spec = importlib.util.spec_from_file_location('mu_hochschild', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def domain(matrix):
    return DomainMatrix.from_Matrix(matrix).convert_to(sp.QQ)


def rank_q(matrix):
    return domain(matrix).rank()


def product_is_zero(left, right):
    return domain(left).matmul(domain(right)).is_zero_matrix


def rational(value):
    return sp.Rational(value.numerator, value.denominator)


def block_product(hh, table, i, j, k):
    aa, bb, cc = (hh.block_basis[i, j], hh.block_basis[j, k],
                  hh.block_basis[i, k])
    return sp.Matrix([[rational(table[a, b].get(c, 0))
                       for a in aa for b in bb] for c in cc])


def kernel(matrix):
    columns = matrix.nullspace()
    return sp.Matrix.hstack(*columns) if columns else sp.zeros(matrix.cols, 0)


def right_inverse(matrix):
    _, pivots = matrix.rref()
    pivots = list(pivots)
    assert len(pivots) == matrix.rows
    answer = sp.zeros(matrix.cols, matrix.rows)
    inverse = matrix[:, pivots].inv()
    for i, pivot in enumerate(pivots):
        answer[pivot, :] = inverse[i, :]
    assert matrix * answer == sp.eye(matrix.rows)
    return answer


def left_inverse(matrix):
    return right_inverse(matrix.T).T


def elementary(rows, columns, index):
    answer = sp.zeros(rows, columns)
    answer[index // columns, index % columns] = 1
    return answer


def mod_matrix(matrix, prime=PRIME):
    return np.array([[int(x.p) * pow(int(x.q), -1, prime) % prime
                      for x in matrix.row(i)] for i in range(matrix.rows)],
                    dtype=np.int64)


def rank_mod(hh, matrix, prime=PRIME):
    return hh.rank_mod(mod_matrix(matrix, prime), prime)[0]


def rotated_tensor(tensor, dimensions, start):
    rotated_dims = dimensions[start:] + dimensions[:start]
    values = []
    for indices in product(*map(range, rotated_dims)):
        old = indices[-start:] + indices[:-start] if start else indices
        index = old[0]
        for j in range(1, 4):
            index = index * dimensions[j] + old[j]
        values.append(tensor[index])
    return values, rotated_dims


def flatten(tensor, dimensions, left):
    rows = 1
    for dimension in dimensions[:left]:
        rows *= dimension
    return sp.Matrix(rows, len(tensor) // rows, tensor)


def column_basis(matrix):
    _, pivots = matrix.rref()
    return matrix[:, list(pivots)]


def overlap_constraints(relations, dimensions, start, length):
    """Kernel = intersection of all adjacent quadratic-relation subspaces."""
    matrices = []
    for position in range(length - 1):
        relation_index = (start + position) % 4
        annihilator = kernel(relations[relation_index].T).T
        before = after = 1
        for j in range(position):
            before *= dimensions[(start + j) % 4]
        for j in range(position + 2, length):
            after *= dimensions[(start + j) % 4]
        matrices.append(sp.kronecker_product(sp.eye(before), annihilator,
                                             sp.eye(after)))
    return sp.Matrix.vstack(*matrices)


def build_fiber(hh, tau):
    table = hh.twist(hh.Q(tau))
    ab = block_product(hh, table, 0, 1, 2)
    bc = block_product(hh, table, 1, 2, 3)
    assert rank_q(ab) == 8 and rank_q(bc) == 7
    r, s = kernel(ab), kernel(bc)
    constraints = sp.Matrix.vstack(sp.kronecker_product(ab, sp.eye(7)),
                                  sp.kronecker_product(sp.eye(4), bc))
    k = kernel(constraints)
    assert k.shape == (84, 8)
    quotient = (block_product(hh, table, 0, 1, 3) *
                sp.kronecker_product(sp.eye(4), bc))
    assert rank_q(quotient) == 8
    assert product_is_zero(quotient, sp.kronecker_product(r, sp.eye(7)))
    assert product_is_zero(quotient, sp.kronecker_product(sp.eye(4), s))
    return {'ab': ab, 'bc': bc, 'R': r, 'S': s, 'K': k,
            'triple_quotient': quotient}


def verify_tensor(hh, fiber):
    k = fiber['K']
    tensor = [k[i, j] for i in range(84) for j in range(8)]
    relations, pair_ranks, one_ranks = [], [], []
    for start in range(4):
        rotated, dims = rotated_tensor(tensor, DIMS, start)
        relation = column_basis(flatten(rotated, dims, 2))
        relations.append(relation)
        pair_ranks.append(relation.cols)
        one_ranks.append(rank_mod(hh, flatten(rotated, dims, 1)))
    assert pair_ranks == [4, 14, 4, 14]
    assert one_ranks == DIMS  # maximal rank mod p also certifies rank over Q
    triples, quartics = [], []
    for start in range(4):
        rotated, dims = rotated_tensor(tensor, DIMS, start)
        m3 = overlap_constraints(relations, DIMS, start, 3)
        contraction = flatten(rotated, dims, 3)
        assert product_is_zero(m3, contraction)
        lower = rank_mod(hh, contraction)
        upper = m3.cols - rank_mod(hh, m3)
        assert lower == upper == dims[3]
        triples.append(lower)
        m4 = overlap_constraints(relations, DIMS, start, 4)
        assert product_is_zero(m4, sp.Matrix(rotated))
        assert m4.cols - rank_mod(hh, m4) == 1
        quartics.append(1)
    return {'one_factor_ranks_Q': one_ranks,
            'adjacent_flattening_ranks_Q': pair_ranks,
            'cubic_overlap_dimensions_Q': triples,
            'quartic_overlap_dimensions_Q': quartics,
            'overlap_proof': 'explicit Q-kernels and F_1009 rank bounds'}


def verify_tangents(fiber, tau):
    ab, bc = fiber['ab'], fiber['bc']
    r, s, k = fiber['R'], fiber['S'], fiber['K']
    quotient = fiber['triple_quotient']
    kr = sp.kronecker_product(left_inverse(r), sp.eye(7)) * k
    ks = sp.kronecker_product(sp.eye(4), left_inverse(s)) * k
    lift_ab, lift_bc = right_inverse(ab), right_inverse(bc)
    columns = []
    for index in range(32):
        change = lift_ab * elementary(8, 4, index)
        value = quotient * sp.kronecker_product(change, sp.eye(7)) * kr
        columns.append(sp.Matrix(list(value)))
    for index in range(98):
        change = lift_bc * elementary(7, 14, index)
        value = -quotient * sp.kronecker_product(sp.eye(4), change) * ks
        columns.append(sp.Matrix(list(value)))
    tangent = sp.Matrix.hstack(*columns)
    assert tangent.shape == (64, 130)
    net_columns = []
    for index in range(16):
        value = ab * sp.kronecker_product(elementary(4, 4, index), sp.eye(3)) * r
        net_columns.append(sp.Matrix(list(value)))
    for index in range(9):
        value = ab * sp.kronecker_product(sp.eye(4), elementary(3, 3, index)) * r
        net_columns.append(sp.Matrix(list(value)))
    net_orbit = sp.Matrix.hstack(*net_columns)
    c_columns = []
    for index in range(49):
        value = bc * sp.kronecker_product(sp.eye(3), elementary(7, 7, index)) * s
        c_columns.append(sp.Matrix(list(value)))
    c_orbit = sp.Matrix.hstack(*c_columns)
    # The fixed-R0 tangent contains the full GL(C)-orbit, over Q.
    assert product_is_zero(tangent[:, 32:], c_orbit)
    all_rank = rank_q(tangent)
    fiber_rank = rank_q(tangent[:, 32:])
    net_rank = rank_q(net_orbit)
    c_rank = rank_q(c_orbit)
    assert all_rank == (50 if tau == 0 else 60)
    assert fiber_rank == 50 and c_rank == 48
    assert net_rank == (20 if tau == 0 else 22)
    # c_orbit is also the full linear equation for End(C) preserving S.
    # Its kernel is one-dimensional and contains the identity, so all
    # invertible stabilizers are scalars (not just their Lie algebra).
    return {'incidence_tangent_dimension_Q': 130 - all_rank,
            'fixed_first_net_tangent_dimension_Q': 98 - fiber_rank,
            'first_net_orbit_dimension_Q': net_rank,
            'first_net_stabilizer_dimension_Q': 25 - net_rank,
            'GL7_stabilizer_of_R13_dimension_Q': 49 - c_rank,
            'image_of_tangent_in_first_net_Q': 32 - all_rank + fiber_rank}


def verify_degenerate_incidence():
    # R=A*b2; S=b0*C + b1*<c0,...,c4> + b2*<c0,c1>.
    r = sp.zeros(12, 4)
    for a in range(4):
        r[3 * a + 2, a] = 1
    s_positions = list(range(7)) + list(range(7, 12)) + [14, 15]
    s = sp.zeros(21, 14)
    for column, position in enumerate(s_positions):
        s[position, column] = 1
    ab, bc = kernel(r.T).T, kernel(s.T).T
    k = kernel(sp.Matrix.vstack(sp.kronecker_product(ab, sp.eye(7)),
                               sp.kronecker_product(sp.eye(4), bc)))
    assert k.shape == (84, 8)
    tensor = [k[i, j] for i in range(84) for j in range(8)]
    rotated, dims = rotated_tensor(tensor, DIMS, 1)
    bc_support = rank_q(flatten(rotated, dims, 2))
    assert bc_support == 2 < 14
    return {'cubic_intersection_dimension_Q': k.cols,
            'R13_dimension': 14, 'canonical_tensor_BC_support_rank_Q': bc_support,
            'conclusion': 'incidence condition alone is insufficient for geometric AS completion'}


def verify_first_relation_net(hh, sp):
    t = sp.Symbol('t')
    x = sp.symbols('x0:3')
    aa, bb, cc = (hh.block_basis[key] for key in [(0,1),(1,2),(0,2)])
    table = hh.twist(t)
    multiplication = sp.Matrix([
        [sp.sympify(table[a,b].get(c,0)) for a in aa for b in bb]
        for c in cc
    ])
    pivots = multiplication.subs(t,0).rref()[1]
    free = [j for j in range(12) if j not in pivots]
    assert free == [3, 6, 9, 10]
    pivot_matrix = multiplication[:,list(pivots)]
    assert sp.factor(pivot_matrix.det()) == -128
    relation = sp.zeros(12,4)
    dependent = -pivot_matrix.inv()*multiplication[:,free]
    for i,p in enumerate(pivots):
        for j in range(4):
            relation[p,j] = sp.factor(dependent[i,j])
    for j,p in enumerate(free):
        relation[p,j] = 1
    assert multiplication*relation == sp.zeros(8,4)
    net = sp.Matrix(4,4,lambda i,j:sum(x[b]*relation[3*i+b,j] for b in range(3)))
    x0, x1, x2 = x
    expected_net = sp.Matrix([
        [3*t*x0/2-x1, -3*t**2*x0/4+7*t*x1/4-x2/2,
         -3*t**3*x0/8-3*t**2*x1/8+t*x2/4,
         15*t**3*x1/8-3*t**2*x2/4],
        [x0, -x1/2, 9*t*x1/4-2*x2, -15*t**2*x1/4+3*t*x2],
        [0, x0, x1, -5*t*x1/2-x2],
        [0, 0, x0, x1]])
    assert net == expected_net
    q = x[0]*x[2]-x[1]**2-t*x[0]*x[1]
    assert sp.factor(net.det()-q*(q+12*t**2*x[0]**2)/2) == 0
    output = []
    for tau in [0,1]:
        r = relation.subs(t,tau)
        m = multiplication.subs(t,tau)
        nets = [sp.Matrix(4,4,lambda i,j:r[3*i+b,j]) for b in range(3)]
        entries = sp.symbols('s0:16')
        symmetrizer = sp.Matrix(4,4,entries)
        equations = [(symmetrizer*n)[i,j]-(symmetrizer*n)[j,i]
                     for n in nets for i in range(4) for j in range(i+1,4)]
        matrix = sp.linear_eq_to_matrix(equations,entries)[0]
        solutions = matrix.nullspace()
        assert len(solutions) == (1 if tau==0 else 0)
        if tau==0:
            assert sp.Matrix(4,4,list(solutions[0])).det() != 0
            explicit_s = sp.Matrix([[0,0,0,-1],[0,0,sp.Rational(1,2),0],
                                    [0,-1,0,0],[1,0,0,0]])
            assert explicit_s.det() == sp.Rational(1,2)
            assert all(explicit_s*n == (explicit_s*n).T for n in nets)
        orbit_columns = []
        for size in [4,3]:
            for i in range(size):
                for j in range(size):
                    e = sp.zeros(size); e[i,j] = 1
                    infinitesimal = (sp.kronecker_product(e,sp.eye(3)) if size==4
                                     else sp.kronecker_product(sp.eye(4),e))
                    orbit_columns.append(sp.Matrix(list(m*infinitesimal*r)))
        orbit_dimension = sp.Matrix.hstack(*orbit_columns).rank()
        assert orbit_dimension == (20 if tau==0 else 22)
        output.append({'tau':tau,'symmetrizer_dimension':len(solutions),
                       'net_orbit_dimension':orbit_dimension,
                       'net_stabilizer_dimension':25-orbit_dimension})
    return {'kernel_pivot_determinant':-128,
            'determinant':'q_t*(q_t+12*t^2*x0^2)/2',
            'q_t':'x0*x2-x1^2-t*x0*x1',
            'fibres':output}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    hh = load_model(args.repo_root)
    report = {'fibers': [], 'rational_arithmetic': True, 'rank_prime': PRIME}
    for tau in (0, 1):
        started = time.monotonic()
        fiber = build_fiber(hh, tau)
        row = {'tau': tau, 'initial_cubic_syzygy_dimension_Q': fiber['K'].cols}
        if tau == 1:
            beta_sum = sum((fiber['bc'][:, 7*b:7*(b+1)] for b in range(3)), sp.zeros(7))
            det_beta_sum = beta_sum.det()
            assert det_beta_sum == 107053056
            row['second_net_invertible_member_Q'] = {
                'coordinates': [1, 1, 1], 'determinant': int(det_beta_sum)}
        row.update(verify_tensor(hh, fiber))
        row.update(verify_tangents(fiber, tau))
        row['seconds'] = round(time.monotonic() - started, 3)
        report['fibers'].append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
    report['first_relation_net'] = verify_first_relation_net(hh, sp)
    report['non_AS_incidence_example'] = verify_degenerate_incidence()
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
