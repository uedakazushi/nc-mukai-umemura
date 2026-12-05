#!/usr/bin/env python3
"""Exact Borel fixed-point candidate reduction for the MU rank locus.

Default: exhaustive dimensions <=4 plus open-orbit witnesses.
--max-dim 7 reproduces all 17, 55, 373 necessary types in dimensions 5,6,7.
Necessary interval types alone are NOT asserted stable or incident.
The separate small-factor/seven-factor checkers apply further exclusions.
"""
from pathlib import Path
from collections import Counter
from itertools import product, combinations_with_replacement
import argparse,json,sys
import sympy as sp
_default=Path(__file__).resolve().parents[1]
_parser=argparse.ArgumentParser()
_parser.add_argument('--repo-root',type=Path,default=_default)
_parser.add_argument('--max-dim',type=int,default=4,choices=range(1,8))
_parser.add_argument('--output',type=Path)
_args=_parser.parse_args()
sys.path.insert(0,str(_args.repo_root/'scripts'))
from verify_ga_completions import partitions,tensor as jordan_tensor
from compute_hochschild import trans
import verify_classification as cl

def intervals(partition,n):
    groups=Counter(partition)
    choices=[]
    for length,multiplicity in sorted(groups.items(),reverse=True):
        choices.append([tuple((a,length) for a in aa) for aa in combinations_with_replacement(range(2*n-length+1),multiplicity)])
    for blocks in product(*choices):
        yield tuple(x for block in blocks for x in block)

def weights(intervals):
    ans=Counter()
    for a,l in intervals:
        for w in range(a,a+l):ans[w]+=1
    return ans

def hom_int(src,tgt):
    a,l=src;b,m=tgt
    return int(b<=a<=b+m-1<=a+l-1)

def hom_b(src,tgt):return sum(hom_int(i,j) for i in src for j in tgt)

def tensor_int(xs,ys):
    return tuple((a+b+j,l+m-1-2*j) for a,l in xs for b,m in ys for j in range(min(l,m)))

def dual_int(xs):return tuple((-a-l+1,l) for a,l in xs)

def ga_pairs(n):
    ans=[]
    for cp in partitions(n):
        for fp in partitions(n):
            c,f=Counter(cp),Counter(fp)
            u=jordan_tensor(c,c);u.update(jordan_tensor(f,f));v=jordan_tensor(Counter({3:1}),jordan_tensor(c,f));stop=max(u.keys()|v.keys())+1
            if all(sum(x for k,x in u.items() if k>=m)-int(m==1)<=sum(x for k,x in v.items() if k>=m) for m in range(1,stop)):ans.append((cp,fp))
    return ans

def schur_weight(c,f):
    out=Counter()
    for x,z in [(c,c),(f,f)]:
        for a,u in x.items():
            for b,v in z.items():out[b-a]+=u*v
    for a,u in c.items():
        for b,v in f.items():
            for shift in [-1,0,1]:out[b-a+shift]-=u*v
    return all(v<=int(k==0) for k,v in out.items())

def stable_hall(c,f):
    ws=list(c);n=sum(c.values())
    for mask in range(1,1<<len(ws)):
        chosen=[ws[i] for i in range(len(ws)) if mask>>i&1]
        dc=sum(c[w] for w in chosen)
        df=sum(min(fv,sum(c[w] for w in chosen if abs(w-v)<=1)) for v,fv in f.items())
        if df<dc or (dc<n and df<=dc):return False
    return True

def connected(c,f):
    vertices={(0,w) for w in c}|{(1,w) for w in f}
    seen={next(iter(vertices))}
    todo=list(seen)
    while todo:
        side,w=todo.pop()
        for shift in [-1,0,1]:
            v=(1-side,w+shift)
            if v in vertices and v not in seen:seen.add(v);todo.append(v)
    return seen==vertices

