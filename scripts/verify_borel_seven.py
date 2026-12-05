#!/usr/bin/env python3
"""Exact universal classification of Borel fixed stable MU rank-locus points.

The canonical MU point is the only Borel fixed stable point. This alone does
not assert that the entire projective fiber consists of one point.
"""
from pathlib import Path
import argparse,json,sys
p=argparse.ArgumentParser()
p.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[1])
p.add_argument('--certificate',type=Path)
p.add_argument('--enumeration',type=Path,help='optional previously generated full enumeration')
a=p.parse_args();root=a.repo_root
certpath=a.certificate or root/'certificates/borel_seven.json'
cert=json.loads(certpath.read_text())
sys.argv=['verify_borel_boundary.py','--repo-root',str(root)]
h={'__file__':str(root/'scripts/verify_borel_boundary.py'),'__name__':'borel_helpers'}
exec((root/'scripts/verify_borel_boundary.py').read_text().split('\nresult=[]')[0],h)
sp=h['sp'];cl=h['cl'];rank=cl.rank_q
if a.enumeration:
 data=json.loads(a.enumeration.read_text());data=data[-1] if isinstance(data,list) else data
 assert data['n']==7
else:data=h['enumerate_types'](7)
records=data['survivors'];assert len(records)==373
key=lambda r:(tuple(map(tuple,r['C'])),tuple(map(tuple,r['F'])))
lookup={key(r):i for i,r in enumerate(records)}

def dual_index(r):
 c=[(-x-l+1,l) for x,l in r['F']];f=[(-x-l+1,l) for x,l in r['C']]
 shift=-min(x for x,l in c+f)
 c=sorted([(x+shift,l) for x,l in c],key=lambda z:(-z[1],z[0]))
 f=sorted([(x+shift,l) for x,l in f],key=lambda z:(-z[1],z[0]))
 return lookup[(tuple(c),tuple(f))]

basis={};surv=set()
for i,r in enumerate(records):
 bs=h['hom_basis'](r['C'],r['F']);assert len(bs)==r['Hom_beta'];basis[i]=bs
 if h['universal_hall'](bs)[0] and h['universal_hall']([[b.T for b in z] for z in bs])[0]:surv.add(i)
assert len(surv)==59

def beta(i,co):
 return [sum((t*b[j] for t,b in zip(co,basis[i])),sp.zeros(7)) for j in range(3)]

def generic(i):
 ts=sp.symbols('t0:'+str(len(basis[i])))
 return ts,beta(i,ts)

open_excluded=set()
for w in cert['open_orbits']:
 i=w['index'];r=records[i];assert key(w)==key(r)
 assert r['Hom_beta']==r['EndC_B']+r['EndF_B']-1
 bs=beta(i,w['witness']['coefficients'])
 assert h['enddim_borel'](bs,r['C'],r['F'])==1
 ed=h['enddim'](bs);kr=rank(h['kappa'](bs))
 assert ed==w['witness']['End_Kr'] and kr==w['witness']['kappa_rank']
 if i==0:assert ed==1 and kr==20
 else:
  assert ed>1 or kr>20
  open_excluded.add(i)
assert len(open_excluded)==13 and open_excluded<=surv

end_excluded=set()
for c in cert['non_schur_polynomial_end']:
 i=c['index'];assert key(c)==key(records[i]);ts,bs=generic(i)
 g=[sp.zeros(7),sp.zeros(7)]
 cw,_=h['module'](records[i]['C']);fw,_=h['module'](records[i]['F'])
 for (side,row,col),expr in zip(c['slots'],c['kernel']):
  ww=cw if side==0 else fw
  assert ww[row]-ww[col]==c['weight'] and c['weight']>0
  g[side][row,col]=sp.sympify(expr,locals={str(t):t for t in ts})
 assert any(z!=0 for m in g for z in m)
 assert all(sp.expand(z)==0 for b in bs for z in b*g[0]-g[1]*b)
 end_excluded|={i,dual_index(records[i])}
assert len(end_excluded)==29 and end_excluded<=surv
assert not end_excluded&open_excluded

long_excluded={5,11,22}
for i in long_excluded:
 ts,bs=generic(i)
 assert all(b[:5,:5].subs(ts[1],0)==sp.zeros(5) for b in bs)
 assert all(b[:5,5:].subs(ts[0],0)==sp.zeros(5,2) for b in bs)
 norm=[b.subs({ts[0]:1,ts[1]:1}) for b in bs]
 kk=h['kappa'](norm)
 first=[7*u+j for u in range(4) for j in range(5)]
 rest=[7*u+j for u in range(4) for j in range(5,7)]
 A=kk.extract(first,first);B=kk.extract(first,rest);C=kk.extract(rest,first);D=kk.extract(rest,rest)
 assert A.det()==sp.Rational(729,8589934592)
 S=(D-C*A.inv()*B).applyfunc(sp.expand)
 vars=list(ts[2:]);coef=sp.Matrix([[z.coeff(t) for t in vars] for z in S])
 assert list(coef*sp.Matrix(vars))==list(S) and rank(coef)==3
 assert all(b[5:,:].subs({t:0 for t in vars})==sp.zeros(2,7) for b in norm)

