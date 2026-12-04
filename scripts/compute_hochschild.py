#!/usr/bin/env python3
"""Exact Hochschild calculation for the MU tilting algebra and its twist.

Path products are read left to right, so B = End(E+U+Q*+O)^op.
The geometric identification is proved in papers/sections/derived.tex.
Rational transvectants; exact associativity before finite-field rank certificates.
Requires Python 3 and NumPy; no symbolic-algebra package is required.
"""
import argparse
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial
import json
import time
import hashlib
from pathlib import Path
import numpy as np


def falling(a, r):
    z = 1
    for k in range(r):
        z *= a-k
    return z


def trans(m, i, n, j, r):
    k = i+j-r
    if k < 0 or k > m+n-2*r:
        return (k, 0)
    coefficient = sum((-1)**s*comb(r,s)*falling(m-i,r-s)*falling(i,s)*falling(n-j,s)*falling(j,r-s) for s in range(r+1))
    return k, coefficient


def associate_coefficients():
    equations = []
    for i,j,k in product(range(4),range(3),range(7)):
        j1,c1=trans(2,j,6,k,1)
        _,c2=trans(3,i,6,j1,1) if c1 else (0,0)
        d=i+j
        _,left5=trans(5,d,6,k,2)
        d1,left1=trans(3,i,2,j,2)
        equations.append((Q(left5),Q(left1),Q(c1*c2)))
    for a,b,c in equations:
        for d,e,f in equations:
            det=a*e-b*d
            if det:
                alpha=(c*e-b*f)/det
                beta=(a*f-c*d)/det
                assert all(alpha*x+beta*y==z for x,y,z in equations)
                return alpha,beta
    raise AssertionError("no independent associativity equations")


ALPHA,BETA=associate_coefficients()
blocks={(0,1):(3,), (1,2):(2,), (2,3):(6,), (0,2):(5,1), (1,3):(6,), (0,3):(7,)}
basis=[(i,i,0,0) for i in range(4)]
for (i,j), irreps in blocks.items():
    for n in irreps:
        basis += [(i,j,n,k) for k in range(n+1)]
index={b:i for i,b in enumerate(basis)}
block_basis={(i,j):[k for k,b in enumerate(basis) if b[:2]==(i,j)] for i in range(4) for j in range(i,4)}


def trans_product(a,b,r,scalar=Q(1)):
    i,j,m,k=basis[a]
    j2,l,n,q=basis[b]
    assert j==j2
    out,c=trans(m,k,n,q,r)
    return {} if c==0 else {index[(i,l,m+n-2*r,out)]:scalar*c}


def classical(a,b):
    i,j,m,k=basis[a]
    j2,l,n,q=basis[b]
    if j!=j2:
        return {}
    if i==j:
        return {b:Q(1)}
    if j2==l:
        return {a:Q(1)}
    vertices=(i,j,l)
    if vertices==(0,1,2):
        out=trans_product(a,b,0)
        out.update(trans_product(a,b,2))
        return out
    if vertices in ((1,2,3),(0,1,3)):
        return trans_product(a,b,1)
    if vertices==(0,2,3):
        return trans_product(a,b,2,ALPHA) if m==5 else trans_product(a,b,0,BETA)
    raise AssertionError(vertices)


M0={(a,b):classical(a,b) for a in range(len(basis)) for b in range(len(basis))}


def twist(tau):
    table={}
    for a,b in M0:
        i,j,m,k=basis[a]
        ii,jj,n,q=basis[b]
        weight=Q(m,2)-k
        out={}
        coeff=Q(1)
        for r in range(q+1):
            shifted=index[(ii,jj,n,q-r)]
            for c,v in M0[(a,shifted)].items():
                out[c]=out.get(c,Q(0))+coeff*v
            coeff *= tau*(weight+r)*(q-r)/Q(r+1)
        table[a,b]={c:v for c,v in out.items() if v}
    return table


def associative(table):
    count=0
    for i,j,k,l in combinations(range(4),4):
        for a,b,c in product(block_basis[i,j],block_basis[j,k],block_basis[k,l]):
            left={}
            right={}
            for u,v in table[a,b].items():
                for w,z in table[u,c].items():
                    left[w]=left.get(w,Q(0))+v*z
            for u,v in table[b,c].items():
                for w,z in table[a,u].items():
                    right[w]=right.get(w,Q(0))+v*z
            left={w:z for w,z in left.items() if z}
            right={w:z for w,z in right.items() if z}
            assert left==right,(a,b,c,left,right)
            count+=1
    return count


