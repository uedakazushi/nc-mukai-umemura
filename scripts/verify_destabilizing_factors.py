#!/usr/bin/env python3
"""Exact Borel classification of stable destabilizing endpoint rank loci.

The dimensions are (3,2) and (4,3), with MU kappa rank thresholds 7 and10.
The low-rank loci are NONEMPTY; these checks do not prove W semistable.
All case reductions are exhaustive integer tests; open-orbit witnesses and
binary minors certify entire parameter families, not only generic points.
"""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product,combinations_with_replacement
import sys,json
import sympy as sp
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[1])
args=parser.parse_args()
root=args.repo_root
sys.argv=['verify_borel_boundary.py','--repo-root',str(root)]
h={'__file__':str(root/'scripts/verify_borel_boundary.py'),'__name__':'borel_helpers'}
exec((root/'scripts/verify_borel_boundary.py').read_text().split('\nresult=[]')[0],h)
globals().update({k:h[k] for k in ['partitions','jordan_tensor','weights','connected','schur_weight','tensor_int','dual_int','hom_b','module','module_hom_basis','N','cl']})

def intervals(p,total):
    choices=[]
    for l,m in sorted(Counter(p).items(),reverse=True):
        choices.append([tuple((a,l) for a in aa) for aa in combinations_with_replacement(range(total-l+1),m)])
    for blocks in product(*choices):yield tuple(x for block in blocks for x in block)

def ga_pairs(n,m):
    ans=[]
    for cp in partitions(n):
      for fp in partitions(m):
        c,f=Counter(cp),Counter(fp)
        u=jordan_tensor(c,c);u.update(jordan_tensor(f,f));v=jordan_tensor(Counter({3:1}),jordan_tensor(c,f))
        stop=max(u.keys()|v.keys())+1
        if all(sum(x for k,x in u.items() if k>=q)-int(q==1)<=sum(x for k,x in v.items() if k>=q) for q in range(1,stop)):ans.append((cp,fp))
    return ans

def stable_hall(c,f):
    ws=list(c);n=sum(c.values());m=sum(f.values())
    for mask in range(1,1<<len(ws)):
        chosen=[ws[i] for i in range(len(ws)) if mask>>i&1]
        dc=sum(c[w] for w in chosen)
        df=sum(min(fv,sum(c[w] for w in chosen if abs(w-v)<=1)) for v,fv in f.items())
        if (dc==n and df<m) or (dc<n and n*df<=m*dc):return False
    return True

def enumerate_types(n,m):
    pairs=ga_pairs(n,m);ps={p for pair in pairs for p in pair};cache={};indexes={}
    for p in ps:
        cache[p]=[];index=defaultdict(list)
        for ii in intervals(p,n+m):
            w=weights(ii);lo=min(w);hi=max(w)
            if lo>1:continue
            record=(ii,w,lo,hi,sum(1<<x for x in w))
            cache[p].append(record);index[(lo,hi)].append(record)
        indexes[p]=index
    counts=Counter();records=[]
    for pi,(cp,fp) in enumerate(pairs):
      for ci,c,clo,chi,cm in cache[cp]:
       for flo in ([0,1] if clo==0 else [0]):
        for fhi in range(chi-1,chi+2):
         for fi,f,_,_,fm in indexes[fp].get((flo,fhi),[]):
          counts['endpoint_filtered']+=1;um=cm|fm
          if um&(um+1):continue
          cross=(cm&(fm>>1))|(fm&(cm>>1));cut=(1<<(um.bit_length()-1))-1
          if cross&cut!=cut:continue
          if not connected(c,f) or not schur_weight(c,f):continue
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
          if any(hom_b(((a,end-a+1),),u)-hom_b(((a,end-a+1),),((0,1),))>hom_b(((a,end-a+1),),v) for a in range(lo,hi+1) for end in range(a,hi+1)):continue
          counts['all_interval_Hom_tests']+=1
          records.append({'C':ci,'F':fi,'Hom_beta':hb,'EndC_B':hc,'EndF_B':hf})
    return {'dimension':[n,m],'Ga_partition_pairs':len(pairs),'counts':dict(counts),'survivors':records}

