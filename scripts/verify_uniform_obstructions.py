#!/usr/bin/env python3
"""Exact finite checks for uniform symmetry and Petri obstructions.

The two known fibers are reconstructed from the existing rational algebra
table.  All kernels, Petri ranks, gauge ranks, and zero products below are
computed over Q; there is no reduction modulo a prime or numerical sampling.
This checks the new linear-algebra formulas, not all AS conditions.

The reusable explicit_petri_quartics, determinant_differential, and
joint_kernel_ranks functions are
also exact.  Evaluations at (i,j,1), i+j<=n, represent a homogeneous degree-n
polynomial faithfully.  The determinant-fixed matrix obstruction requires a
Schur net, nonzero determinant, and contraction rank 20.  Corank one at EVERY
point of its determinant divisor gives the Picard interpretation and the
full rank of the determinant differential.  Local freeness of the reflected
Steiner sheaf is an additional hypothesis for the ordinary bundle-Petri
interpretation only.  Conversely, a full-rank determinant differential
certifies corank one at every point of a nonzero determinant divisor: a
corank-two point would annihilate every cofactor and hence the whole image
of that differential.  No Picard exclusion is asserted here for the two
known fibers.  A negative control shows a zero determinant-fixed tangent
with a nonzero terminal obstruction caused by moving the determinant curve;
its corank-one assertion follows from the exact full-rank differential,
without requiring a new smoothness computation.

Dependencies: requirements.txt (SymPy 1.14.0, NumPy, python-flint 0.9.0).
No matrices, logs, or generated certificates are saved.
"""

import argparse
import json
from functools import lru_cache
from pathlib import Path
import time

import sympy as sp
from sympy.polys.matrices import DomainMatrix

import verify_classification as cl


def rank_q(matrix):
    return DomainMatrix.from_Matrix(matrix).convert_to(sp.QQ).rank()


def flat(matrix):
    """Row-major coordinates, matching verify_classification.elementary."""
    return list(matrix)


def flat_net(net):
    return sp.Matrix([value for matrix in net for value in matrix])


def contraction_petri(first, second):
    """Return kappa, right kernel K, quotient Q, and both raw Petri maps.

    First/second variations have respectively 3*m*m and 3*n*n coordinates.
    No endpoint-gate hypothesis is needed to construct these matrices.
    """
    assert len(first) == len(second) == 3
    m, n = first[0].rows, second[0].rows
    assert all(matrix.shape == (m, m) for matrix in first)
    assert all(matrix.shape == (n, n) for matrix in second)
    kappa = sum((sp.kronecker_product(first[b], second[b]) for b in range(3)),
                sp.zeros(m*n))
    kernel = cl.kernel(kappa)
    quotient = cl.kernel(kappa.T).T
    qblocks = [quotient[:, a*n:(a+1)*n] for a in range(m)]
    kblocks = [kernel[r*n:(r+1)*n, :] for r in range(m)]
    incoming = []
    for b in range(3):
        for a in range(m):
            for r in range(m):
                incoming.append(sp.Matrix(flat(qblocks[a]*second[b]*kblocks[r])))
    outgoing = []
    for b in range(3):
        contracted_q = [
            sum((first[b][a, r]*qblocks[a] for a in range(m)),
                sp.zeros(quotient.rows, n))
            for r in range(m)]
        for f in range(n):
            for c in range(n):
                value = sum((contracted_q[r][:, f]*kblocks[r][c, :]
                             for r in range(m)),
                            sp.zeros(quotient.rows, kernel.cols))
                outgoing.append(sp.Matrix(flat(value)))
    return (kappa, kernel, quotient, sp.Matrix.hstack(*incoming),
            sp.Matrix.hstack(*outgoing))


