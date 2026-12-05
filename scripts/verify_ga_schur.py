#!/usr/bin/env python3
"""Ga-equivariant Kronecker parameters and a nonregular Schur witness.

Default: exact Q verification of one sparse witness, which fails I8.
--scan: deterministic specialization of all 103 necessary Jordan pairs.
A rank-97 specialization proves Schur realizability in characteristic 0.
Failure of these specializations is explicitly NOT an exclusion proof.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

import numpy as np
import sympy as sp

PRIME = 1009


def jordan(partition):
    matrix = sp.zeros(sum(partition))
    offset = 0
    for size in partition:
        for i in range(size - 1):
            matrix[offset+i, offset+i+1] = 1
        offset += size
    return matrix


def rank_mod(matrix):
    a = np.array(matrix, dtype=np.int64).copy() % PRIME
    row = 0
    for col in range(a.shape[1]):
        hits = np.flatnonzero(a[row:, col])
        if not len(hits):
            continue
        pivot = row + hits[0]
        a[[row, pivot]] = a[[pivot, row]]
        a[row] = a[row] * pow(int(a[row, col]), -1, PRIME) % PRIME
        if row+1 < a.shape[0]:
            a[row+1:] = (a[row+1:] - a[row+1:, col, None]*a[row]) % PRIME
        row += 1
        if row == a.shape[0]:
            break
    return row


def necessary_pairs(ga):
    answer = []
    types = list(ga.partitions(7))
    for cp in types:
        for fp in types:
            c, f = Counter(cp), Counter(fp)
            u = ga.tensor(c, c)
            u.update(ga.tensor(f, f))
            v = ga.tensor(Counter({3: 1}), ga.tensor(c, f))
            if all(sum(x for n, x in u.items() if n >= m)-(m == 1) <=
                   sum(x for n, x in v.items() if n >= m)
                   for m in range(1, max(u.keys() | v.keys())+1)):
                answer.append((cp, fp))
    assert len(answer) == 103
    # Surjectivity of beta and trivial common kernel imply these two
    # abstract Jordan-module embedding conditions. They remove no pair.
    for cp, fp in answer:
        c, f = Counter(cp), Counter(fp)
        bc = ga.tensor(Counter({3: 1}), c)
        bf = ga.tensor(Counter({3: 1}), f)
        assert all(sum(x for n, x in f.items() if n >= m) <=
                   sum(x for n, x in bc.items() if n >= m) and
                   sum(x for n, x in c.items() if n >= m) <=
                   sum(x for n, x in bf.items() if n >= m)
                   for m in range(1, 10))
    return answer


def parameter_basis(cp, fp):
    nc, nf = jordan(cp), jordan(fp)
    delta = sp.kronecker_product(nf, sp.eye(7)) - sp.kronecker_product(sp.eye(7), nc.T)
    cube = delta**3
    basis = [v*sp.ilcm(*[x.q for x in v]) for v in cube.nullspace()]
    assert all(cube*v == sp.zeros(49, 1) for v in basis)
    return nc, nf, sp.Matrix.hstack(*basis)


def net_jordan_basis(cl, root):
    hh = cl.load_model(root)
    relation = cl.build_fiber(hh, 1)['R']
    nb = sp.Matrix([[0, sp.Rational(1,2), sp.Rational(1,2)],
                    [0, 0, 1], [0, 0, 0]])
    vector = sp.Matrix([0, 0, 1])
    change = sp.Matrix.hstack(nb**2*vector, nb*vector, vector)
    assert nb*change == change*jordan((3,))
    relation = sp.kronecker_product(sp.eye(4), change.inv())*relation
    return [sp.Matrix(4, 4, lambda i, j: relation[3*i+b, j]) for b in range(3)]


def sparse_witness(cl, root):
    nc, nf = jordan((4,3)), jordan((3,3,1))
    x = sp.zeros(7)
    for i, j, value in [(1,4,1),(2,5,1),(5,2,1),(6,4,1),(3,0,-3),(6,1,-1)]:
        x[i,j] = value
    y = nf*x-x*nc
    z = nf*y-y*nc
    assert nf*z-z*nc == sp.zeros(7)
    betas = [z, y, x]
    assert cl.rank_q(sp.Matrix.hstack(*betas)) == 7
    assert cl.rank_q(sp.Matrix.vstack(*betas)) == 7
    endomorphisms = sp.Matrix.vstack(*[
        sp.Matrix.hstack(-sp.kronecker_product(b, sp.eye(7)),
                          sp.kronecker_product(sp.eye(7), b.T)) for b in betas])
    assert cl.rank_q(endomorphisms) == 97
    net = net_jordan_basis(cl, root)
    kappa = sum((sp.kronecker_product(net[i], betas[i]) for i in range(3)), sp.zeros(28))
    assert cl.rank_q(kappa) == 26
    return {'C_Jordan_type': [4,3], 'F_Jordan_type': [3,3,1],
            'X_nonzero_entries_zero_indexed': [[i,j,int(x[i,j])] for i in range(7) for j in range(7) if x[i,j]],
            'beta_surjective_rank_Q': 7, 'beta_common_kernel_codimension_Q': 7,
            'endomorphism_complex_rank_Q': 97, 'Kronecker_End_dimension_Q': 1,
            'kappa_rank_Q': 26, 'I8': False,
            'scope': 'Ga-equivariance and Schur do not force regular Jordan blocks or incidence'}


def scan(pairs):
    witnessed, unproved = [], []
    identity = np.eye(7, dtype=np.int64)
    for index, (cp, fp) in enumerate(pairs):
        nc, nf, basis = parameter_basis(cp, fp)
        # All basis vectors are exact integral solutions of delta^3 X=0.
        a, b, columns = map(lambda m: np.array(m, dtype=np.int64), (nf, nc, basis))
        found = None
        for trial in range(3):
            seed = 10000+100*index+trial
            coefficients = np.random.default_rng(seed).integers(-9, 10, size=basis.cols)
            x = (columns @ coefficients).reshape((7,7)) % PRIME
            y = (a@x-x@b) % PRIME
            z = (a@y-y@b) % PRIME
            equations = np.vstack([np.hstack([-np.kron(t, identity), np.kron(identity, t.T)]) for t in [z,y,x]])
            if rank_mod(equations) == 97:
                # Scalar identity is always in the kernel, giving the
                # matching characteristic-zero upper bound 97.
                found = {'C': cp, 'F': fp, 'seed': seed, 'parameter_dimension': basis.cols}
                break
        if found:
            witnessed.append(found)
        else:
            unproved.append({'C': cp, 'F': fp})
    assert len(witnessed) == 47 and len(unproved) == 56
    return {'prime': PRIME, 'pairs_with_proved_Schur_specializations': witnessed,
            'Schur_witness_count': len(witnessed), 'not_decided_count': len(unproved),
            'not_decided_pairs': unproved,
            'scope': '47 positive existence proofs; 56 failed searches are not exclusions; no incidence or AS claim'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo-root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--scan', action='store_true')
    args = parser.parse_args()
    sys.path.insert(0, str(args.repo_root/'scripts'))
    import verify_ga_completions as ga
    import verify_classification as cl
    pairs = necessary_pairs(ga)
    result = {'necessary_pairs': 103, 'pairs_after_abstract_surjection_and_injection': len(pairs),
              'parameterization': 'beta=(D^2 X, D X, X), X in ker(D^3), D(X)=N_F X-X N_C',
              'sparse_witness': sparse_witness(cl, args.repo_root)}
    if args.scan:
        result['scan'] = scan(pairs)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
