#!/usr/bin/env python3
"""Exact polynomial identities used in the reverse Jordanian fiber theorem.

This checks the known UDF family and torus covariance.  Full projective
fiber uniqueness follows in the manuscript from the reverse MU theorem,
proper propagation, the known section and this algebraic covariance.
"""
from pathlib import Path
import json,sys
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import verify_classification as vc
hh=vc.load_model(ROOT)
t=sp.symbols('t');s=sp.symbols('s',nonzero=True)
table=hh.twist(t)
def block(i,j,k):
    aa,bb,cc=(hh.block_basis[i,j],hh.block_basis[j,k],hh.block_basis[i,k])
    return sp.Matrix([[sp.sympify(table[a,b].get(c,0)) for a in aa for b in bb] for c in cc])

beta=block(1,2,3);alpha=block(0,1,2)
E=sp.zeros(7)
for i in range(1,7):E[i-1,i]=i
inv=sum(((t*E)**j for j in range(7)),sp.zeros(7))
Fbc=sp.diag(inv,sp.eye(7),sp.eye(7)-t*E)
Fbc_inv=sp.diag(sp.eye(7)-t*E,sp.eye(7),inv)
assert Fbc*Fbc_inv==sp.eye(21)
beta0=beta.subs(t,0)
assert vc.rank_q(beta0)==7
assert (beta-beta0*Fbc).applyfunc(sp.expand)==sp.zeros(7,21)
DB=sp.diag(s,1,s**-1)
DC=DF=sp.diag(*[s**(3-i) for i in range(7)])
assert DC*E*DC.inv()==s*E
assert (beta.subs(t,s*t)*sp.kronecker_product(DB,DC)-DF*beta).applyfunc(sp.expand)==sp.zeros(7,21)
# The integral grading H'=H+ad(e0/2) also verifies the first relation family.
DA=sp.diag(*[s**(2-i) for i in range(4)])
DE=sp.diag(*([s**(3-i) for i in range(6)]+[s**(1-i) for i in range(2)]))
assert (alpha.subs(t,s*t)*sp.kronecker_product(DA,DB)-DE*alpha).applyfunc(sp.expand)==sp.zeros(8,12)
print(json.dumps({'coefficient_ring':'Q[t,s,s^-1]',
    'UDF_second_product_factorization':True,'polynomial_Fbc_inverse':True,
    'beta0_rank_Q':7,'beta_t_surjective_for_all_t':True,
    'second_product_torus_covariance':True,'first_product_torus_covariance':True,
    'scope':'polynomial identities; full fiber classification uses reverse MU proper propagation'},indent=2))
