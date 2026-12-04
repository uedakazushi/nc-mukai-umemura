#!/usr/bin/env python3
"""Exact verification of a 92-dimensional non-AS incidence component.

Install next to verify_classification.py and compute_hochschild.py.  In
scratch, use --repo-root /absolute/path/to/nc-mukai-umemura.

Every rank and containment in this script is proved over Q.  No modular
rank inference is used.  The separate geometric argument identifies the
92-dimensional flag stratum and proves that its closure is a component.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import time

import sympy as sp


def load_classification(repo_root):
    path = repo_root / "scripts/verify_classification.py"
    spec = importlib.util.spec_from_file_location("completion_classification", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def transvectant_matrices(hh, degree, order):
    """The three matrices V_degree -> V_(degree+2-2*order)."""
    output_degree = degree + 2 - 2 * order
    answer = []
    for b in range(3):
        matrix = sp.zeros(output_degree + 1, degree + 1)
        for c in range(degree + 1):
            k, coefficient = hh.trans(2, b, degree, c, order)
            if coefficient:
                matrix[k, c] = coefficient
        answer.append(matrix)
    return answer


def bad_second_product(hh):
    lower = transvectant_matrices(hh, 3, 2)  # C_- = V3 -> F_- = V1
    upper = transvectant_matrices(hh, 2, 0)  # C_+ = V2 -> F_+ = V4
    matrices = [sp.diag(lower[b], upper[b]) for b in range(3)]
    return matrices, sp.Matrix.hstack(*matrices)


def nonzero_maximal_minor(matrix, full_rows):
    if full_rows:
        _, columns = matrix.rref()
        square = matrix[:, list(columns)]
    else:
        _, rows = matrix.T.rref()
        square = matrix[list(rows), :]
    assert square.rows == square.cols
    value = square.det()
    assert value != 0
    return str(value)


def verify_fiber(cl, hh, beta_matrices, beta, tau):
    original = cl.build_fiber(hh, tau)
    ab, relation = original["ab"], original["R"]
    net = [sp.Matrix(4, 4, lambda a, r: relation[a * 3 + b, r])
           for b in range(3)]
    kappa = sum((sp.kronecker_product(net[b], beta_matrices[b])
                 for b in range(3)), sp.zeros(28, 28))

    domain_minus = [r * 7 + c for r in range(4) for c in range(4)]
    domain_plus = [r * 7 + c for r in range(4) for c in range(4, 7)]
    target_minus = [a * 7 + f for a in range(4) for f in range(2)]
    target_plus = [a * 7 + f for a in range(4) for f in range(2, 7)]
    down = kappa[target_minus, domain_minus]
    up = kappa[target_plus, domain_plus]
    assert kappa[target_plus, domain_minus].is_zero_matrix
    assert kappa[target_minus, domain_plus].is_zero_matrix
    assert down.shape == (8, 16) and cl.rank_q(down) == 8
    assert up.shape == (20, 12) and cl.rank_q(up) == 12
    assert cl.rank_q(kappa) == 20

    syzygy = cl.kernel(kappa)
    assert syzygy.shape == (28, 8)
    c_support = sp.Matrix(
        7, 32, lambda c, j: syzygy[(j // 8) * 7 + c, j % 8])
    assert c_support[4:7, :].is_zero_matrix
    assert cl.rank_q(c_support) == 4

    second_relation = cl.kernel(beta)
    assert second_relation.shape == (21, 14)
    # ABC form of the eight-dimensional overlap.
    cubic = sp.kronecker_product(relation, sp.eye(7)) * syzygy
    assert cl.product_is_zero(sp.kronecker_product(sp.eye(4), beta), cubic)
    assert cl.product_is_zero(sp.kronecker_product(ab, sp.eye(7)), cubic)
    # Q is also coker(kappa), with the presentation A tensor F.
    quotient_af = cl.kernel(kappa.T).T
    assert quotient_af.shape == (8, 28)
    assert cl.product_is_zero(quotient_af, kappa)
    cubic_in_as = (sp.kronecker_product(sp.eye(4),
                                        cl.left_inverse(second_relation)) * cubic)
    assert cubic_in_as.shape == (56, 8)

    fiber_columns = []
    for index in range(98):
        v = cl.elementary(7, 14, index)
        value = quotient_af * sp.kronecker_product(sp.eye(4), v) * cubic_in_as
        fiber_columns.append(sp.Matrix(list(value)))
    fiber_tangent_map = sp.Matrix.hstack(*fiber_columns)
    assert fiber_tangent_map.shape == (64, 98)
    assert cl.rank_q(fiber_tangent_map) == 38

    first_columns = []
    lift_ab = cl.right_inverse(ab)
    for index in range(32):
        u_lift = lift_ab * cl.elementary(8, 4, index)
        value = (quotient_af * sp.kronecker_product(sp.eye(4), beta) *
                 sp.kronecker_product(u_lift, sp.eye(7)) * syzygy)
        first_columns.append(sp.Matrix(list(value)))
    first_tangent_map = sp.Matrix.hstack(*first_columns)
    assert first_tangent_map.shape == (64, 32)
    assert first_tangent_map.is_zero_matrix
    total_tangent_map = sp.Matrix.hstack(first_tangent_map, fiber_tangent_map)
    assert cl.rank_q(total_tangent_map) == 38

    orbit_columns = []
    for index in range(49):
        g = cl.elementary(7, 7, index)
        value = beta * sp.kronecker_product(sp.eye(3), g) * second_relation
        orbit_columns.append(sp.Matrix(list(value)))
    orbit_map = sp.Matrix.hstack(*orbit_columns)
    assert cl.rank_q(orbit_map) == 41

    return {
        "tau": tau,
        "beta_rank_Q": 7,
        "kappa_down_rank_Q": 8,
        "kappa_up_rank_Q": 12,
        "kappa_rank_Q": 20,
        "down_nonzero_maximal_minor_Q": nonzero_maximal_minor(down, True),
        "up_nonzero_maximal_minor_Q": nonzero_maximal_minor(up, False),
        "cubic_overlap_dimension_Q": 8,
        "canonical_tensor_C_support_rank_Q": 4,
        "fixed_R_fiber_tangent_dimension_Q": 60,
        "incidence_tangent_dimension_Q": 92,
        "GL7_orbit_dimension_Q": 41,
        "GL7_stabilizer_dimension_Q": 8,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    cl = load_classification(args.repo_root)
    hh = cl.load_model(args.repo_root)
    beta_matrices, beta = bad_second_product(hh)
    assert beta.shape == (7, 21) and cl.rank_q(beta) == 7
    output = []
    for tau in [0, 1]:
        started = time.monotonic()
        row = verify_fiber(cl, hh, beta_matrices, beta, tau)
        row["seconds"] = round(time.monotonic() - started, 3)
        output.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
    print(json.dumps({
        "all_computations_over_Q": True,
        "component_dimension_from_flag_model": 92,
        "component_C_support_rank_upper_bound": 4,
        "conclusion": "a dominant irreducible component of I8 contains no AS completion",
        "fibers": output,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
