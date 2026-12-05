#!/usr/bin/env python3
"""A concise defect-one completion passing all cubic overlap tests.

The example fails the fourth cyclic overlap test, and its first
inverse-Serre block has cohomology (0,4,10,20).

All small ranks, endomorphisms, and tangent ranks are computed over Q.
Cubic overlap dimensions use explicit independent Q-kernels together
with matching F_1009 upper bounds, as in verify_classification.py.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import sympy as sp


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def example():
    x0, x1, x2 = sp.symbols("x0 x1 x2")
    net = sp.Matrix([
        [x0, 0, 0, x1],
        [0, x1, 0, x2],
        [0, 0, x2, x0],
        [x1, x2, x0, x0+x1+x2],
    ])
    pencil = sp.Matrix([
        [x2, 0, 0, x1],
        [0, x0, 0, x2],
        [0, 0, x1, x0],
    ])
    n = [net.diff(x) for x in (x0, x1, x2)]
    p = [pencil.diff(x) for x in (x0, x1, x2)]
    beta_matrices = [sp.diag(m, m.T) for m in p]
    relation = sp.Matrix(12, 4, lambda i, j: n[i % 3][i // 3, j])
    beta = sp.Matrix.hstack(*beta_matrices)
    return n, beta_matrices, relation, beta


def verify(cl, hh):
    n, beta_matrices, relation, beta = example()
    assert cl.rank_q(relation) == 4 and cl.rank_q(beta) == 7
    shrunk_columns = [b*7+c for b in range(3) for c in range(4)]
    assert cl.rank_q(beta[:, shrunk_columns]) == 3
    first = cl.kernel(relation.T).T
    second_relation = cl.kernel(beta)
    assert first.shape == (8,12) and second_relation.shape == (21,14)
    kappa = sum((sp.kronecker_product(n[b], beta_matrices[b])
                 for b in range(3)), sp.zeros(28,28))
    assert cl.rank_q(kappa) == 20
    kernel_small = cl.kernel(kappa)
    overlap = sp.kronecker_product(relation, sp.eye(7))*kernel_small
    assert overlap.shape == (84,8)
    assert cl.product_is_zero(sp.kronecker_product(first, sp.eye(7)), overlap)
    assert cl.product_is_zero(sp.kronecker_product(sp.eye(4), beta), overlap)

    tensor = [overlap[i,j] for i in range(84) for j in range(8)]
    dimensions = [4,3,7,8]
    relations, contractions, rotations = [], [], []
    one_ranks, pair_ranks = [], []
    for start in range(4):
        rotated, dims = cl.rotated_tensor(tensor, dimensions, start)
        rotations.append(rotated)
        one_ranks.append(cl.rank_q(cl.flatten(rotated, dims, 1)))
        pair = cl.column_basis(cl.flatten(rotated, dims, 2))
        pair_ranks.append(pair.cols)
        relations.append(pair)
        contractions.append(cl.flatten(rotated, dims, 3))
    assert one_ranks == [4,3,7,8]
    assert pair_ranks == [4,14,4,14]

    cubic_dimensions = []
    for start in range(4):
        constraints = cl.overlap_constraints(relations, dimensions, start, 3)
        contraction = contractions[start]
        assert cl.product_is_zero(constraints, contraction)
        lower = cl.rank_q(contraction)
        upper = constraints.cols-cl.rank_mod(hh, constraints)
        assert lower == upper == dimensions[(start+3)%4]
        cubic_dimensions.append(lower)

    # The cubic dimensions are now proved over Q.  Consequently a
    # fourth overlap may be computed inside A_i tensor K_(i+1)^(3),
    # with at most 64 columns, rather than inside the full 672-space.
    quartic_dimensions = []
    for start in range(4):
        annihilator = cl.kernel(relations[start].T).T
        rest = dimensions[(start+2)%4]*dimensions[(start+3)%4]
        embedding = sp.kronecker_product(
            sp.eye(dimensions[start]), contractions[(start+1)%4])
        constraints = sp.kronecker_product(annihilator, sp.eye(rest))*embedding
        quartic_dimensions.append(embedding.cols-cl.rank_q(constraints))
        identity = sp.Matrix(list(sp.eye(dimensions[start])))
        assert embedding*identity == sp.Matrix(rotations[start])
        assert constraints*identity == sp.zeros(constraints.rows,1)
    assert quartic_dimensions == [1,1,1,5]

    # This is the I_3 -> P_3 inverse-Serre block:
    # k -> End(C) -> Hom(S,F) -> Hom(K,Q).
    orbit_columns = []
    for index in range(49):
        g = cl.elementary(7,7,index)
        value = beta*sp.kronecker_product(sp.eye(3),g)*second_relation
        orbit_columns.append(sp.Matrix(list(value)))
    d1 = sp.Matrix.hstack(*orbit_columns)
    assert cl.rank_q(d1) == 44
    d0 = sp.Matrix(list(sp.eye(7)))
    assert d1*d0 == sp.zeros(98,1)
    quotient_af = cl.kernel(kappa.T).T
    overlap_in_as = (sp.kronecker_product(
        sp.eye(4), cl.left_inverse(second_relation))*overlap)
    tangent_columns = []
    for index in range(98):
        v = cl.elementary(7,14,index)
        value = quotient_af*sp.kronecker_product(sp.eye(4),v)*overlap_in_as
        tangent_columns.append(sp.Matrix(list(value)))
    d2 = sp.Matrix.hstack(*tangent_columns)
    assert cl.rank_q(d2) == 44
    assert cl.product_is_zero(d2,d1)
    ext = [0, 49-1-44, 98-44-44, 64-44]
    assert ext == [0,4,10,20]
    return {
        "defect_one_subspace_dimensions": [4,3],
        "one_factor_ranks_Q": one_ranks,
        "adjacent_flattening_ranks_Q": pair_ranks,
        "cubic_overlap_dimensions_characteristic_zero": cubic_dimensions,
        "quartic_overlap_dimensions_Q": quartic_dimensions,
        "Kronecker_endomorphism_dimension_Q": 49-cl.rank_q(d1),
        "I3_P3_Ext_dimensions_Q": ext,
        "AS": False,
        "scope": "concision, adjacent supports and all cubic overlaps do not suffice",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root",type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    cl = load(args.repo_root/"scripts/verify_classification.py","defect_cl")
    hh = cl.load_model(args.repo_root)
    print(json.dumps(verify(cl,hh),ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
