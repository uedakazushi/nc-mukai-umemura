#!/usr/bin/env python3
"""Exact obstruction to Schurizing the existing defect-one direct sum.

See notes/completion_extensions.md for the Hom obstruction and scope.
"""
import sys
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import verify_classification as cl
import verify_defect_one as ex
n,betas,r,beta=ex.example()
u=[b[:3,:4] for b in betas];v=[b[3:,4:] for b in betas]
ku=sum((s.kronecker_product(n[i],u[i]) for i in range(3)),s.zeros(12,16))
kv=sum((s.kronecker_product(n[i],v[i]) for i in range(3)),s.zeros(16,12))
left=cl.kernel(ku.T).T;right=cl.kernel(kv)
columns=[]
for b in range(3):
 for j in range(9):
  mat=s.kronecker_product(n[b],cl.elementary(3,3,j))
  columns.append(s.Matrix(list(left*mat*right)))
phi=s.Matrix.hstack(*columns)
gauge=[]
for j in range(12):
 h=cl.elementary(3,4,j)
 gauge.append(s.Matrix([a for vb in v for a in h*vb]))
for j in range(12):
 h=cl.elementary(4,3,j)
 gauge.append(s.Matrix([a for ub in u for a in -ub*h]))
gauge=s.Matrix.hstack(*gauge)
assert phi*gauge==s.zeros(phi.rows,gauge.cols)
print('kappa ranks',cl.rank_q(ku),cl.rank_q(kv),'HomK,coker',phi.shape)
print('gauge rank',cl.rank_q(gauge),'connecting rank',cl.rank_q(phi),'remainingExt',27-cl.rank_q(gauge)-cl.rank_q(phi))
assert cl.rank_q(ku)==cl.rank_q(kv)==10
assert cl.rank_q(gauge)==21 and cl.rank_q(phi)==3