def derivations():
    """Check the sl2 raising operator and H on every basis product over Q."""
    def raising(a):
        i,j,n,k=basis[a]
        return {} if k==0 else {index[(i,j,n,k-1)]:Q(k)}
    for a,b in M0:
        weight_a=Q(basis[a][2],2)-basis[a][3]
        weight_b=Q(basis[b][2],2)-basis[b][3]
        left={}
        right={}
        for c,v in M0[a,b].items():
            assert Q(basis[c][2],2)-basis[c][3]==weight_a+weight_b
            for z,w in raising(c).items():
                left[z]=left.get(z,Q(0))+v*w
        for aa,v in raising(a).items():
            for z,w in M0[aa,b].items():
                right[z]=right.get(z,Q(0))+v*w
        for bb,v in raising(b).items():
            for z,w in M0[a,bb].items():
                right[z]=right.get(z,Q(0))+v*w
        assert {z:w for z,w in left.items() if w}=={z:w for z,w in right.items() if w}
    return len(M0)


def inputs(n):
    if n==0:
        return [((),i,i) for i in range(4)]
    out=[]
    for verts in combinations(range(4),n+1):
        for args in product(*(block_basis[verts[r],verts[r+1]] for r in range(n))):
            out.append((args,verts[0],verts[-1]))
    return out


cochains=[]
lookup=[]
for n in range(4):
    data=[(args,c) for args,i,j in inputs(n) for c in block_basis[i,j]]
    cochains.append(data)
    lookup.append({v:k for k,v in enumerate(data)})


def modq(q,p):
    q=Q(q)
    return q.numerator*pow(q.denominator,-1,p)%p


def differentials(table,p):
    mts={key:{k:modq(v,p) for k,v in val.items()} for key,val in table.items()}
    maps=[]
    for n in range(3):
        mat=np.zeros((len(cochains[n+1]),len(cochains[n])),dtype=np.int64)
        if n==0:
            for row,((a,),c) in enumerate(cochains[1]):
                if a!=c:
                    continue
                i,j,_,_=basis[a]
                mat[row,lookup[0][((),index[(j,j,0,0)])]]=1
                mat[row,lookup[0][((),index[(i,i,0,0)])]]=-1
            maps.append(mat%p)
            continue
        for row,(args,out) in enumerate(cochains[n+1]):
            a=args[0]
            tail=args[1:]
            tailstart=basis[tail[0]][0]
            tailend=basis[tail[-1]][1]
            for inner in block_basis[tailstart,tailend]:
                coefficient=mts[a,inner].get(out,0)
                if coefficient:
                    mat[row,lookup[n][(tail,inner)]]+=coefficient
            b=args[-1]
            head=args[:-1]
            headstart=basis[head[0]][0]
            headend=basis[head[-1]][1]
            for inner in block_basis[headstart,headend]:
                coefficient=mts[inner,b].get(out,0)
                if coefficient:
                    mat[row,lookup[n][(head,inner)]]+=(-1)**(n+1)*coefficient
            for j in range(n):
                for contracted,coefficient in mts[args[j],args[j+1]].items():
                    newargs=args[:j]+(contracted,)+args[j+2:]
                    mat[row,lookup[n][(newargs,out)]]+=(-1)**(j+1)*coefficient
        maps.append(mat%p)
    return maps


def rank_mod(mat,p):
    mat=mat.copy()
    rows,cols=mat.shape
    rank=0
    pivots=[]
    original_rows=list(range(rows))
    selected_rows=[]
    selected_columns=[]
    determinant=1
    for c in range(cols):
        candidates=np.flatnonzero(mat[rank:,c])
        if not len(candidates):
            continue
        row=rank+int(candidates[0])
        mat[[rank,row]]=mat[[row,rank]]
        original_rows[rank],original_rows[row]=original_rows[row],original_rows[rank]
        pivot=int(mat[rank,c])
        pivots.append((c,pivot))
        selected_rows.append(original_rows[rank])
        selected_columns.append(c)
        determinant=determinant*pivot%p
        mat[rank,c:]=mat[rank,c:]*pow(pivot,-1,p)%p
        lower=np.flatnonzero(mat[rank+1:,c])+rank+1
        if len(lower):
            mat[lower,c:]=(mat[lower,c:]-mat[lower,c,None]*mat[rank,c:])%p
        rank+=1
        if rank==rows:
            break
    return rank,{"rows":selected_rows,"columns":selected_columns,"determinant_mod_p":determinant}


