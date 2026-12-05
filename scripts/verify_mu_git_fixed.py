#!/usr/bin/env python3
"""Exact finite checks for SL2-fixed semistable MU Brill--Noether points.

The geometric proof is in papers/sections/completion-compactification.tex.  This script checks
only the finite representation list and concrete determinant identities.
"""
from pathlib import Path
import argparse
import sys
from collections import Counter
import json
import sympy as sp

parser=argparse.ArgumentParser()
parser.add_argument('--repo-root', type=Path, default=Path(__file__).resolve().parents[1])
args=parser.parse_args()
sys.path.insert(0,str(args.repo_root/'scripts'))
from compute_hochschild import trans
from verify_sl2_completions import partitions, representation, tensor

def tv(m,n,r):
    answer=[]
    out=m+n-2*r
    for i in range(m+1):
        mat=sp.zeros(out+1,n+1)
        for j in range(n+1):
            k,c=trans(m,i,n,j,r)
            if c: mat[k,j]=c
        answer.append(mat)
    return answer

# First multiplication V3 tensor V2 -> V5 plus V1.
ab=sp.zeros(8,12)
for i in range(4):
    for j in range(3):
        k,c=trans(3,i,2,j,0);ab[k,3*i+j]=c
        k,c=trans(3,i,2,j,2)
        if c:ab[6+k,3*i+j]=c
R=sp.Matrix.hstack(*ab.nullspace())
assert R.shape==(12,4)
N=[sp.Matrix(4,4,lambda i,j:R[3*i+b,j]) for b in range(3)]
def kappa(betas):
    return sum((sp.kronecker_product(N[b],betas[b]) for b in range(3)),sp.zeros(4*betas[0].rows,4*betas[0].cols))

compatible={}
for n in range(1,8):
    keep=[]
    for cp in partitions(n):
        for fp in partitions(n):
            c,f=representation(cp),representation(fp)
            chi=tensor(c,c);chi.update(tensor(f,f));chi.subtract(tensor(Counter({2:1}),tensor(c,f)))
            if all(value<=int(k==0) for k,value in chi.items()):keep.append((cp,fp))
    compatible[n]=keep
assert compatible[1]==[]
for n in (2,3,5,7): assert compatible[n]==[((n,),(n,))]
assert compatible[4]==[((4,),(4,)),((3,1),(3,1))]

# Irreducible small factors: all four square matrices are invertible.
determinants={}
for n in (2,3,4,5):
    determinants[n]=str(kappa(tv(2,n-1,1)).det())
    assert determinants[n]!='0'
mu=kappa(tv(2,6,1))
assert mu.rank()==20

# The remaining possible stable dimension-four type V2 plus V0.
a,b,c=sp.symbols('a b c')
diag=tv(2,2,1);down=tv(2,2,2);up=tv(2,0,0)
betas=[]
for i in range(3):
    mat=sp.zeros(4,4)
    mat[:3,:3]=a*diag[i]
    mat[3:4,:3]=b*down[i]
    mat[:3,3:4]=c*up[i]
    betas.append(mat)
factor=sp.factor(kappa(betas).det())
ratio=sp.cancel(factor/(a**8*b**4*c**4))
assert ratio.is_Rational and ratio!=0

print(json.dumps({'Schur_compatible_SL2_types_dim1_to7':compatible,
 'irreducible_kappa_determinants':determinants,
 'V2_plus_V0_kappa_determinant':str(factor),
 'canonical_MU_kappa_rank':20,
 'arithmetic':'exact integers and rational polynomial determinant',
 'scope':'SL2-fixed polystable rank<=20 locus only; no classification of Borel-fixed or arbitrary points'},indent=2))