triangular_excluded={211,216}
for i,(first_co,last_co) in {211:(1,6),216:(0,5)}.items():
 ts,bs=generic(i);u,v=ts[first_co],ts[last_co]
 assert all(b[3:6,:3]==sp.zeros(3) for b in bs)
 assert all(b[:6,:3].subs(u,0)==sp.zeros(6,3) for b in bs)
 assert all(b[3:6,:6].subs(v,0)==sp.zeros(3,6) for b in bs)
 bfirst=[b[:3,:3] for b in bs];blast=[b[3:6,3:6] for b in bs]
 assert all(b==u*b.subs(u,1) for b in bfirst)
 assert all(b==v*b.subs(v,1) for b in blast)
 assert rank(h['kappa']([b.subs(u,1) for b in bfirst]))==12
 assert rank(h['kappa']([b.subs(v,1) for b in blast]))==12

remaining=surv-open_excluded-end_excluded-long_excluded-triangular_excluded-{0}
assert remaining==set(cert['remaining_indices']) and len(remaining)==11
for r in cert['remaining_families']:
 i=r['index'];assert key(r)==key(records[i])
 d=records[i]['Hom_beta']-records[i]['EndC_B']-records[i]['EndF_B']+1
 assert d==r['h_excess'] and d in [1,2]
 bs=beta(i,r['witness']['coefficients'])
 assert h['enddim'](bs)==1
 assert rank(h['kappa'](bs))==r['witness']['kappa_rank']>20

# A gcd-one collection of five-minors gives codimension at least two on
# the slice where the forced nonzero I4 coefficient is normalized to one.
schur={}
for item in cert['rank_minor_certificates']:
 i=item['index'];ts,raw=generic(i)
 tt=next(t for t in ts if str(t)==item['internal_coefficient'])
 assert all(b[:4,:4].subs(tt,0)==sp.zeros(4) for b in raw)
 norm=[b.subs(tt,1) for b in raw];kk=h['kappa'](norm)
 first=[7*u+j for u in range(4) for j in range(4)]
 rest=[7*u+j for u in range(4) for j in range(4,7)]
 A=kk.extract(first,first);B=kk.extract(first,rest);C=kk.extract(rest,first);D=kk.extract(rest,rest)
 assert not A.free_symbols and A.det()!=0
 S=(D-C*A.inv()*B).applyfunc(sp.factor);schur[i]=S
 common=0
 for minor in item['minors']:
  assert len(minor['rows'])==len(minor['columns'])==5
  assert len(set(minor['rows']))==len(set(minor['columns']))==5
  assert all(0<=z<12 for z in minor['rows']+minor['columns'])
  pol=sp.factor(S.extract(minor['rows'],minor['columns']).det(method='domain-ge'))
  assert pol!=0
  common=sp.gcd(common,pol)
 assert common.is_number and common!=0