def hom_basis(ci,fi):
    cw,ce=module(ci);fw,fe=module(fi);n=len(cw);m=len(fw)
    slots=[(b,i,j) for b in range(3) for i in range(m) for j in range(n) if fw[i]-cw[j]==1-b]
    cols=[]
    for b,i,j in slots:
        bs=[sp.zeros(m,n) for _ in range(3)];bs[b][i,j]=1
        residual=[fe*bs[0]-bs[0]*ce,fe*bs[1]-bs[1]*ce-bs[0],fe*bs[2]-bs[2]*ce-2*bs[1]]
        cols.append(sp.Matrix([v for mat in residual for v in mat]))
    if not cols:return []
    result=[]
    for sol in sp.Matrix.hstack(*cols).nullspace():
        bs=[sp.zeros(m,n) for _ in range(3)]
        for v,(b,i,j) in zip(sol,slots):bs[b][i,j]=v
        result.append(bs)
    return result

def universal_hall(bases):
    m,n=bases[0][0].shape;neighbors=[set() for _ in range(n)]
    for bs in bases:
      for b in bs:
       for i in range(m):
        for j in range(n):
         if b[i,j]:neighbors[j].add(i)
    for mask in range(1,1<<n):
        v=[j for j in range(n) if mask>>j&1];im=set().union(*(neighbors[j] for j in v))
        if (len(v)==n and len(im)<m) or (len(v)<n and n*len(im)<=m*len(v)):return False,v,sorted(im)
    return True,[],[]

def beta(bs,co):return [sum((v*b[j] for v,b in zip(co,bs)),sp.zeros(*bs[0][0].shape)) for j in range(3)]
def kappa(bs):return sum((sp.kronecker_product(N[b],bs[b]) for b in range(3)),sp.zeros(4*bs[0].rows,4*bs[0].cols))
def enddim(bs):
    m,n=bs[0].shape;cols=[]
    for i in range(n*n):
        g=cl.elementary(n,n,i);cols.append(sp.Matrix([v for b in bs for v in b*g]))
    for i in range(m*m):
        g=cl.elementary(m,m,i);cols.append(sp.Matrix([v for b in bs for v in -g*b]))
    return n*n+m*m-cl.rank_q(sp.Matrix.hstack(*cols))
def enddim_borel(bs,ci,fi):
    cb=module_hom_basis(ci,ci);fb=module_hom_basis(fi,fi)
    cols=[sp.Matrix([v for b in bs for v in b*g]) for g in cb]+[sp.Matrix([v for b in bs for v in -g*b]) for g in fb]
    return len(cb)+len(fb)-cl.rank_q(sp.Matrix.hstack(*cols))

WITNESSES={
 3: {1:([1,2],1,8),2:([1,-2],1,8)},
 4: {1:([-2,-1],1,12),2:([2,-1],1,12),
     3:([-1,-2],1,12),4:([-2,3,2,1],3,12),
     5:([-3,2,1,-1,1],1,11),6:([-1,3,3],1,12)}
}
FOUR_MINOR_COLUMNS=[
 [0,1,2,4,5,6,8,9,10,12,13],
 [0,1,2,4,5,6,8,9,12,13,15],
 [0,1,2,4,5,6,8,10,12,13,14],
 [0,1,2,4,5,8,9,10,11,12,13],
 [0,1,4,5,6,7,8,9,10,12,13],
]

def petri(bs,ci,fi):
    m,n=bs[0].shape;cw,_=module(ci);fw,_=module(fi)
    kk=kappa(bs);K=sp.Matrix.hstack(*kk.nullspace())
    Q=sp.Matrix.hstack(*kk.T.nullspace()).T
    columns=defaultdict(list)
    for b in range(3):
      for i in range(m):
       for j in range(n):
        M=sp.zeros(m,n);M[i,j]=1
        columns[fw[i]-cw[j]-(1-b)].append(
            sp.Matrix(list(Q*sp.kronecker_product(N[b],M)*K)))
    gauge=Counter()
    for ww in [cw,fw]:
      for i in ww:
       for j in ww:gauge[i-j]+=1
    gauge[0]-=1
    ranks={w:cl.rank_q(sp.Matrix.hstack(*cc)) for w,cc in columns.items()}
    tangent={w:len(cc)-ranks[w]-gauge[w] for w,cc in columns.items()}
    tangent={w:d for w,d in tangent.items() if d}
    return sum(ranks.values()),dict(sorted(tangent.items()))

