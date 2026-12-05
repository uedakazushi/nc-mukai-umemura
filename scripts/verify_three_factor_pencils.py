#!/usr/bin/env python3
"""2026-12-05: exact linear identities used in the smooth three-factor obstruction.

This certificate checks the pencil/conormal linear algebra.  The bundle,
projectivity, and Chern-class arguments are proved separately in the TeX.
"""
import sympy as sp

M = sp.Matrix(3, 3, sp.symbols('m0:9'))
pencils = {
    'image': [sp.Matrix([[1,0,0],[0,1,0],[0,0,0]]),
              sp.Matrix([[0,1,0],[0,0,1],[0,0,0]])],
    'mixed': [sp.Matrix([[1,0,0],[0,0,1],[0,0,0]]),
              sp.Matrix([[0,1,0],[0,0,0],[0,0,1]])],
    'kernel': [sp.Matrix([[1,0,0],[0,1,0],[0,0,0]]),
               sp.Matrix([[0,0,0],[1,0,0],[0,1,0]])],
}

def equations(matrix):
    return [matrix[i,j]-matrix[j,i] for i in range(3)
            for j in range(i+1,3)]

solutions = {}
for name, pair in pencils.items():
    answer = next(iter(sp.linsolve(
        [e for P in pair for e in equations(M*P)], list(M))))
    solutions[name] = sp.Matrix(3,3,answer)

a,b,c,d,e = sp.symbols('a b c d e')
expected = {
    'image': sp.Matrix([[0,0,M[0,2]],[0,0,M[1,2]],[0,0,M[2,2]]]),
    'mixed': sp.Matrix([[0,M[2,0],0],[0,0,M[2,0]],
                        [M[2,0],M[2,1],M[2,2]]]),
    'kernel': sp.Matrix([[M[0,0],M[1,0],M[1,1]],
                         [M[1,0],M[1,1],M[1,2]],[0,0,0]]),
}
assert solutions == expected
assert solutions['mixed'].det() == M[2,0]**3

N = sp.Matrix(3,3,sp.symbols('n0:9'))
pair = pencils['kernel']
answer = next(iter(sp.linsolve(
    [v for T in pair for P in pair for v in equations(T.T*N*P)],list(N))))
hankel = sp.Matrix(3,3,answer)
assert hankel == sp.Matrix([[N[0,0],N[1,0],N[2,0]],
                            [N[1,0],N[2,0],N[2,1]],
                            [N[2,0],N[2,1],N[2,2]]])
assert hankel == hankel.T

skew = [sp.Matrix([[0,1,0],[-1,0,0],[0,0,0]]),
        sp.Matrix([[0,0,1],[0,0,0],[-1,0,0]]),
        sp.Matrix([[0,0,0],[0,0,1],[0,-1,0]])]
answer = next(iter(sp.linsolve(
    [v for P in skew for v in equations(M*P)],list(M))))
assert answer == (0,)*9

s,t = sp.symbols('s t')
P = pencils['kernel'][0]*s+pencils['kernel'][1]*t
annihilator = sp.Matrix([t*t,-s*t,s*s])
assert (annihilator.T*P) == sp.zeros(1,3)
assert annihilator[1]**2 == annihilator[0]*annihilator[2]
print('All three-factor pencil/conormal identities passed over Q.')