def paired_gauge(first, second):
    """Raw GL(R)xGL(A)xGL(C)xGL(F)xGL(B) infinitesimal action.

    The two arrow actions are contragredient.  The returned matrix has
    3*m*m+3*n*n rows and 2*m*m+2*n*n+9 columns.
    """
    m, n = first[0].rows, second[0].rows
    zero_first, zero_second = sp.zeros(3*m*m, 1), sp.zeros(3*n*n, 1)
    columns = []
    for index in range(m*m):
        x = cl.elementary(m, m, index)
        columns.append(flat_net([-matrix*x for matrix in first]).col_join(zero_second))
    for index in range(m*m):
        y = cl.elementary(m, m, index)
        columns.append(flat_net([y*matrix for matrix in first]).col_join(zero_second))
    for index in range(n*n):
        x = cl.elementary(n, n, index)
        columns.append(zero_first.col_join(flat_net([-matrix*x for matrix in second])))
    for index in range(n*n):
        y = cl.elementary(n, n, index)
        columns.append(zero_first.col_join(flat_net([y*matrix for matrix in second])))
    for index in range(9):
        g = cl.elementary(3, 3, index)
        dn = [sum((g[i, j]*first[j] for j in range(3)), sp.zeros(m))
              for i in range(3)]
        db = [-sum((g[j, i]*second[j] for j in range(3)), sp.zeros(n))
              for i in range(3)]
        columns.append(flat_net(dn).col_join(flat_net(db)))
    return sp.Matrix.hstack(*columns)


@lru_cache(maxsize=None)
def unisolvent_points(degree):
    """Affine triangular lattice, unisolvent in total degree <= degree.

    Falling factorial monomials give the standard triangular interpolation
    argument.  Dehomogenization at z=1 identifies the relevant polynomial
    space with homogeneous ternary forms of degree 'degree'.
    """
    if degree < 0:
        raise ValueError('degree must be nonnegative')
    return tuple((i, j, 1) for i in range(degree+1)
                 for j in range(degree+1-i))


def adjugate_q(matrix, coefficients=None):
    """Cayley--Hamilton adjugate, valid also at singular matrices."""
    n = matrix.rows
    if coefficients is None:
        coefficients = matrix.charpoly().all_coeffs()
    result = sp.eye(n)
    for coefficient in coefficients[1:n]:
        result = matrix * result + coefficient * sp.eye(n)
    return (-1)**(n-1) * result


def explicit_petri_numerators(net, cotangent, point):
    """Return I_i(W)=tr(adj(beta)(beta_j W_i beta_k-beta_k W_i beta_j)).

For each cyclic (i,j,k), I_i=x_i^2 mu(W), identically as polynomials.
No inverse of beta is used, so this works on the determinant curve too.
"""
    n = net[0].rows
    assert cotangent.rows == 3*n*n
    matrix = sum((point[i] * net[i] for i in range(3)), sp.zeros(n))
    adj = adjugate_q(matrix)
    rows = []
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        # trace(adj beta_j W_i beta_k-adj beta_k W_i beta_j)
        # = trace((beta_k adj beta_j-beta_j adj beta_k) W_i).
        h = net[k]*adj*net[j] - net[j]*adj*net[k]
        rows.append(sp.Matrix(1,n*n,list(h))*cotangent[i*n*n:(i+1)*n*n,:])
    return rows


def explicit_petri_quartics(net, cotangent):
    """Compute the 15 x dim(cotangent) coefficient matrix for n=7.

The coefficient basis is x^a y^b z^(4-a-b), with a ascending and then b
ascending.  Twenty-eight degree-six unisolvent evaluations establish the
polynomial degree bound and all three chart identities, not just samples.
"""
    assert net[0].rows == 7
    points = unisolvent_points(6)
    mon6 = [(a,b) for a in range(7) for b in range(7-a)]
    mon4 = [(a,b) for a in range(5) for b in range(5-a)]
    vandermonde = sp.Matrix([[x**a*y**b for a,b in mon6] for x,y,z in points])
    all_numerators = [explicit_petri_numerators(net,cotangent,p) for p in points]
    zchart = sp.Matrix.vstack(*[rows[2] for rows in all_numerators])
    coeff6 = vandermonde.inv()*zchart
    for row,(a,b) in enumerate(mon6):
        if a+b > 4:
            assert coeff6[row,:] == sp.zeros(1,cotangent.cols)
    coeff4 = sp.Matrix.vstack(*[coeff6[mon6.index(exponent),:] for exponent in mon4])
    # Each side is homogeneous of degree six.  This unisolvent check is
    # therefore a complete polynomial identity certificate over Q.
    for point, rows in zip(points,all_numerators):
        x,y,z=point
        mu = sp.Matrix([[x**a*y**b for a,b in mon4]])*coeff4
        for i in range(3):
            assert rows[i] == point[i]**2*mu
    return coeff4, mon4


