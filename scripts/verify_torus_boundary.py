#!/usr/bin/env python3
"""Exact candidate on the connected u-nonzero torus boundary."""
import sys
from pathlib import Path
import sympy as s

HERE=Path(__file__).resolve().parent
ROOT=(HERE.parent if (HERE.parent/'scripts/verify_classification.py').exists()
      else HERE/'nc-mukai-umemura')
sys.path.insert(0,str(ROOT/'scripts'))
import verify_classification as vc

NS=[s.zeros(4),s.diag(-3,-1,1,3),s.zeros(4)]
for i in range(3):
    NS[0][i+1,i]=3-i
    NS[2][i,i+1]=-(i+1)

def boundary_completion():
    """Return the exact boundary candidate in the standard sl2 R-frame.

    u[0] is the unused zero coefficient; ell has indices 0,...,5.
    R, S, K, ab and bc use the existing verification scripts' conventions.
    """
    u=[0,2,4,6,8,10,12]
    h=[-6,-4,0,1,0,4,6]
    ell=[-12,0,-8,-6,0,-2]
    beta=[s.zeros(7),s.diag(*h),s.zeros(7)]
    for i in range(1,7):beta[0][i-1,i]=u[i]
    for i in range(6):beta[2][i+1,i]=ell[i]
    R=s.zeros(12,4)
    for b in range(3):
        for a in range(4):
            for r in range(4):R[3*a+b,r]=NS[b][a,r]
    kappa=sum((s.kronecker_product(NS[b],beta[b]) for b in range(3)),s.zeros(28))
    assert vc.rank_q(kappa)==20
    kr=vc.kernel(kappa)
    K=s.kronecker_product(R,s.eye(7))*kr
    bc=s.Matrix.hstack(*beta)
    return {'u':u,'h':h,'ell':ell,'beta':beta,'nets':NS,
            'R':R,'S':vc.kernel(bc),'K':K,'kappa':kappa,
            'ab':vc.kernel(R.T).T,'bc':bc}


def verify():
    data=boundary_completion()
    K=data['K'];beta=data['beta']
    assert K.shape==(84,8)
    tensor=list(K)
    relations=[]
    for start in range(4):
        rot,dims=vc.rotated_tensor(tensor,vc.DIMS,start)
        rel=vc.column_basis(vc.flatten(rot,dims,2));relations.append(rel)
        print('support',start,vc.rank_q(vc.flatten(rot,dims,1)),rel.cols,flush=True)
    fC=s.zeros(7);fF=s.zeros(7)
    fC[4,3]=1;fF[3,2]=s.Rational(4,3)
    assert all(fF*b==b*fC for b in beta)
    print('explicit non-scalar endomorphism verified over Q',flush=True)
    model=vc.load_model(ROOT)
    for length in (3,4):
        for start in range(4):
            matrix=vc.overlap_constraints(relations,vc.DIMS,start,length)
            nullity=matrix.cols-vc.rank_mod(model,matrix)
            print('overlap',length,start,'nullity_F1009',nullity,flush=True)
    matrix=vc.overlap_constraints(relations,vc.DIMS,3,4)
    basis=vc.domain(matrix).nullspace().to_Matrix()
    assert basis.rows==4 and vc.product_is_zero(matrix,basis.T)
    print('DABC quartic overlap dimension over Q',basis.rows,flush=True)


if __name__=='__main__':verify()
