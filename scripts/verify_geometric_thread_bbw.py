#!/usr/bin/env python3
"""2026-12-05: extra exact BBW and RR certificates for the geometric bridge.

Run python3 scripts/verify_geometric_thread_bbw.py.
No dependency beyond Python's standard library. The finite BBW rule is the same
as scripts/verify_classical_bbw.py, here self contained for independent review.
This checks representation combinatorics and RR arithmetic, not geometric
exactness, the identity of a spectral-sequence differential, or fullness.
"""
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
import json


def vertical_strip(partition, size):
    for indices in combinations(range(3), size):
        out = tuple(partition[i] + (i in indices) for i in range(3))
        if out[0] >= out[1] >= out[2]:
            yield out


def bott(mu, twist):
    seq = tuple(mu[i] + twist + 6 - i for i in range(3)) + (3, 2, 1, 0)
    if len(set(seq)) < 7:
        return None
    q = sum(seq[i] < seq[j] for i in range(7) for j in range(i + 1, 7))
    ordered = sorted(seq, reverse=True)
    return q, tuple(ordered[i] - (6-i) for i in range(7))


def enumerate_terms(strips, extra_twist):
    output = []
    partitions = [(a,b,c) for a in range(4) for b in range(a+1) for c in range(b+1)]
    assert len(partitions) == 20
    for lam in partitions:
        j = sum(lam)
        terms = Counter({lam: 1})
        for size in strips:
            new = Counter()
            for term, multiplicity in terms.items():
                for target in vertical_strip(term, size):
                    new[target] += multiplicity
            terms = new
        transpose = tuple(sum(lam[k] >= i for k in range(3)) for i in range(1,4))
        for mu, multiplicity in terms.items():
            result = bott(mu, -j+extra_twist)
            if result is not None:
                q, weight = result
                output.append((j, q, weight, transpose, multiplicity))
    return output


def mul(x, y):
    # ch=(rank, coefficient of H, coefficient of ell, coefficient of pt).
    # H^2=22 ell and H.ell=pt.
    r,a,b,c = x
    s,d,e,f = y
    return (r*s, r*d+s*a, r*e+s*b+22*a*d,
            r*f+s*c+a*e+b*d)


def dual(x):
    r,a,b,c = x
    return r,-a,b,-c


def chi(x):
    r,a,b,c = x
    return r+F(23,6)*a+F(1,2)*b+c


def verify():
    z = (0,0,0,0,0,0,0)
    terms = {
        'Udual_squared': enumerate_terms([1,1],0),
        'Udual_squared_minus1': enumerate_terms([1,1],-1),
    }
    assert terms['Udual_squared'] == [
        (0,0,(2,0,0,0,0,0,0),(0,0,0),1),
        (0,0,(1,1,0,0,0,0,0),(0,0,0),1),
        (1,0,z,(1,0,0),1),
    ]
    assert terms['Udual_squared_minus1'] == []
    E = (F(2),F(-1),F(4),F(-1,6))
    U = (F(3),F(-1),F(1),F(1,3))
    Qdual = (F(4),F(-1),F(-1),F(1,3))
    O = (F(1),F(0),F(0),F(0))
    wedge2U = (F(3),F(-2),F(12),F(-4,3))
    assert tuple(4*x for x in E) == tuple(a+3*b-c for a,b,c in zip(wedge2U,U,Qdual))
    G = [[chi(mul(dual(x),y)) for y in (E,U,Qdual,O)] for x in (E,U,Qdual,O)]
    expected = [[1,4,8,8],[0,1,3,7],[0,0,1,7],[0,0,0,1]]
    assert G == expected
    assert chi(E)==0 and chi(dual(E))==8
    # For rank-two E*, c1=H and c2=7 ell.
    top_segre = 22-2*7
    assert top_segre==8
    return {'BBW':terms,'Euler_matrix':expected,'chi_Edual':8,
            'top_intersection_O_PEdual_1':top_segre,
            'scope':'exact finite BBW combinatorics and RR arithmetic only'}


if __name__ == '__main__':
    print(json.dumps(verify(),indent=2))