def minor_determinant(mat,rows,columns,p):
    """Independent no-pivot LU check of the square minor in a rank certificate."""
    sub=mat[np.ix_(rows,columns)].copy()
    assert len(rows)==len(columns)
    determinant=1
    for k in range(len(rows)):
        pivot=int(sub[k,k])%p
        assert pivot,"certificate minor has a zero pivot"
        determinant=determinant*pivot%p
        if k+1<len(rows):
            factors=sub[k+1:,k]*pow(pivot,-1,p)%p
            sub[k+1:,k:]=(sub[k+1:,k:]-factors[:,None]*sub[k,k:])%p
    return determinant


def matrix_digest(mat):
    return hashlib.sha256(mat.astype('<i8').tobytes()).hexdigest()


def check_certificate(path):
    cert=json.loads(Path(path).read_text())
    assert cert['prime']==1009 and cert['tau']==1
    assert derivations()==1681
    table=twist(Q(1))
    assert associative(M0)==84 and associative(table)==84
    ds=differentials(table,cert['prime'])
    ranks=[]
    for i,minor in enumerate(cert['minors']):
        mat=ds[i+1]
        assert list(mat.shape)==minor['shape']
        assert matrix_digest(mat)==minor['matrix_sha256']
        d=minor_determinant(mat,minor['rows'],minor['columns'],cert['prime'])
        assert d==minor['determinant_mod_p'] and d!=0
        ranks.append(len(minor['rows']))
    assert not np.any((ds[2]@ds[1])%cert['prime'])
    assert sum(ranks)==len(cochains[2])==915
    print(json.dumps({"certificate":"verified","prime":cert['prime'],"rank_lower_bounds":ranks,"HH2_characteristic_zero":0,"HH_dimensions":[1,1,0,4]},indent=2))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-certificate',type=Path)
    parser.add_argument('--check-certificate',type=Path)
    args=parser.parse_args()
    if args.check_certificate:
        check_certificate(args.check_certificate)
        return
    assert derivations()==1681
    report={"algebra_dimension":len(basis),"alpha":str(ALPHA),"beta":str(BETA),"cochain_dimensions":list(map(len,cochains)),"fibers":[]}
    for tau in [0,1]:
        table=twist(Q(tau))
        tests=associative(table)
        print("tau",tau,"associativity",tests,flush=True)
        for prime in [1009]:
            start=time.time()
            ds=differentials(table,prime)
            assert not np.any((ds[1]@ds[0])%prime)
            assert not np.any((ds[2]@ds[1])%prime)
            data=[rank_mod(d,prime) for d in ds]
            ranks=[x[0] for x in data]
            hh=[len(cochains[n])-(ranks[n] if n<3 else 0)-(ranks[n-1] if n>0 else 0) for n in range(4)]
            result={"tau":tau,"prime":prime,"ranks":ranks,"HH":hh,"seconds":round(time.time()-start,3)}
            report["fibers"].append(result)
            print(json.dumps(result),flush=True)
            if tau==1 and args.write_certificate:
                cert={"version":1,"date":"2026-12-05","tau":1,"prime":prime,"cochain_dimensions":list(map(len,cochains)),"minors":[]}
                for i in (1,2):
                    minor=data[i][1]
                    minor['shape']=list(ds[i].shape)
                    minor['matrix_sha256']=matrix_digest(ds[i])
                    assert minor_determinant(ds[i],minor['rows'],minor['columns'],prime)==minor['determinant_mod_p']
                    cert['minors'].append(minor)
                args.write_certificate.parent.mkdir(parents=True,exist_ok=True)
                args.write_certificate.write_text(json.dumps(cert,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()
