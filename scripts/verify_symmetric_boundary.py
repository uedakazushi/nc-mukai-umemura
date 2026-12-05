#!/usr/bin/env python3
"""Exact generic D6 obstruction for canonical Faenzi completions.

The six-parameter five-secant normal form dominates the irreducible divisor
D6 = {P6=0}.  Over Q(u,v,w,x,y,z), we construct three tangent vectors supported
on 18 fixed entries of the framed product beta.  They annihilate the Petri
map and are independent modulo its 97-dimensional base-change tangent space.
A rational specialization has Petri rank 47, proving that the generic rank
is exactly 47.  Semicontinuity, used in the accompanying proof, gives rank
at most 47 on D6 within the canonical exact-rank open set.

This does not exclude other completions with the same first relation.
Run from the repository root: python3 scripts/verify_symmetric_boundary.py
Use --d2-example to check only the exact D2 point with Ext2 dimension one.
The optional --repo-root supports independent audit checkouts.
"""
from pathlib import Path
import argparse
import json
from itertools import combinations_with_replacement
import sys
import time

import sympy as sp
from sympy.polys.matrices import DomainMatrix

SUPPORT = (73,94,103,109,117,120,122,124,125,130,132,134,136,137,138,139,144,145)
SPECIALIZATION = (2,1,3,2,7,3)
PAIRS = list(combinations_with_replacement(range(4),2))
TRIPLES = list(combinations_with_replacement(range(4),3))


def dm(matrix, field=None):
    result = DomainMatrix.from_Matrix(matrix)
    return result.convert_to(field) if field is not None else result.to_field()


def kernel(matrix):
    return dm(matrix).nullspace(divide_last=True).to_Matrix().T


def sparse_kernel(matrix):
    """Exact sparse elimination; no random or numerical zero decisions."""
    rows = {i: {j: x for j,x in enumerate(row) if x}
            for i,row in enumerate(matrix.to_list())}
    pivots = []
    zero = matrix.domain.zero
    while rows:
        rows = {i: row for i,row in rows.items() if row}
        if not rows:
            break
        counts = {}
        for row in rows.values():
            for j in row:
                counts[j] = counts.get(j,0)+1
        def cost(i,j):
            x = rows[i][j]
            terms = len(x.numer)+len(x.denom)
            fill = (len(rows[i])-1)*(counts[j]-1)
            return fill*terms,terms,fill,i,j
        i,j = min(((i,j) for i,row in rows.items() for j in row),
                  key=lambda ij: cost(*ij))
        pivot = rows.pop(i)
        for row in rows.values():
            if j not in row:
                continue
            factor = row.pop(j)/pivot[j]
            for c,x in pivot.items():
                if c == j:
                    continue
                value = row.get(c,zero)-factor*x
                if value:
                    row[c] = value
                elif c in row:
                    del row[c]
        pivots.append((j,pivot))
    pivot_columns = {j for j,_ in pivots}
    free = [j for j in range(matrix.shape[1]) if j not in pivot_columns]
    basis = []
    for f in free:
        vector = [zero]*matrix.shape[1]
        vector[f] = matrix.domain.one
        for j,row in reversed(pivots):
            vector[j] = -sum((x*vector[c] for c,x in row.items() if c != j),zero)/row[j]
        basis.append(vector)
    result = DomainMatrix(basis,(len(basis),matrix.shape[1]),matrix.domain).transpose()
    assert matrix.to_dense().matmul(result.to_dense()).is_zero_matrix
    return result


def canonical(q):
    evaluation = sp.Matrix([[m[i,j] for i,j in PAIRS] for m in q])
    V = kernel(evaluation)
    assert V.shape == (10,7)
    mu = sp.zeros(20,28)
    for a in range(4):
        for c in range(7):
            for k,pair in enumerate(PAIRS):
                mu[TRIPLES.index(tuple(sorted((a,)+pair))),a*7+c] += V[k,c]
    Z = kernel(mu)
    assert Z.shape == (28,8)
    ell = sp.zeros(21,32)
    for a in range(4):
        for k in range(8):
            for w in range(4):
                for c in range(7):
                    for b in range(3):
                        ell[b*7+c,a*8+k] += q[b][a,w]*Z[w*7+c,k]
    beta = kernel(ell.T).T
    assert beta.shape == (7,21)
    kappa = sum((sp.kronecker_product(q[b],beta[:,7*b:7*(b+1)])
                 for b in range(3)),sp.zeros(28))
    # Canonical rational form avoids expression-level zero comparisons.
    kappa = dm(kappa).to_Matrix()
    left = kernel(kappa.T).T
    assert left.shape == (8,28)
    return V,Z,ell,beta,kappa,left


def petri(q,Z,left,columns,field):
    # Entry index is 49*b+7*f+c; target index is 8*l+k.
    Q = [dm(qb,field).to_dense() for qb in q]
    L = [dm(left[:,f::7],field).to_dense() for f in range(7)]
    K = [dm(Z[c::7,:],field).to_dense() for c in range(7)]
    output = []
    for index in columns:
        b,f,c = index//49,(index%49)//7,index%7
        value = L[f].matmul(Q[b]).matmul(K[c]).to_list()
        output.append([value[l][k] for l in range(8) for k in range(8)])
    return DomainMatrix(list(map(list,zip(*output))),(64,len(columns)),field)