def check_stability_three(bs):
    # Rescale the fixed source and target basis only for the elementary proof.
    expected=[sp.Matrix([[0,0,0],[-sp.Rational(1,6),0,0]]),
      sp.Matrix([[-sp.Rational(1,2),0,0],[0,-sp.Rational(1,3),0]]),
      sp.Matrix([[0,1,0],[0,0,sp.Rational(5,3)]])]
    assert bs==expected
    assert sp.Matrix.hstack(*bs).rank()==2
    assert sp.Matrix.vstack(*bs).rank()==3
    x,y=sp.symbols('x y');rows=sp.Matrix.vstack(*(sp.Matrix([[x,y]])*b for b in bs))
    assert rows==sp.Matrix([[-y/6,0,0],[-x/2,-y/3,0],[0,x,5*y/3]])
    assert sp.factor(rows.extract([0,2],[0,2]).det())==-5*y*y/18
    assert sp.factor(rows.extract([1,2],[0,1]).det())==-x*x/2
    # For every nonzero row (x,y), the three images have rank>=2.
    # Thus no two-dimensional source maps into a target line. Together with
    # the common-kernel and surjectivity tests, this proves (3,2)-stability.

def check_stability_four(bs):
    bs=[10*b for b in bs]
    expected=[sp.Matrix([[0,0,0,0],[-1,0,0,0],[0,-1,0,0]]),
      sp.Matrix([[-3,0,0,0],[0,-2,0,0],[0,0,-1,0]]),
      sp.Matrix([[0,6,0,0],[0,0,10,0],[0,0,0,12]])]
    assert bs==expected
    assert sp.Matrix.hstack(*bs).rank()==3
    assert sp.Matrix.vstack(*bs).rank()==4
    x,y,z=sp.symbols('x y z')
    rows=sp.Matrix.vstack(*(sp.Matrix([[x,y,z]])*b for b in bs))
    assert rows==sp.Matrix([[-y,-z,0,0],[-3*x,-2*y,-z,0],[0,6*x,10*y,12*z]])
    assert rows.extract([0,2],[1,3]).det()==-12*z*z
    assert rows.extract([0,2],[0,2]).det()==-10*y*y
    assert rows.extract([1,2],[0,1]).det()==-18*x*x
    # Every target covector gives row rank>=2, excluding (3,2) subspaces.
    # A two-dimensional source mapping to a line must contain ker(beta1)=ke3.
    # Its image line is then ke2 by beta2(e3), and beta1 forces that source to
    # equal span(e2,e3), whose beta2-image is span(e1,e2), a contradiction.
    assert bs[1].nullspace()==[sp.Matrix([0,0,0,1])]
    assert bs[2][:,2:].rank()==2

def check_smooth_four():
    # A three-dimensional family in the low-rank locus. Its differential is
    # transverse to all basis changes at the unique Borel fixed point. Since
    # the Zariski tangent dimension there is three, this certifies smoothness.
    p,t,q=sp.symbols('p t q')
    family=[
      sp.Matrix([[0,0,p,sp.Rational(25,16)*q*q+15*p*t],
                 [-sp.Rational(1,10),0,0,0],[0,-sp.Rational(1,10),0,0]]),
      sp.Matrix([[-sp.Rational(3,10),0,-sp.Rational(5,4)*q,12*p],
                 [0,-sp.Rational(1,5),t,q],[0,0,-sp.Rational(1,10),0]]),
      sp.Matrix([[0,sp.Rational(3,5),-3*t,-3*q],
                 [0,0,1,0],[0,0,0,sp.Rational(6,5)]])]
    kk=kappa(family);rr=list(range(10));cc=[0,1,2,4,5,6,8,9,10,12]
    other_c=[i for i in range(16) if i not in cc]
    A=kk.extract(rr,cc);B=kk.extract(rr,other_c)
    C=kk.extract([10,11],cc);D=kk.extract([10,11],other_c)
    assert sp.factor(A.det(method='domain-ge'))==-sp.Rational(81,25000000)
    assert all(sp.expand(z)==0 for z in D-C*A.inv()*B)
    # Stability holds for every parameter. beta2 is surjective with kernel ke0.
    # A two-dimensional source going to a line would contain e0, and beta1(e0)
    # forces that line to be ke0; beta2 then forces the source to span(e0,e1),
    # whose beta1 image has dimension2. A source of dimension3 going to a
    # plane would make the three rows below span dimension<=1, which the fixed
    # triangular entries exclude in the cases x!=0, x=0,y!=0, x=y=0,z!=0.
    assert family[2][:,0]==sp.zeros(3,1)
    assert family[2][:,1:].det()==sp.Rational(18,25)
    assert family[1][:,0]==sp.Matrix([-sp.Rational(3,10),0,0])
    assert family[1][:2,:2].det()==sp.Rational(3,50)
    x,y,z=sp.symbols('x y z');row=sp.Matrix([[x,y,z]])
    rows=sp.Matrix.vstack(*(row*b for b in family))
    assert rows[2,0]==0 and rows[2,1]==3*x/5 and rows[1,0]==-3*x/10
    assert rows[0,0]==-y/10 and rows[2,2].subs(x,0)==y
    assert rows[0,1]==-z/10 and rows[2,3].subs({x:0,y:0})==6*z/5
    origin={p:0,t:0,q:0};bs=[b.subs(origin) for b in family]
    gauge=[]
    for i in range(16):
        g=cl.elementary(4,4,i)
        gauge.append(sp.Matrix([v for b in bs for v in b*g]))
    for i in range(9):
        g=cl.elementary(3,3,i)
        gauge.append(sp.Matrix([v for b in bs for v in -g*b]))
    orbit=sp.Matrix.hstack(*gauge)
    tangent=sp.Matrix.hstack(*(sp.Matrix([v.diff(a).subs(origin) for b in family for v in b])
                              for a in [p,t,q]))
    assert cl.rank_q(orbit)==24 and cl.rank_q(orbit.row_join(tangent))==27
    return {'family_dimension':3,'constant_pivot_minor':'-81/25000000',
            'all_parameters_stable':True,'quotient_differential_rank':3,
            'unique_Borel_fixed_point_smooth':True}