def determinant_differential(net):
    """Return (D, determinant_values, points) in exact evaluation coordinates.

    D maps the 3*n*n raw net variations to degree-n determinant variations.
    This is the full affine differential, not its quotient by the determinant
    line or by projective coordinate changes.  It works also when det is zero
    or the matrix at an evaluation point is singular.
    """
    if len(net) != 3 or not net or net[0].rows != net[0].cols:
        raise ValueError('a ternary square matrix net is required')
    n = net[0].rows
    if n == 0 or any(matrix.shape != (n, n) for matrix in net):
        raise ValueError('the three positive matrix sizes must agree')
    rows, values = [], []
    points = unisolvent_points(n)
    for point in points:
        matrix = sum((point[b]*net[b] for b in range(3)), sp.zeros(n))
        coefficients = matrix.charpoly().all_coeffs()
        # Cayley-Hamilton gives the adjugate without an inverse; this also
        # handles singular evaluations, where differentiating by inversion
        # would be invalid.
        adjugate = adjugate_q(matrix, coefficients)
        values.append((-1)**n*coefficients[n])
        rows.append([point[b]*adjugate[c, r]
                     for b in range(3) for r in range(n) for c in range(n)])
    differential, determinant_values = sp.Matrix(rows), sp.Matrix(values)
    assert differential*flat_net(net) == n*determinant_values
    return differential, determinant_values, points


def joint_kernel_ranks(petri, determinant):
    """Exact joint-rank bookkeeping; geometric applicability is external."""
    if petri.cols != determinant.cols:
        raise ValueError('the two maps must have the same domain')
    rp, rd = rank_q(petri), rank_q(determinant)
    joint = rank_q(petri.col_join(determinant))
    return {'domain_dimension': petri.cols,
            'petri_rank': rp, 'determinant_rank': rd, 'joint_rank': joint,
            'petri_rank_on_determinant_kernel': joint-rd,
            'determinant_rank_on_petri_kernel': joint-rp,
            'common_kernel_dimension': petri.cols-joint}


def dual_support_petri(petri, determinant, determinant_values):
    """Construct the full dual support map, without choosing a Picard split.

    The determinant differential must be onto the full affine polynomial
    space.  Solve L^t w = D^t a.  Projection to w identifies this solution
    space with ker(mu); projection to a is the secondary map nu.  Geometric
    applicability (Schur, nonzero det, rank kappa) is checked by the caller.
    The equation a(det)=0 is verified, not imposed by deleting a coordinate.
    """
    if petri.cols != determinant.cols:
        raise ValueError('the two maps must have the same raw domain')
    if determinant_values.shape != (determinant.rows, 1):
        raise ValueError('determinant values must use the differential coordinates')
    if rank_q(determinant) != determinant.rows:
        raise ValueError('the affine determinant differential must be onto')
    relation = petri.T.row_join(-determinant.T)
    graph = cl.kernel(relation)
    w, nu = graph[:petri.rows, :], graph[petri.rows:, :]
    assert cl.product_is_zero(relation, graph)
    assert rank_q(w) == graph.cols
    assert cl.product_is_zero(determinant_values.T, nu)
    rank_mu = petri.rows-graph.cols
    rank_nu = rank_q(nu)
    assert rank_q(petri) == rank_mu+rank_nu
    return {'trace_rank': rank_mu,
            'trace_kernel_dimension': graph.cols,
            'secondary_support_rank': rank_nu,
            'secondary_target_dimension': determinant.rows-1,
            'secondary_support_cokernel_dimension': determinant.rows-1-rank_nu,
            'annihilates_determinant_line': True}