def gauge(beta):
    blocks = [beta[:,7*b:7*(b+1)] for b in range(3)]
    columns = []
    for side in (0,1):
        for i in range(49):
            E = sp.zeros(7)
            E[i//7,i%7] = 1
            values = [E*bb if side == 0 else bb*E for bb in blocks]
            columns.append(sp.Matrix([values[b][f,c]
                           for b in range(3) for f in range(7) for c in range(7)]))
    return sp.Matrix.hstack(*columns)


def check_d2_example(apolar, linear):
    """A single exact D2 point; no generic or full-divisor claim."""
    q = [sp.diag(1,1,0,0), sp.diag(1,2,3,4),
         sp.Matrix([[2,1,3,2],[1,5,2,3],[3,2,7,1],[2,3,1,11]])]
    data = apolar.data(q)
    polar = sp.BlockMatrix([[sp.zeros(4),q[2],-q[1]],
                           [-q[2],sp.zeros(4),q[0]],
                           [q[1],-q[0],sp.zeros(4)]]).as_explicit()
    assert polar.det() == 3600 and q[0].rank() == 2
    assert linear.rank_q(sp.Matrix.vstack(*q)) == 4
    assert linear.rank_q(apolar.common_symmetrizer_map(q)) == 15
    assert linear.rank_q(data['mu']) == 20
    assert (linear.rank_q(data['l2']),linear.rank_q(data['kappa'])) == (14,20)
    terminal = apolar.tangent_gate(data)
    assert terminal == {'orbit_rank':48,'relative_constraint_rank':49,
                        'tangent_dimension':49}
    print(json.dumps({'case':'single canonical D2 point outside D6',
                      'P6_squared':3600,'s':0,'t':0,
                      'ell2_rank_Q':14,'kappa_rank_Q':20,
                      'terminal_ranks_Q':[1,48,49],
                      'terminal_Ext2_dimension':1,
                      'scope':'This exact example does not prove the generic D2 bound.'}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--d2-example',action='store_true',help='Check only the exact D2 example, not a generic claim.')
    args = parser.parse_args()
    sys.path.insert(0,str(args.repo_root/'scripts'))
    import verify_apolar_completion as apolar
    import verify_classification as linear
    if args.d2_example:
        check_d2_example(apolar,linear)
        return
    start = time.time()
    params = sp.symbols('u v w x y z')
    u,v,w,x,y,z = params
    q = [sp.diag(1,0,0,u)+v*sp.ones(4),
         sp.diag(0,1,0,w)+x*sp.ones(4),
         sp.diag(0,0,1,y)+z*sp.ones(4)]
    field = sp.QQ.frac_field(*params)
    V,Z,ell,beta,kappa,left = canonical(q)
    Dk,DZ,DL = (dm(m,field).to_dense() for m in (kappa,Z,left))
    assert Dk.matmul(DZ).is_zero_matrix
    assert DL.matmul(Dk).is_zero_matrix
    assert dm(beta,field).to_dense().matmul(dm(ell,field).to_dense()).is_zero_matrix
    restricted = petri(q,Z,left,SUPPORT,field)
    witnesses = sparse_kernel(restricted)
    assert witnesses.shape == (18,3)
    W = sp.zeros(147,3)
    local = witnesses.to_Matrix()
    for i,index in enumerate(SUPPORT):
        W[index,:] = local[i,:]
    substitution = dict(zip(params,SPECIALIZATION))
    q0 = [m.xreplace(substitution) for m in q]
    V0,Z0,beta0,left0,W0 = (m.xreplace(substitution) for m in (V,Z,beta,left,W))
    assert all(not m.has(sp.zoo,sp.nan,sp.oo) for m in (*q0,V0,Z0,beta0,left0,W0))
    assert (linear.rank_q(V0),linear.rank_q(Z0),linear.rank_q(left0),linear.rank_q(beta0)) == (7,8,8,7)
    evaluation0 = sp.Matrix([[m[i,j] for i,j in PAIRS] for m in q0])
    assert linear.rank_q(evaluation0) == 3 and evaluation0*V0 == sp.zeros(3,7)
    mu0 = sp.zeros(20,28)
    for a in range(4):
        for c in range(7):
            for k,pair in enumerate(PAIRS):
                mu0[TRIPLES.index(tuple(sorted((a,)+pair))),a*7+c] += V0[k,c]
    assert linear.rank_q(mu0) == 20 and mu0*Z0 == sp.zeros(20,8)
    orbit = gauge(beta0)
    orbit_rank = linear.rank_q(orbit)
    augmented_rank = linear.rank_q(orbit.row_join(W0))
    full_pet = petri(q0,Z0,left0,range(147),sp.QQ)
    petri_rank = full_pet.rank()
    assert (orbit_rank,augmented_rank,petri_rank) == (97,100,47)
    assert linear.rank_q(ell.xreplace(substitution)) == 14
    assert linear.rank_q(kappa.xreplace(substitution)) == 20
    assert linear.rank_q(apolar.common_symmetrizer_map(q0)) == 15
    # Conciseness is the full column rank of the stacked polar matrices.
    assert linear.rank_q(sp.Matrix.vstack(*q0)) == 4
    print(json.dumps({
        'field':'Q(u,v,w,x,y,z)',
        'normal_form':'five-secant D6',
        'kernel_witnesses':3,'witness_support_entries':len(SUPPORT),
        'specialization':SPECIALIZATION,
        'orbit_rank_Q':orbit_rank,'orbit_plus_witness_rank_Q':augmented_rank,
        'Petri_rank_Q':petri_rank,'generic_Petri_rank':47,
        'generic_terminal_Ext2_dimension':3,
        'D6_canonical_Ext2_lower_bound':3,
        'seconds':round(time.time()-start,3)
    },ensure_ascii=False))


if __name__ == '__main__':
    main()
