#!/usr/bin/env python3
"""Exact checks for the MU stable (3,2) factor rank locus.

The scheme reconstruction is proved in the text. This checks the normalized
sl2 matrices, stable representative, rank, determinantal ideal, Groebner basis,
local nilpotent equation, and Hilbert numerator, all over QQ.
"""
from itertools import combinations
import sympy as sp

a, b, c, d, t = sp.symbols('a b c d t')
E = sp.Matrix([[0, 3, 0, 0], [0, 0, 2, 0], [0, 0, 0, 1], [0, 0, 0, 0]])
H = sp.diag(3, 1, -1, -3)
F = sp.Matrix([[0, 0, 0, 0], [1, 0, 0, 0], [0, 2, 0, 0], [0, 0, 3, 0]])
assert H*E-E*H == 2*E
assert H*F-F*H == -2*F
assert E*F-F*E == H
q = sp.Matrix([a, b, c, d])
M = sp.Matrix.hstack(E*q, H*q, F*q)
assert M == sp.Matrix([[3*b, 3*a, 0], [2*c, b, a], [d, -c, 2*b], [0, -3*d, 3*c]])
polys = [a*a*d-3*a*b*c+2*b**3, a*b*d-2*a*c*c+b*b*c,
         a*c*d-2*b*b*d+b*c*c, a*d*d-3*b*c*d+2*c**3]
minors = [sp.expand(M[list(rows), :].det()) for rows in combinations(range(4), 3)]
assert minors == [3*polys[0], 9*polys[1], -9*polys[2], -3*polys[3]]
# Identify the classical Jacobian ribbon of the twisted cubic net.
J = sp.Matrix([a*c-b*b, a*d-b*c, b*d-c*c]).jacobian([a,b,c,d])
jacobian_minors = [sp.expand(J[:,list(cols)].det()) for cols in combinations(range(4),3)]
assert jacobian_minors == [polys[3], -polys[2], -polys[1], polys[0]]
G = sp.groebner(polys, a, b, c, d, order='grevlex', domain=sp.QQ)
assert list(G) == [polys[0]/2, polys[1], polys[2], polys[3]/2]
leading = [p.LM(order='grevlex').exponents for p in G.polys]
assert leading == [(0, 3, 0, 0), (0, 2, 1, 0), (0, 1, 2, 0), (0, 0, 3, 0)]
# Independently check Buchberger's six S-polynomials against the stated basis.
for i, j in combinations(range(4), 2):
    pi, pj = G.polys[i], G.polys[j]
    li, lj = leading[i], leading[j]
    lcm = tuple(max(x, y) for x, y in zip(li, lj))
    mi = sp.prod(x**(z-y) for x, z, y in zip((a,b,c,d), lcm, li))
    mj = sp.prod(x**(z-y) for x, z, y in zip((a,b,c,d), lcm, lj))
    s_poly = mi*pi.as_expr()/pi.LC(order='grevlex') - mj*pj.as_expr()/pj.LC(order='grevlex')
    assert G.reduce(sp.expand(s_poly))[1] == 0
numerator = 0
for mask in range(1 << len(leading)):
    subset = [leading[i] for i in range(len(leading)) if mask >> i & 1]
    degree = sum(max([exps[j] for exps in subset], default=0) for j in range(4))
    numerator += (-1)**len(subset) * t**degree
assert sp.expand(numerator) == 1 - 4*t**3 + 3*t**4
assert sp.cancel(numerator/(1-t)**4 - (1+2*t+3*t*t)/(1-t)**2) == 0
local = sp.groebner([p.subs(a, 1) for p in polys], d, c, b, order='lex', domain=sp.QQ)
assert all(sp.expand(x-y) == 0 for x, y in zip(local, [d-3*b*c+2*b**3, (c-b*b)**2]))
assert len(local.polys) == 2
u = sp.symbols('u')
assert all(sp.rem(sp.expand(p.subs({a:1, c:b*b+u, d:b**3+3*b*u})), u*u, u) == 0 for p in polys)

beta = [sp.Matrix([[0,3,0], [1,0,0]]),
        sp.Matrix([[0,0,3], [0,1,0]]),
        sp.Matrix([[0,0,0], [0,0,1]])]
kappa = sum((sp.kronecker_product(N, B) for N, B in zip((E,H,F), beta)), sp.zeros(8,12))
assert kappa.rank() == 7
assert sp.Matrix.vstack(*beta).rank() == 3
assert sp.Matrix.hstack(*beta).rank() == 2
s, z = sp.symbols('s z')
phi_beta = sp.Matrix.vstack(*(sp.Matrix([[s,z]])*B for B in beta))
assert phi_beta == sp.Matrix([[z,3*s,0], [0,z,3*s], [0,0,z]])
two_minors = {sp.expand(phi_beta.extract(I,J).det()) for I in combinations(range(3),2) for J in combinations(range(3),2)}
assert z*z in two_minors and 9*s*s in two_minors
# Petri differential rank at the representative.
K = sp.Matrix.hstack(*kappa.nullspace())
Q = sp.Matrix.vstack(*(v.T for v in kappa.T.nullspace()))
columns = []
for N in (E,H,F):
    for i in range(2):
        for j in range(3):
            dot = sp.zeros(2,3); dot[i,j] = 1
            columns.append(sp.Matrix(list(Q*sp.kronecker_product(N,dot)*K)))
petri_rank = sp.Matrix.hstack(*columns).rank()
assert petri_rank == 4
assert 18 - (3*3+2*2-1) - petri_rank == 2
print('Verified: stable representative, kappa rank 7, Petri rank 4, tangent dimension 2.')
print('Verified: four cubic maximal minors, Groebner initial ideal (b,c)^3, Hilbert numerator 1-4t^3+3t^4.')
print('Verified: chart ring QQ[b,u]/(u^2), c=b^2+u, d=b^3+3bu.')
print('Verified: the same ideal is the Jacobian ribbon of (ac-b^2, ad-bc, bd-c^2).')