# The two dual excess-two types 46 and 70 are universally excluded by
# explicit Borel gauge normal forms and nonzero constant five-minors.
ts,raw=generic(46);t0,t1,t2,t3,t4,t5,t6,t7=ts
bs=[b.subs(t1,1) for b in raw]
M=sp.zeros(7);P=sp.zeros(7)
for row,col in [(1,4),(2,5),(3,6)]:M[row,col]=1
P[6,4]=1
cw,ce=h['module'](records[46]['C']);fw,fe=h['module'](records[46]['F'])
assert M*M==sp.zeros(7) and P*P==sp.zeros(7)
assert M*ce==ce*M and P*fe==fe*P
assert M*sp.diag(*cw)==sp.diag(*cw)*M
assert P*sp.diag(*fw)==sp.diag(*fw)*P
u,v=sp.symbols('u v')
source_change={t0:t0+4*u/3,t2:t2+u,t3:t3+u*t4/3,t5:t5+u*t4,t7:t7+u*t6}
target_change={t6:t6+v*t4/3,t7:t7+v*t3}
assert all(sp.expand(z)==0 for b in bs for z in b*(sp.eye(7)+u*M)-b.subs(source_change,simultaneous=True))
assert all(sp.expand(z)==0 for b in bs for z in (sp.eye(7)+v*P)*b-b.subs(target_change,simultaneous=True))
# Forced nonzero coefficients, using stability or surjectivity.
assert all(b[:4,4:].subs({t0:0,t2:0})==sp.zeros(4,3) for b in bs)
assert all(b[4:,:4].subs({t4:0,t6:0})==sp.zeros(3,4) for b in bs)
assert all(b[4,:].subs({t4:0,t3:0})==sp.zeros(1,7) for b in bs)
assert all(b[6,:].subs({t6:0,t7:0})==sp.zeros(1,7) for b in bs)
S=schur[46]
# t4 != 0: t2=0,t0=t4=t7=1,t6=0 is a normal form for every stable point.
normal={t0:1,t2:0,t4:1,t6:0,t7:1}
minor=S.subs(normal).extract([0,2,3,5,11],[0,4,3,7,9]).det(method='domain-ge')
assert sp.factor(minor)==-sp.Rational(675,484)
# t4=0: stability forces t6 != 0 and surjectivity forces t3 != 0.
minor=S.subs({t0:1,t2:0,t4:0}).extract([0,2,3,6,9],[0,4,7,9,10]).det(method='domain-ge')
assert sp.factor(minor)==sp.Rational(45,22)*t3**4*t6
# Duality exchanges 46 and 70, preserves stability, and preserves kappa rank.
assert dual_index(records[46])==70
symmetrizer=sp.Matrix([[0,0,0,-1],[0,0,2,0],[0,-1,0,0],[1,0,0,0]])
assert symmetrizer.det()==2
assert all(n*symmetrizer==(n*symmetrizer).T for n in h['N'])
two_dual_excluded={46,70}
assert two_dual_excluded==set(cert['two_dual_type_exclusions'])
# The last excess-two type 86 is excluded on all stable points.
ts,raw=generic(86);t0,t1,t2,t3,t4,t5,t6,t7,t8=ts
bs=[b.subs(t2,1) for b in raw]
# If t0=0 (resp. t5=0), stability (resp. dual stability) forces t3 != 0.
assert all(b[:6,4:6].subs({t0:0,t3:0})==sp.zeros(6,2) for b in bs)
assert all(b[4:6,:6].subs({t5:0,t3:0})==sp.zeros(2,6) for b in bs)
# The I4 + I2 principal block of kappa is triangular with invertible diagonal.
assert all(b[:4,4:6].subs(t0,0)==sp.zeros(4,2) for b in bs)
assert all(b[4:6,:4].subs(t5,0)==sp.zeros(2,4) for b in bs)
assert rank(h['kappa']([b[:4,:4] for b in bs]))==16
inner=[b[4:6,4:6] for b in bs]
assert all(b==t3*b.subs(t3,1) for b in inner)
assert rank(h['kappa']([b.subs(t3,1) for b in inner]))==8
# On t0*t5 != 0, Borel unipotents set t1=t6=0.
M=sp.zeros(7);M[5,6]=1;P=sp.zeros(7);P[6,4]=1
cw,ce=h['module'](records[86]['C']);fw,fe=h['module'](records[86]['F'])
assert M*M==sp.zeros(7) and P*P==sp.zeros(7)
assert M*ce==ce*M and P*fe==fe*P
assert M*sp.diag(*cw)==sp.diag(*cw)*M
assert P*sp.diag(*fw)==sp.diag(*fw)*P
source_change={t1:t1+u*t0,t4:t4+u*t3,t8:t8+u*t7}
target_change={t6:t6+v*t5/3,t7:t7+v*t3,t8:t8+v*t4}
assert all(sp.expand(z)==0 for b in bs for z in b*(sp.eye(7)+u*M)-b.subs(source_change,simultaneous=True))
assert all(sp.expand(z)==0 for b in bs for z in (sp.eye(7)+v*P)*b-b.subs(target_change,simultaneous=True))
# Stability forces t4 != 0 and dual stability t7 != 0 in this gauge.
assert all(b[:6,6].subs({t1:0,t4:0})==sp.zeros(6,1) for b in bs)
assert all(b[6,:6].subs({t6:0,t7:0})==sp.zeros(1,6) for b in bs)
# Block scalings normalize the five nonzero tree coefficients to one.
normal={t0:1,t1:0,t4:1,t5:1,t6:0,t7:1}
minor=schur[86].subs(normal).extract([0,2,3,5,11],[0,4,3,7,9]).det(method='domain-ge')
assert sp.factor(minor)==-sp.Rational(675,484)
assert cert['last_type_exclusion']==86
final_possible={i for i in remaining if records[i]['Hom_beta']-records[i]['EndC_B']-records[i]['EndF_B']+1==2}-two_dual_excluded-{86}
assert final_possible==set(cert['final_possible_indices'])==set()
print(json.dumps({'necessary_interval_types':373,'after_universal_Hall':59,
 'open_orbit_exclusions':13,'polynomial_End_exclusions_with_duality':29,
 'length_five_exclusions':3,'two_length_three_exclusions':2,
 'eleven_intermediate_families':sorted(remaining),
 'five_minor_gcd_one_certificates':len(cert['rank_minor_certificates']),
 'dimension_one_family_exclusions':8,'two_dual_type_exclusions':2,
 'last_type_exclusion':86,'canonical_MU':1,
 'final_possible_families':sorted(final_possible),
 'full_enumeration_recomputed':a.enumeration is None},indent=2))
print('All exact identities passed. The canonical MU point is the only Borel fixed stable point with kappa rank at most 20. This does not alone classify the entire projective fiber.')