def verify_fiber(hh, tau):
    fiber = cl.build_fiber(hh, tau)
    first = [sp.Matrix(4, 4, lambda a, r: fiber['R'][a*3+b, r])
             for b in range(3)]
    second = [fiber['bc'][:, b*7:(b+1)*7] for b in range(3)]
    kappa, kernel, quotient, incoming, outgoing = contraction_petri(first, second)
    assert kappa.shape == (28, 28) and rank_q(kappa) == 20
    assert kernel.shape == (28, 8) and quotient.shape == (8, 28)
    assert cl.product_is_zero(kappa, kernel)
    assert cl.product_is_zero(quotient, kappa)
    assert incoming.shape == (64, 48) and outgoing.shape == (64, 147)
    ri, ro = rank_q(incoming), rank_q(outgoing)
    assert (ri, ro) == (17, 50)
    joint = incoming.row_join(outgoing)
    gauge = paired_gauge(first, second)
    assert joint.shape == (64, 195) and gauge.shape == (195, 139)
    assert cl.product_is_zero(joint, gauge)
    assert rank_q(gauge[:48, :32]) == 31
    assert rank_q(gauge[48:, 32:130]) == 97
    rj, rg = rank_q(joint), rank_q(gauge)
    h1, h2, h3 = 136-rg, 195-rj-rg, 64-rj
    dimension_intersection = ri+ro-rj
    expected = {0: ((3, 12, 14), 17), 1: ((1, 0, 4), 7)}
    assert ((h1, h2, h3), dimension_intersection) == expected[tau]
    assert h2 == dimension_intersection-8+h1
    assert h3 == dimension_intersection-3
    assert h2-h1 == h3-5
    return {'tau': tau, 'contraction_rank': 20,
            'incoming_Petri_rank': ri, 'outgoing_Petri_rank': ro,
            'joint_Petri_rank': rj, 'full_gauge_rank': rg,
            'Petri_image_intersection_dimension': dimension_intersection,
            'HH_dimensions_1_2_3': [h1, h2, h3],
            'Picard_exclusion_asserted': False}


def verify_block_sl2_identity():
    a1, a2, b1, b2, v1, v2 = sp.symbols('a1 a2 b1 b2 v1 v2')
    a, b = sp.Matrix([[a1, a2]]), sp.Matrix([b1, b2])
    v, pairing = sp.Matrix([v1, v2]), sp.Matrix([[-v2, v1]])
    z = sp.Matrix([-a2, a1])*sp.Matrix([[-b2, b1]])
    matrix = sp.BlockMatrix([[sp.zeros(2), v*a], [b*pairing, sp.zeros(2)]]).as_explicit()
    centralizer = sp.diag(sp.zeros(2), z)
    assert (a*z).applyfunc(sp.expand) == sp.zeros(1, 2)
    assert (z*b).applyfunc(sp.expand) == sp.zeros(2, 1)
    assert (centralizer*matrix-matrix*centralizer).applyfunc(sp.expand) == sp.zeros(4)
    return 'symbolic aZ=Zb=0 and commutator identity; nonzero Z existence is proved in the text'


