#!/usr/bin/env python3
"""Finite Borel--Bott--Weil enumeration for classical-recovery.tex.

Run from the repository root: python3 scripts/verify_classical_bbw.py.

Input: Gr(3,7), E=(wedge^2 U*) tensor N*, dim N=3.
No general symbolic representation package is used.
"""
from itertools import combinations
from collections import Counter
import json


def vertical_strip(partition, size):
    for indices in combinations(range(3),size):
        out=tuple(partition[i]+(i in indices) for i in range(3))
        if out[0]>=out[1]>=out[2]:yield out


def bott(mu,twist):
    sequence=tuple(mu[i]+twist+6-i for i in range(3))+(3,2,1,0)
    if len(set(sequence))<7:return None
    degree=sum(sequence[i]<sequence[j] for i in range(7) for j in range(i+1,7))
    ordered=sorted(sequence,reverse=True)
    weight=tuple(ordered[i]-(6-i) for i in range(7))
    return degree,weight


def verify():
    partitions=[(a,b,c) for a in range(4) for b in range(a+1) for c in range(b+1)]
    assert len(partitions)==20
    surviving={}
    for name,strips,extra_twist in [('O',[],0),('U',[2],-1),('Udual',[1],0),
                                   ('EndU',[2,1],-1),('wedge2Udual',[2],0)]:
        output=[]
        for lam in partitions:
            j=sum(lam)
            terms=Counter({lam:1})
            for size in strips:
                new=Counter()
                for term,multiplicity in terms.items():
                    for target in vertical_strip(term,size):new[target]+=multiplicity
                terms=new
            for mu,multiplicity in terms.items():
                result=bott(mu,-j+extra_twist)
                if result is not None:
                    degree,weight=result
                    transpose=tuple(sum(lam[k]>=i for k in range(3)) for i in range(1,4))
                    output.append({'j':j,'q':degree,'GL7_weight':weight,
                                   'N_partition':transpose,'multiplicity':multiplicity})
        surviving[name]=output
    z=(0,0,0,0,0,0,0)
    expected={
        'O':[(0,0,z,(0,0,0),1)],
        'U':[],
        'Udual':[(0,0,(1,0,0,0,0,0,0),(0,0,0),1)],
        'EndU':[(0,0,z,(0,0,0),1)],
        'wedge2Udual':[(0,0,(1,1,0,0,0,0,0),(0,0,0),1),(1,0,z,(1,0,0),1)]}
    for name,items in surviving.items():
        actual=[(x['j'],x['q'],x['GL7_weight'],x['N_partition'],x['multiplicity']) for x in items]
        assert actual==expected[name],(name,actual)
    return {'partitions_in_3x3':20,'nonzero_BBW_terms':surviving,
            'scope':'exact finite BBW combinatorics; geometric recovery also uses BKM model and bundle theorems'}

if __name__=='__main__':print(json.dumps(verify(),indent=2))
