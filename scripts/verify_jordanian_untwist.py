#!/usr/bin/env python3
"""Exact matrix identities for relative Jordanian untwisting.

The universal incidence/Schur/tangent argument is a proof in the paper;
these computations check its identities and its Artin-lift convention.
No classification conclusion is inferred from finite samples.
"""
import argparse
import json
from pathlib import Path
import sys
import sympy as sp


def nil_exp(matrix):
    answer = sp.eye(matrix.rows)
    power = sp.eye(matrix.rows)
    for j in range(1, matrix.rows+1):
        power = power*matrix
        if power.is_zero_matrix:
            return answer
        answer += power/sp.factorial(j)
    raise AssertionError('Matrix was not nilpotent at the declared size.')


def logarithmic_generator(e):
    answer = sp.zeros(e.rows)
    power = sp.eye(e.rows)
    for j in range(1, e.rows+1):
        power = power*e
        if power.is_zero_matrix:
            return answer
        answer += power/sp.Integer(2*j)
    raise AssertionError('Matrix was not nilpotent.')


def raising(n):
    e = sp.zeros(n)
    for i in range(1,n):
        e[i-1,i] = i
    return e


def jordan(parts):
    return sp.diag(*(sp.Matrix(n,n,lambda i,j: int(j==i+1)) for n in parts))


def verify_operator(nc):
    size = nc.rows
    eb = raising(3)
    nb = logarithmic_generator(eb)
    hb = sp.diag(1,0,-1)
    ha = sp.diag(sp.Rational(3,2),sp.Rational(1,2),sp.Rational(-1,2),sp.Rational(-3,2))
    ec = sp.eye(size)-nil_exp(-2*nc)
    assert logarithmic_generator(ec) == nc
    fbc = nil_exp(2*sp.kronecker_product(hb,nc))
    fbcinv = nil_exp(-2*sp.kronecker_product(hb,nc))
    d1 = sp.kronecker_product(nb,sp.eye(size))+sp.kronecker_product(sp.eye(3),nc)
    d0 = sp.kronecker_product(eb,sp.eye(size))+sp.kronecker_product(sp.eye(3),ec)
    assert fbc*nil_exp(-2*d1)*fbcinv == sp.eye(3*size)-d0
    fab = sp.kronecker_product(nil_exp(2*sp.kronecker_product(ha,nb)),sp.eye(size))
    fac = nil_exp(2*sp.kronecker_product(ha,sp.eye(3),nc))
    fbc3 = sp.kronecker_product(sp.eye(4),fbc)
    assert fac*fbc3*fab == fbc3*fab*fac
    assert fac*fbc3 == nil_exp(2*(sp.kronecker_product(ha,sp.eye(3),nc)+sp.kronecker_product(sp.eye(4),hb,nc)))
    return {'C_dimension':size,'functional_calculus_inverse':True,
            'Ga_intertwining':True,'triple_tensor_identity':True}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[1])
    args=parser.parse_args()
    sys.path.insert(0,str(args.repo_root/'scripts'))
    import verify_classification as vc
    hh=vc.load_model(args.repo_root)
    f0,f1=vc.build_fiber(hh,0),vc.build_fiber(hh,1)
    ha=sp.diag(sp.Rational(3,2),sp.Rational(1,2),sp.Rational(-1,2),sp.Rational(-3,2))
    hb=sp.diag(1,0,-1)
    nb=logarithmic_generator(raising(3))
    nc=logarithmic_generator(raising(7))
    fab=nil_exp(2*sp.kronecker_product(ha,nb))
    fbc=nil_exp(2*sp.kronecker_product(hb,nc))
    assert vc.product_is_zero(f0['ab']*fab,f1['R'])
    assert vc.product_is_zero(f0['bc']*fbc,f1['S'])
    assert f0['ab']*fab == f1['ab']
    assert f0['bc']*fbc == f1['bc']
    tests=[verify_operator(jordan(parts)) for parts in [(7,),(3,2,2)]]
    # Dual numbers represented by [[N,X],[0,N]].  X is tracefree,
    # but E=1-exp(-2(N+eps X)) has nonzero first-order trace.
    n=jordan((2,)); x=sp.Matrix([[0,0],[1,0]])
    nhat=sp.BlockMatrix([[n,x],[sp.zeros(2),n]]).as_explicit()
    assert not (nhat**2).is_zero_matrix and (nhat**4).is_zero_matrix
    ehat=sp.eye(4)-nil_exp(-2*nhat)
    assert logarithmic_generator(ehat)==nhat
    assert sp.trace(x)==0 and sp.trace(ehat[:2,2:])==-4
    tests.append(verify_operator(nhat))
    print(json.dumps({'known_first_and_second_relation_untwisting':'exact Q',
      'operator_checks':tests,
      'dual_number_residue_nilpotence_index':2,
      'dual_number_lift_nilpotence_index':4,
      'tracefree_N_perturbation_E_trace':-4,
      'scope':'matrix identities; universal Schur and tangent preservation are proved separately'},indent=2))


if __name__=='__main__':
    main()