def verify_septic_negative_control():
    """The determinant-fixed obstruction alone misses a known non-AS point.

    Import only data(); do not execute the pre-existing case-by-case suite.
    Smoothness of this septic is certified by the three F_101 Jacobian
    charts in verify_smooth_septic_non_as.py; those charts are not rerun here.
    The matrix inequalities and the positive terminal Ext dimension below
    are established here independently over Q and do not require that
    smoothness certificate.
    """
    from verify_smooth_septic_non_as import data

    second, _, _, _, first = data()
    kappa, kernel, quotient, incoming, outgoing = contraction_petri(first, second)
    assert rank_q(kappa) == 20
    assert kernel.shape == (28, 8) and quotient.shape == (8, 28)
    ri, ro = rank_q(incoming), rank_q(outgoing)
    assert (ri, ro) == (17, 38)
    gauge = paired_gauge(first, second)
    gauge_first, gauge_second = gauge[:48, :32], gauge[48:, 32:130]
    rg_first, rg_second = rank_q(gauge_first), rank_q(gauge_second)
    assert (rg_first, rg_second) == (29, 97)
    assert cl.product_is_zero(incoming, gauge_first)
    assert cl.product_is_zero(outgoing, gauge_second)
    first_end, second_end = 32-rg_first, 98-rg_second
    assert (first_end, second_end) == (3, 1)
    initial_ext2, terminal_ext2 = 48-ri-rg_first, 147-ro-rg_second
    assert (initial_ext2, terminal_ext2) == (2, 12)

    determinant, values, _ = determinant_differential(second)
    assert values != sp.zeros(values.rows, 1)
    stats = joint_kernel_ranks(outgoing, determinant)
    assert stats['determinant_rank'] == 36
    # Evaluation on the degree-seven unisolvent lattice is an isomorphism
    # on H^0(P^2,O(7)).  Thus this rank is global surjectivity, and a point
    # where all cofactors vanish would contradict it.  On the nonzero
    # determinant divisor, every matrix consequently has corank exactly one.
    corank_one_certified = stats['determinant_rank'] == values.rows
    assert corank_one_certified
    assert stats['joint_rank'] == 51
    assert stats['common_kernel_dimension'] == 96
    # The gauge image moves det only by a scalar, with a nonzero scaling
    # direction.  Its determinant-fixed subspace therefore has dimension 96.
    assert rank_q(determinant*gauge_second) == 1
    fixed_tangent_mod_gauge = stats['common_kernel_dimension']-(rg_second-1)
    assert fixed_tangent_mod_gauge == 0
    projective_support_motion = stats['joint_rank']-ro-1
    assert projective_support_motion == 12
    assert terminal_ext2 == fixed_tangent_mod_gauge+projective_support_motion
    dual_support = dual_support_petri(outgoing, determinant, values)
    assert dual_support['trace_rank'] == 15
    assert dual_support['trace_kernel_dimension'] == 49
    assert dual_support['secondary_support_rank'] == 23
    assert dual_support['secondary_support_cokernel_dimension'] == 12
    # Direct quartic representatives independently recover the abstract
    # Picard kernel.  Degree-six unisolvent interpolation certifies the
    # three chart identities and polynomial divisibility exactly.
    cotangent = outgoing.T
    for col in range(cotangent.cols):
        ws = [sp.Matrix(7, 7, list(cotangent[i*49:(i+1)*49, col])).T
              for i in range(3)]
        assert sum((second[i]*ws[i] for i in range(3)), sp.zeros(7)) == sp.zeros(7)
        assert sum((ws[i]*second[i] for i in range(3)), sp.zeros(7)) == sp.zeros(7)
    quartics, monomials = explicit_petri_quartics(second, cotangent)
    assert quartics.shape == (15, 64) and rank_q(quartics) == 15
    graph = cl.kernel(outgoing.T.row_join(-determinant.T))
    assert graph.cols == 49 and rank_q(graph[:64, :]) == 49
    assert cl.product_is_zero(quartics, graph[:64, :])
    explicit_trace = {'matrix_shape': [15, 64], 'rank': 15,
                      'kernel_dimension': 49, 'all_gauge_annihilators': True,
                      'degree_six_identity_certificate_points': 28,
                      'three_chart_formulas_and_divisibility': True,
                      'kernel_agrees_with_dual_support_graph': True}
    # The geometric 14-parameter slice (d_i,w_i) has a two-equation smooth
    # incidence fiber.  Check its tangent and determinant immersion using
    # the full raw maps, independently of the dimension bookkeeping above.
    slice_columns = []
    for i in range(7):
        diagonal = cl.elementary(7, 7, i*7+i)
        slice_columns.append(flat_net([sp.zeros(7), diagonal, 2*i*diagonal]))
    for i in range(7):
        row = sp.zeros(1, 7)
        row[0, i] = 1
        slice_columns.append(flat_net([sp.zeros(7), sp.zeros(7), sp.ones(7, 1)*row]))
    slice_tangent = sp.Matrix.hstack(*slice_columns)
    slice_equations = outgoing*slice_tangent
    assert rank_q(slice_equations) == 2
    assert rank_q(determinant*slice_tangent) == 14
    slice_fiber = cl.kernel(slice_equations)
    assert slice_fiber.cols == 12
    assert rank_q(determinant*slice_tangent*slice_fiber) == 12
    return {'source': 'verify_smooth_septic_non_as.data()',
            'contraction_rank': 20, 'incoming_Petri_rank': ri,
            'outgoing_Petri_rank': ro, 'first_net_End_dimension': first_end,
            'second_net_End_dimension': second_end,
            'first_net_gauge_rank': rg_first, 'second_net_gauge_rank': rg_second,
            'initial_gate_passes': False, 'initial_Ext2_dimension': initial_ext2,
            'terminal_Ext2_dimension': terminal_ext2,
            'determinant_differential_rank': stats['determinant_rank'],
            'corank_one_certified_by_full_determinant_derivative': corank_one_certified,
            'determinant_Petri_joint_rank': stats['joint_rank'],
            'common_kernel_dimension': stats['common_kernel_dimension'],
            'determinant_fixed_tangent_mod_gauge_dimension': fixed_tangent_mod_gauge,
            'projective_support_deformation_dimension': projective_support_motion,
            'dual_support_Petri': dual_support,
            'explicit_adjugate_Petri_quartics': explicit_trace,
            'geometric_slice_dimensions': {'parameters': 14, 'independent_equations': 2,
                                           'smooth_fiber': 12, 'support_differential_rank': 12},
            'smoothness_scope': 'existing three F_101 Jacobian charts in source; not rerun here',
            'conclusion': 'zero determinant-fixed kernel does not imply terminal rigidity'}