def enumerate_types(n):
 from collections import defaultdict
 pairs=ga_pairs(n);ps={p for pair in pairs for p in pair};cache={};indexes={}
 for p in ps:
  cache[p]=[];index=defaultdict(list)
  for ii in intervals(p,n):
   w=weights(ii);lo=min(w);hi=max(w)
   if lo>1:continue
   record=(ii,w,lo,hi,sum(1<<x for x in w))
   cache[p].append(record);index[(lo,hi)].append(record)
  indexes[p]=index
 counts=Counter();records=[]
 for pi,(cp,fp) in enumerate(pairs):
  for ci,c,clo,chi,cm in cache[cp]:
   flo_values=[0,1] if clo==0 else [0]
   for flo in flo_values:
    for fhi in range(chi-1,chi+2):
     for fi,f,_,_,fm in indexes[fp].get((flo,fhi),[]):
      counts['endpoint_filtered']+=1
      um=cm|fm
      if um&(um+1):continue
      cross=(cm&(fm>>1))|(fm&(cm>>1));cut=(1<<(um.bit_length()-1))-1
      if cross&cut!=cut:continue
      if not connected(c,f):continue
      if not schur_weight(c,f):continue
      counts['Schur_weight']+=1
      if not stable_hall(c,f) or not stable_hall(f,c):continue
      counts['stable_weight_Hall']+=1
      bci=tensor_int(((-1,3),),ci)
      hc=hom_b(ci,ci);hf=hom_b(fi,fi);hb=hom_b(bci,fi)
      if hc+hf-hb>1:continue
      counts['Borel_End_dimension']+=1
      u=tensor_int(dual_int(ci),ci)+tensor_int(dual_int(fi),fi)
      v=tensor_int(((-1,3),),tensor_int(dual_int(ci),fi))
      lo=min(a for a,l in u+v);hi=max(a+l-1 for a,l in u+v)
      ok=True
      for a in range(lo,hi+1):
       for end in range(a,hi+1):
        z=((a,end-a+1),)
        if hom_b(z,u)-hom_b(z,((0,1),))>hom_b(z,v):ok=False;break
       if not ok:break
      if not ok:continue
      counts['all_interval_Hom_tests']+=1
      records.append({'C':ci,'F':fi,'Hom_beta':hb,'EndC_B':hc,'EndF_B':hf})
 # Restore the lexicographic interval order used by the previous enumerator.
 pair_order={(cp,fp):j for j,(cp,fp) in enumerate(pairs)}
 records.sort(key=lambda x:(pair_order[(tuple(l for a,l in x['C']),tuple(l for a,l in x['F']))],x['C'],x['F']))
 return {'n':n,'Ga_partition_pairs':len(pairs),'counts':dict(counts),'survivors':records}

def module(intervals):
    weights=[];n=sum(l for a,l in intervals);e=sp.zeros(n);offset=0
    for a,l in intervals:
        weights.extend(range(a,a+l))
        for i in range(l-1):e[offset+i+1,offset+i]=1
        offset+=l
    return weights,e

def hom_basis(ci,fi):
    cw,ce=module(ci);fw,fe=module(fi);n=len(cw)
    slots=[(b,i,j) for b in range(3) for i in range(n) for j in range(n) if fw[i]-cw[j]==1-b]
    cols=[]
    for slot in slots:
        bs=[sp.zeros(n) for _ in range(3)];b,i,j=slot;bs[b][i,j]=1
        residual=[fe*bs[0]-bs[0]*ce,fe*bs[1]-bs[1]*ce-bs[0],fe*bs[2]-bs[2]*ce-2*bs[1]]
        cols.append(sp.Matrix([v for m in residual for v in m]))
    if not cols:return []
    constraints=sp.Matrix.hstack(*cols)
    result=[]
    for sol in constraints.nullspace():
        bs=[sp.zeros(n) for _ in range(3)]
        for v,(b,i,j) in zip(sol,slots):bs[b][i,j]=v
        result.append(bs)
    return result

def mu_net():
    ab=sp.zeros(8,12)
    for i in range(4):
        for j in range(3):
            k,c=trans(3,i,2,j,0);ab[k,3*i+j]=c
            k,c=trans(3,i,2,j,2)
            if c:ab[6+k,3*i+j]=c
    r=sp.Matrix.hstack(*ab.nullspace())
    return [sp.Matrix(4,4,lambda i,j:r[3*i+b,j]) for b in range(3)]

def kappa(bs):
    n=bs[0].rows
    return sum((sp.kronecker_product(N[b],bs[b]) for b in range(3)),sp.zeros(4*n))