def verify(n):
    data=enumerate_types(n,n-1);records=data['survivors']
    assert len(records)=={3:3,4:7}[n]
    table=[]
    for i,r in enumerate(records):
        bases=hom_basis(r['C'],r['F']);assert len(bases)==r['Hom_beta']
        assert universal_hall(bases)[0]
        if i:
            co,ed,rk=WITNESSES[n][i]
            assert r['Hom_beta']==r['EndC_B']+r['EndF_B']-1
            b=beta(bases,co)
            assert enddim_borel(b,r['C'],r['F'])==1
            assert enddim(b)==ed and cl.rank_q(kappa(b))==rk
            assert ed>1 or rk>{3:7,4:10}[n]
            table.append({'index':i,'C':r['C'],'F':r['F'],'h':r['Hom_beta'],
                'End':ed,'rank':rk,'coefficients':co})
    r=records[0]
    assert r['C']==((0,n),) and r['F']==((0,n-1),)
    bases=hom_basis(r['C'],r['F']);u,v=sp.symbols('u v')
    b=beta(bases,[u,v]);kk=kappa(b)
    if n==3:
        minor=sp.factor(kk[:,[0,1,3,4,6,7,9,10]].det(method='domain-ge'))
        assert minor==-u**4*(u-v)*(5*u-3*v)**2*(15*u-7*v)/1024
        for q in [sp.S.One,sp.Rational(15,7)]:
            assert cl.rank_q(kk.subs({u:1,v:q}))==8
        # u=0 has a zero target row, so is not stable.
        assert all(x[0,:].subs(u,0)==sp.zeros(1,3) for x in b)
        special=beta(bases,[sp.S.One,sp.Rational(5,3)])
        check_stability_three(special)
    else:
        minor_polynomials=[sp.factor(kk.extract(list(range(11)),cc).det(method='domain-ge'))
                           for cc in FOUR_MINOR_COLUMNS]
        g=sp.S.Zero
        for f in minor_polynomials:g=sp.gcd(g,f)
        ratio=sp.cancel(g/((3*u-v)**4*(6*u-5*v)))
        assert ratio.is_number and ratio!=0
        # v=3u has a zero target row; the only stable low-rank ratio is6/5.
        assert all(x[0,:].subs(v,3*u)==sp.zeros(1,4) for x in b)
        special=beta(bases,[sp.S.One,sp.Rational(6,5)])
        check_stability_four(special)
    assert enddim(special)==1
    assert cl.rank_q(kappa(special))=={3:7,4:10}[n]
    pr,wt=petri(special,r['C'],r['F'])
    assert pr=={3:4,4:9}[n]
    assert wt=={i:1 for i in range(-(n-1),0)}
    return {'dimension':[n,n-1],'necessary_interval_types':len(records),
      'open_orbit_exclusions':table,'unique_Borel_fixed_low_rank_point':True,
      'kappa_rank':cl.rank_q(kappa(special)),'Petri_rank':pr,
      'rank_locus_tangent_weights':wt,'rank_locus_tangent_dimension':sum(wt.values())}

if __name__=='__main__':
    for n in [3,4]:print(json.dumps(verify(n)),flush=True)
    print(json.dumps({'D4_smoothness_certificate':check_smooth_four()}),flush=True)
    print('Exact endpoint classification passed. The endpoint rank loci are nonempty; W semistability remains a separate problem.')

