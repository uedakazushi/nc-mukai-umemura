#!/usr/bin/env python3
"""Exact certificates for the MU D4 point reconstruction and endpoint Hom.

This is a polynomial certificate over QQ. Global scheme statements additionally
use the proved smooth irreducible D4, its unique Borel fixed point, and the
Hilbert--Burch / Tor comparison from the manuscript.
"""
from itertools import combinations
import sympy as s

p,t,q=s.symbols('p t q')
x=s.symbols('x0:4')
N=[s.Matrix([[0,0,-1,0],[0,s.Rational(1,2),0,0],[-1,0,0,0],[0,0,0,0]]),
   s.Matrix([[0,0,0,-1],[0,0,s.Rational(1,2),0],[0,s.Rational(1,2),0,0],[-1,0,0,0]]),
   s.Matrix([[0,0,0,0],[0,0,0,-s.Rational(1,2)],[0,0,2,0],[0,-s.Rational(1,2),0,0]])]

# These are exactly mu_net() in verify_borel_boundary.py, the basis used by
# verify_destabilizing_factors.py. This constant left change identifies the
# first relation with the symmetric net displayed above.
N_thread=[s.Matrix([[0,0,0,0],[1,0,0,0],[0,1,0,0],[0,0,1,0]]),
 s.diag(-1,-s.Rational(1,2),1,1),
 s.Matrix([[0,-s.Rational(1,2),0,0],[0,0,-2,0],[0,0,0,-1],[0,0,0,0]])]
H=s.Matrix([[0,0,0,-1],[0,0,s.Rational(1,2),0],[0,-1,0,0],[1,0,0,0]])
assert H.det()!=0 and N==[H*n for n in N_thread]
print('PASS: fixed invertible symmetrizer relates the endpoint-family net to the displayed symmetric net.')

def family(p,t,q):
    p,t,q=map(s.sympify,(p,t,q))
    return [s.Matrix([[0,0,p,s.Rational(25,16)*q*q+15*p*t],[-s.Rational(1,10),0,0,0],[0,-s.Rational(1,10),0,0]]),
      s.Matrix([[-s.Rational(3,10),0,-s.Rational(5,4)*q,12*p],[0,-s.Rational(1,5),t,q],[0,0,-s.Rational(1,10),0]]),
      s.Matrix([[0,s.Rational(3,5),-3*t,-3*q],[0,0,1,0],[0,0,0,s.Rational(6,5)]])]

def kappa(bs):
    return sum((s.kronecker_product(n,b) for n,b in zip(N,bs)),s.zeros(4*bs[0].rows,4*bs[0].cols))

def row_kernel(p,t,q):
    p,t,q=map(s.sympify,(p,t,q))
    # Polynomial basis, obtained from the constant 10-minor in the established
    # D4 family, followed by a fixed left symmetrization of the MU relation.
    return s.Matrix([[0,-1,0,-s.Rational(2,3),0,0,0,-5*q/24,5*p/3,5*q/72,-5*p/6,-25*p*t/3-125*q*q/144],
      [0,0,-1,0,-s.Rational(1,5),0,s.Rational(1,15),t/4,5*q/24,-t/12,-5*q/48,2*p/3]])

U=family(p,t,q);Q=row_kernel(p,t,q)
assert Q[:,[1,2]]==-s.eye(2)
assert all(s.expand(z)==0 for z in Q*kappa(U))
Z=s.Matrix(2,3,lambda i,j:sum(Q[i,3*a+j]*x[a] for a in range(4)))
minors=[s.expand(Z[:,[i,j]].det()) for i,j in combinations(range(3),2)]
for i,j in combinations(range(3),2):
    ai=s.Matrix([Q[0,3*a+i] for a in range(4)])
    bj=s.Matrix([Q[1,3*a+j] for a in range(4)])
    aj=s.Matrix([Q[0,3*a+j] for a in range(4)])
    bi=s.Matrix([Q[1,3*a+i] for a in range(4)])
    assert all(s.expand((ai.T*n*bj-aj.T*n*bi)[0])==0 for n in N)