def verify_determinant_utility():
    for degree in (4, 7):
        powers = [(a, b) for a in range(degree+1) for b in range(degree+1-a)]
        evaluation = sp.Matrix([[x**a*y**b for a, b in powers]
                                for x, y, _ in unisolvent_points(degree)])
        assert rank_q(evaluation) == len(powers)
    net = [sp.eye(2), sp.Matrix([[0, 1], [1, 0]]), sp.diag(1, -1)]
    differential, values, points = determinant_differential(net)
    x, y, z, t = sp.symbols('x y z t')
    for column in range(12):
        arrow, index = divmod(column, 4)
        matrix = x*net[0]+y*net[1]+z*net[2]
        change = (x, y, z)[arrow]*cl.elementary(2, 2, index)
        derivative = sp.diff((matrix+t*change).det(), t).subs(t, 0)
        evaluated = sp.Matrix([derivative.subs({x: p[0], y: p[1], z: p[2]}) for p in points])
        assert differential[:, column] == evaluated
    result = joint_kernel_ranks(sp.zeros(0, 12), differential)
    assert result['petri_rank_on_determinant_kernel'] == 0
    assert result['determinant_rank'] == result['joint_rank'] == 6
    assert values != sp.zeros(values.rows, 1)
    return {'unisolvent_degrees_checked': [4, 7],
            'determinant_derivative_columns_checked_symbolically': 12,
            'affine_determinant_differential_rank_example': 6}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    started = time.monotonic()
    hh = cl.load_model(args.repo_root.resolve())
    results = [verify_fiber(hh, tau) for tau in (0, 1)]
    symbolic = verify_block_sl2_identity()
    determinant = verify_determinant_utility()
    negative_control = verify_septic_negative_control()
    print(json.dumps({'field': 'Q', 'known_fibers': results,
                      'block_SL2_check': symbolic, 'determinant_utility': determinant,
                      'septic_negative_control': negative_control,
                      'elapsed_seconds': round(time.monotonic()-started, 3)}, indent=2))
    print('All uniform-obstruction finite checks passed exactly over Q.')


if __name__ == '__main__':
    main()