def enddim(bs):
    n=bs[0].rows;cols=[]
    for i in range(n*n):
        g=cl.elementary(n,n,i);cols.append(sp.Matrix([v for b in bs for v in b*g]))
    for i in range(n*n):
        g=cl.elementary(n,n,i);cols.append(sp.Matrix([v for b in bs for v in -g*b]))
    return 2*n*n-cl.rank_q(sp.Matrix.hstack(*cols))

def module_hom_basis(src,tgt):
    ns=sum(l for a,l in src);nt=sum(l for a,l in tgt);out=[];s0=0
    for a,l in src:
        t0=0
        for b,m in tgt:
            if b<=a<=b+m-1<=a+l-1:
                mat=sp.zeros(nt,ns)
                for i in range(l):
                    j=a-b+i
                    if 0<=j<m:mat[t0+j,s0+i]=1
                out.append(mat)
            t0+=m
        s0+=l
    return out

def enddim_borel(bs,ci,fi):
    cb=module_hom_basis(ci,ci);fb=module_hom_basis(fi,fi)
    cols=[sp.Matrix([v for b in bs for v in b*g]) for g in cb]+[sp.Matrix([v for b in bs for v in -g*b]) for g in fb]
    return len(cb)+len(fb)-cl.rank_q(sp.Matrix.hstack(*cols))

def universal_hall(bases):
    n=bases[0][0].rows
    neighbors=[set() for _ in range(n)]
    for bs in bases:
        for b in bs:
            for i in range(n):
                for j in range(n):
                    if b[i,j]:neighbors[j].add(i)
    for mask in range(1,1<<n):
        vertices=[j for j in range(n) if mask>>j&1]
        image=set().union(*(neighbors[j] for j in vertices))
        if len(image)<len(vertices) or (len(vertices)<n and len(image)<=len(vertices)):
            return False,vertices,sorted(image)
    return True,[],[]

N=mu_net()

WITNESSES={
 1:[[1]],2:[[1]],
 3:[[1]],
 4:[[1],[-2,-2,-1,3],[1,2,3],[1,0,-3,-1]]}
EXPECTED_END={1:[1],2:[1],3:[1],4:[1,1,4,1]}
EXPECTED_KAPPA={1:[3],2:[8],3:[12],4:[16,15,16,15]}
EXPECTED_COUNT={1:1,2:1,3:1,4:4,5:17,6:55}

def verify_dimension(n):
    data=enumerate_types(n)
    if n in EXPECTED_COUNT:assert len(data['survivors'])==EXPECTED_COUNT[n]
    if n<=4:
        assert len(data['survivors'])==len(WITNESSES[n])
        for index,record in enumerate(data['survivors']):
            bases=hom_basis(record['C'],record['F'])
            assert len(bases)==record['Hom_beta']
            assert record['Hom_beta']==record['EndC_B']+record['EndF_B']-1
            co=WITNESSES[n][index]
            beta=[sum((v*b[i] for v,b in zip(co,bases)),sp.zeros(n)) for i in range(3)]
            eb=enddim_borel(beta,record['C'],record['F'])
            ordinary=enddim(beta);rk=cl.rank_q(kappa(beta))
            assert eb==1
            assert ordinary==EXPECTED_END[n][index] and rk==EXPECTED_KAPPA[n][index]
            record['open_orbit_witness']={'coefficients':co,'End_B':eb,'End_Kr':ordinary,'kappa_rank':rk}
            record['Schur_locus']='one open orbit' if ordinary==1 else 'empty by open orbit and upper semicontinuity'
    return data

result=[]
for dimension in range(1,_args.max_dim+1):
    data=verify_dimension(dimension);result.append(data)
    print(json.dumps({'n':dimension,'Ga_partition_pairs':data['Ga_partition_pairs'],
                      'necessary_interval_types':len(data['survivors']),
                      'small_dimension_open_orbits_certified':dimension<=4}),flush=True)
if _args.output:_args.output.write_text(json.dumps(result,indent=2)+'\n')
print('All requested enumeration checks passed. Further rank-locus exclusions are in the dedicated checkers.')
