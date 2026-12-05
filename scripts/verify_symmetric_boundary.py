#!/usr/bin/env python3
"""Exact generic D6 and D2 obstructions for canonical Faenzi completions.

The six-parameter five-secant normal form dominates the irreducible divisor
D6 = {P6=0}.  Over Q(u,v,w,x,y,z), we construct three tangent vectors supported
on 18 fixed entries of the framed product beta.  They annihilate the Petri
map and are independent modulo its 97-dimensional base-change tangent space.
A rational specialization has Petri rank 47, proving that the generic rank
is exactly 47.  Semicontinuity, used in the accompanying proof, gives rank
at most 47 on D6 within the canonical exact-rank open set.

This does not exclude other completions with the same first relation.
Run from the repository root: python3 scripts/verify_symmetric_boundary.py
Use --d2-generic for the rank-two-quadric boundary.  This constructs one
non-gauge Petri-kernel vector with eight nonzero allowed entries, over the
six-variable function field, and proves generic Petri rank 49.  That option
additionally requires python-flint==0.9.0 for exact multivariate gcds.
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
D2_SUPPORT = (17,24,28,31,35,38,42,45)
D2_SPECIALIZATION = (2,3,5,7,11,13)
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


def canonical(q, with_left=True):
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
    left = kernel(kappa.T).T if with_left else None
    if with_left:
        assert left.shape == (8,28)
    return V,Z,ell,beta,kappa,left


def flint_function_field(params):
    """Small exact fraction-field wrapper using FLINT polynomial gcds.

    SymPy supplies the canonical apolar matrices.  Only multivariate
    rational-function elimination is moved to FLINT; all zero decisions
    remain exact.  No finite-field or floating-point calculation is used.
    """
    try:
        from flint import fmpq_mpoly_ctx, fmpq
    except ImportError as exc:
        raise SystemExit('--d2-generic requires python-flint==0.9.0') from exc
    context = fmpq_mpoly_ctx.get(tuple(str(x) for x in params))
    polynomial_zero = context.constant(0)
    polynomial_one = context.constant(1)

    def polynomial(expression):
        return context.from_dict({monomial: fmpq(int(coefficient.p),int(coefficient.q))
                                  for monomial,coefficient in sp.Poly(expression,*params).terms()})

    class RationalFunction:
        def __init__(self,numerator=polynomial_zero,denominator=polynomial_one,normalize=True):
            assert denominator
            if normalize and numerator:
                common = numerator.gcd(denominator)
                numerator,denominator = numerator/common,denominator/common
                unit = denominator.leading_coefficient()
                numerator,denominator = numerator/unit,denominator/unit
            elif not numerator:
                denominator = polynomial_one
            self.numerator,self.denominator = numerator,denominator

        @staticmethod
        def from_sympy(expression):
            numerator,denominator = sp.fraction(expression)
            return RationalFunction(polynomial(numerator),polynomial(denominator))

        def __bool__(self):
            return bool(self.numerator)

        def __add__(self,other):
            if not self:
                return other
            if not other:
                return self
            if self.denominator == other.denominator:
                return RationalFunction(self.numerator+other.numerator,self.denominator)
            return RationalFunction(self.numerator*other.denominator+other.numerator*self.denominator,
                                    self.denominator*other.denominator)

        def __neg__(self):
            return RationalFunction(-self.numerator,self.denominator,False)

        def __sub__(self,other):
            return self+-other

        def __mul__(self,other):
            return RationalFunction(self.numerator*other.numerator,self.denominator*other.denominator)

        def __truediv__(self,other):
            return RationalFunction(self.numerator*other.denominator,self.denominator*other.numerator)

        def complexity(self):
            return len(self.numerator)+len(self.denominator)

        def specialize(self,point):
            denominator = self.denominator(*point)
            assert denominator, 'The chosen rational basis has a pole at the specialization.'
            value = self.numerator(*point)/denominator
            return sp.Rational(int(value.numerator),int(value.denominator))

    zero,one = RationalFunction(),RationalFunction(polynomial_one)
    return RationalFunction,zero,one


def exact_left_kernel(matrix,zero,one):
    """Track elementary row operations; return a left kernel and the rank.

    Pivots minimize a deterministic sparsity/term-count cost.  Each returned
    row records a zero linear combination of the input rows.  Callers also
    verify the resulting matrix identity independently by multiplication.
    """
    rows = {i: {j:x for j,x in enumerate(row) if x} for i,row in enumerate(matrix)}
    transforms = {i:{i:one} for i in rows}
    output,rank = [],0
    while rows:
        for i in list(rows):
            if not rows[i]:
                output.append(transforms.pop(i))
                del rows[i]
        if not rows:
            break
        counts = {}
        for row in rows.values():
            for j in row:
                counts[j] = counts.get(j,0)+1
        def cost(i,j):
            terms = rows[i][j].complexity()
            fill = (len(rows[i])-1)*(counts[j]-1)
            return fill*terms,terms,fill,i,j
        i,j = min(((i,j) for i,row in rows.items() for j in row),key=lambda ij:cost(*ij))
        pivot,transform = rows.pop(i),transforms.pop(i)
        for r,row in rows.items():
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
            for c,x in transform.items():
                value = transforms[r].get(c,zero)-factor*x
                if value:
                    transforms[r][c] = value
                elif c in transforms[r]:
                    del transforms[r][c]
        rank += 1
    return [[row.get(c,zero) for c in range(len(matrix))] for row in output],rank


def exact_product(left,right,zero):
    return [[sum((x*y for x,y in zip(row,column)),zero)
             for column in zip(*right)] for row in left]


def check_d2_generic(apolar,linear):
    """Function-field upper bound, then an independent exact specialization.

    The GL4 x GL3 saturation of this six-parameter family is dense in D2.
    Its dominance and extension of the closed rank bound are proved in the
    manuscript; a single specialized rank would not prove the upper bound.
    """
    start = time.time()
    params = sp.symbols('u v w x y z')
    u,v,w,x,y,z = params
    q = [sp.Matrix([[0,1,0,0],[1,0,0,0],[0,0,0,0],[0,0,0,0]]),sp.eye(4),
         sp.Matrix([[1,0,u,v],[0,-1,w,x],[u,w,y,0],[v,x,0,z]])]
    field = sp.QQ.frac_field(*params)
    V,Z,ell,beta,kappa,_ = canonical(q,with_left=False)
    assert dm(kappa,field).to_dense().matmul(dm(Z,field).to_dense()).is_zero_matrix
    assert dm(beta,field).to_dense().matmul(dm(ell,field).to_dense()).is_zero_matrix
    RationalFunction,zero,one = flint_function_field(params)
    def convert(matrix):
        return [[RationalFunction.from_sympy(x) for x in row] for row in matrix.tolist()]
    kappa_field,Z_field = convert(kappa),convert(Z)
    left,kappa_rank = exact_left_kernel(kappa_field,zero,one)
    assert kappa_rank == 20 and len(left) == 8
    assert all(not x for row in exact_product(left,kappa_field,zero) for x in row)
    # Only beta_0 varies.  Since Q0=E01+E10, these are exactly the
    # eight selected columns of L*(Q0 tensor dot(beta_0))*Z, transposed.
    selected_columns = []
    for index in D2_SUPPORT:
        f,c = index//7,index%7
        selected_columns.append([left[l][f]*Z_field[7+c][k]+left[l][7+f]*Z_field[c][k]
                                 for l in range(8) for k in range(8)])
    witnesses,restricted_rank = exact_left_kernel(selected_columns,zero,one)
    assert restricted_rank == 7 and len(witnesses) == 1
    # Verify in the elimination's original normalization: premature division
    # by a common row factor can make intermediate multivariate gcds larger.
    assert all(not x for row in exact_product(witnesses,selected_columns,zero) for x in row)
    witness = [x/witnesses[0][-1] for x in witnesses[0]]

    substitution = dict(zip(params,D2_SPECIALIZATION))
    q0 = [matrix.xreplace(substitution) for matrix in q]
    V0,Z0,beta0 = (matrix.xreplace(substitution) for matrix in (V,Z,beta))
    left0 = sp.Matrix([[x.specialize(D2_SPECIALIZATION) for x in row] for row in left])
    W0 = sp.zeros(147,1)
    for index,value in zip(D2_SUPPORT,witness):
        W0[index,0] = value.specialize(D2_SPECIALIZATION)
    assert all(not matrix.has(sp.zoo,sp.nan,sp.oo) for matrix in (*q0,V0,Z0,beta0,left0,W0))
    assert (linear.rank_q(V0),linear.rank_q(Z0),linear.rank_q(left0),linear.rank_q(beta0)) == (7,8,8,7)
    evaluation0 = sp.Matrix([[matrix[i,j] for i,j in PAIRS] for matrix in q0])
    assert linear.rank_q(evaluation0) == 3 and evaluation0*V0 == sp.zeros(3,7)
    mu0 = sp.zeros(20,28)
    for a in range(4):
        for c in range(7):
            for k,pair in enumerate(PAIRS):
                mu0[TRIPLES.index(tuple(sorted((a,)+pair))),a*7+c] += V0[k,c]
    assert linear.rank_q(mu0) == 20 and mu0*Z0 == sp.zeros(20,8)
    assert linear.rank_q(ell.xreplace(substitution)) == 14
    assert linear.rank_q(kappa.xreplace(substitution)) == 20
    assert linear.rank_q(apolar.common_symmetrizer_map(q0)) == 15
    assert linear.rank_q(sp.Matrix.vstack(*q0)) == 4
    polar0 = sp.BlockMatrix([[sp.zeros(4),q0[2],-q0[1]],
                            [-q0[2],sp.zeros(4),q0[0]],
                            [q0[1],-q0[0],sp.zeros(4)]]).as_explicit()
    assert polar0.det() == 1 and linear.rank_q(q0[0]) == 2
    orbit = gauge(beta0)
    orbit_rank = linear.rank_q(orbit)
    augmented_rank = linear.rank_q(orbit.row_join(W0))
    full_pet = petri(q0,Z0,left0,range(147),sp.QQ)
    petri_rank = full_pet.rank()
    assert (orbit_rank,augmented_rank,petri_rank) == (97,98,49)
    assert full_pet.matmul(dm(W0,sp.QQ).to_dense()).is_zero_matrix
    print(json.dumps({
        'field':'Q(u,v,w,x,y,z)',
        'normal_form':'rank-two-quadric D2, hyperbolic coordinates',
        'kernel_witnesses':1,'witness_support_entries':len(D2_SUPPORT),
        'specialization':D2_SPECIALIZATION,
        'P6_squared':1,'s':0,'t':0,'ell2_rank_Q':14,'kappa_rank_Q':20,
        'orbit_rank_Q':orbit_rank,'orbit_plus_witness_rank_Q':augmented_rank,
        'Petri_rank_Q':petri_rank,'generic_Petri_rank':49,
        'generic_terminal_Ext2_dimension':1,
        'D2_canonical_Ext2_lower_bound':1,
        'seconds':round(time.time()-start,3)
    },ensure_ascii=False))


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
    parser.add_argument('--d2-generic',action='store_true',help='Prove the generic D2 bound over a six-variable function field.')
    args = parser.parse_args()
    if args.d2_example and args.d2_generic:
        parser.error('--d2-example and --d2-generic are alternative checks.')
    sys.path.insert(0,str(args.repo_root/'scripts'))
    import verify_apolar_completion as apolar
    import verify_classification as linear
    if args.d2_example:
        check_d2_example(apolar,linear)
        return
    if args.d2_generic:
        check_d2_generic(apolar,linear)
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