origin={p:0,t:0,q:0}
assert Z.subs(origin)==s.Matrix([[-2*x[1]/3,-x[0],0],[x[2]/15,-x[1]/5,-x[0]]])
fixed_minors=[m.subs(origin) for m in minors]
assert fixed_minors==[(x[0]*x[2]+2*x[1]**2)/15,2*x[0]*x[1]/3,x[0]**2]
assert s.gcd_list(fixed_minors)==1
# Three independent quadratic generators, so the fixed point is in the
# height-two Hilbert--Burch locus. Their three distinguished coefficients
# certify independence.
monomials=[x[0]*x[2],x[0]*x[1],x[0]**2]
coef=s.Matrix([[s.Poly(m,*x).coeff_monomial(mm) for m in fixed_minors] for mm in monomials])
assert coef.det()==s.Rational(2,45)
print('PASS: polynomial cokernel basis; all three Hilbert--Burch minors are apolar to the MU net.')
print('PASS: unique Borel fixed point has independent minors with no common factor.')

# Exact Hom witness for the product of the dominant affine charts.
a,b,c,d,e,f=s.symbols('a b c d e f')
A=s.Matrix([
 [5*(768*a*d+1200*c*d*e+125*c*f**2-768*d**2-1200*d*e*f-125*f**3),
  -20*(240*a*b**2-16*a*c-80*a*f+25*b*c**2+80*c*d-240*d*e**2+16*d*f-25*e*f**2),
  10*(240*a*b-192*a*e+25*c**2-20*c*f-48*d*e-5*f**2)],
 [-30*(240*b*d*e+25*b*f**2-16*c*d-240*d*e**2+16*d*f-25*e*f**2),
  10*(48*a*b+192*b*d+5*c**2+20*c*f-240*d*e-25*f**2),
  -48*(4*a-5*b*f+5*c*e-4*d)],
 [30*(48*a*b+5*c**2-48*d*e-5*f**2),-384*(a-d),-48*(c-f)],
 [-96*(a-d),-40*(c-f),48*(b-e)]])
H=s.Matrix([
 [5*(768*a**2+1200*a*b*c-1200*a*b*f-768*a*d+125*c**3-125*c**2*f),
  -30*(240*a*b**2-240*a*b*e-16*a*c+16*a*f+25*b*c**2-25*c**2*e),
  30*(48*a*b+5*c**2-48*d*e-5*f**2),-96*(a-d)],
 [-20*(240*a*b**2-16*a*c-80*a*f+25*b*c**2+80*c*d-240*d*e**2+16*d*f-25*e*f**2),
  10*(240*a*b-192*a*e+25*c**2-20*c*f-48*d*e-5*f**2),-384*(a-d),-40*(c-f)],
 [10*(48*a*b+192*b*d+5*c**2+20*c*f-240*d*e-25*f**2),
  -48*(4*a-5*b*f+5*c*e-4*d),-48*(c-f),48*(b-e)]])
up,vp=family(a,b,c),[m.T for m in family(d,e,f)]
assert all(s.expand(z)==0 for u,v in zip(up,vp) for z in u*A-H*v)
assert A[3,:]==s.Matrix([[-96*(a-d),-40*(c-f),48*(b-e)]])
diagonal={d:a,e:b,f:c}
assert A.subs(diagonal)==s.zeros(4,3) and H.subs(diagonal)==s.zeros(3,4)
# The derivatives yield three independent Hom classes on the entire diagonal;
# the indicated last row of A alone is a constant invertible diagonal matrix.
deriv=s.Matrix.hstack(*(A[3,:].diff(var).subs(diagonal).T for var in [d,f,e]))
assert deriv==s.diag(96,40,-48)
print('PASS: universal nonzero endpoint Hom off the diagonal; three independent Hom directions on it.')

# A single exact rank certificate distinguishes Hom=1, Ext=4, rank(mu)=4
# generically from the diagonal Hom>=3. The proof of the global Hom
# obstruction does not rely on numerical sampling.
up=family(s.S.Zero,s.S.Zero,s.S.Zero)
vp=[m.T for m in family(s.S.One,s.S.Zero,s.S.Zero)]
def elementary(n,m,j):
    out=s.zeros(n,m);out[j//m,j%m]=1;return out
gauge=[]
for j in range(12):
    z=elementary(3,4,j);gauge.append(s.Matrix([a for v in vp for a in z*v]))
for j in range(12):
    z=elementary(4,3,j);gauge.append(s.Matrix([a for u in up for a in -u*z]))
g=s.Matrix.hstack(*gauge)
left=row_kernel(0,0,0);right=row_kernel(1,0,0).T
phi=s.Matrix.hstack(*(s.Matrix(list(left*s.kronecker_product(N[i],elementary(3,3,j))*right)) for i in range(3) for j in range(9)))
assert all(s.expand(z)==0 for z in phi*g)
assert g.rank()==23 and phi.rank()==4
print('PASS: one exact off-diagonal pair has Hom=1, Ext^1=4 and connecting rank=4.')
