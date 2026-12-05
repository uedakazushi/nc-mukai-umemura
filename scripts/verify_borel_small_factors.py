#!/usr/bin/env python3
"""Exact exclusion of dimension-five/six stable MU boundary factors.

Uses the exhaustive interval enumeration and linear maps from
verify_borel_boundary.py. All low-rank family arguments are polynomial identities;
no exclusion is inferred from generic ranks of kappa.
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
import argparse,contextlib,io,json,runpy,sys
import sympy as sp

p=argparse.ArgumentParser()
p.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[1])
p.add_argument('--candidate-input',type=Path,help='Optional existing full enumeration output; omit to enumerate afresh.')
a=p.parse_args()
old_argv=sys.argv[:]
sys.argv=['verify_borel_boundary.py','--repo-root',str(a.repo_root),'--max-dim','1']
with contextlib.redirect_stdout(io.StringIO()):
 h=runpy.run_path(str(a.repo_root/'scripts/verify_borel_boundary.py'))
sys.argv=old_argv

OPEN={
 (5,0):([2],1,20),
 (5,9):([3,-2,2,-1,2,-1,-3],3,19),
 (5,12):([-1,2,-3,-1,3,3,-2],3,19),
 (5,14):([1,2,2,1,2,-1,2],2,18),
 (6,0):([3],1,24),
 (6,10):([1,-1,-3,-1,-1,-1],1,23),
 (6,19):([-1,1,3,2,-1,2],1,23),
 (6,32):([2,1,-3,-1,-1,-2,3,1],1,23),
 (6,41):([-2,2,-1,2,-1,1,2,-3],1,23),
 (6,45):([1,1,-1,3,-3,-1,3,-2],1,22),
 (6,48):([-1,3,-1,2,-3,-1,-2,-1],1,22),
}
END_OBSTRUCTIONS={(5,4),(5,8),(5,13),(6,22)}
SIX_FAMILIES={4:0,5:0,6:4,9:0,11:3,18:0,20:4}

# Fixed normalized interval pairs also certify that indices refer to the intended
# types in the deterministic exhaustive enumeration.
SPECIAL_TYPES={
 (5,1):(((0,4),(2,1)),((0,4),(1,1))),
 (5,4):(((0,3),(1,2)),((0,3),(0,2))),
 (5,8):(((0,3),(1,2)),((0,3),(0,1),(1,1))),
 (5,13):(((0,3),(1,1),(2,1)),((0,3),(0,2))),
 (6,22):(((0,4),(2,1),(2,1)),((0,4),(1,1),(1,1))),
 (6,4):(((0,4),(1,2)),((0,4),(0,2))),
 (6,5):(((0,4),(1,2)),((0,4),(1,2))),
 (6,6):(((0,4),(2,2)),((0,4),(1,2))),
 (6,9):(((0,4),(1,2)),((0,4),(0,1),(1,1))),
 (6,11):(((0,4),(2,2)),((0,4),(1,1),(2,1))),
 (6,18):(((0,4),(1,1),(2,1)),((0,4),(0,2))),
 (6,20):(((0,4),(2,1),(3,1)),((0,4),(1,2))),
}

def beta_of(bases,coeff,n):
 return [sum((t*b[i] for t,b in zip(coeff,bases)),sp.zeros(n)) for i in range(3)]

def zero(matrix):return all(sp.expand(x)==0 for x in matrix)

def verify_polynomial_end(n,t,beta):
 c=sp.zeros(n);f=sp.zeros(n)
 if n==5:
  x=t[0]*t[3]-t[1]*t[4];y=t[1]*t[6]-t[2]*t[5]
  c[2,3]=t[2]*x;c[4,3]=-t[1]*x
  f[4,0]=-t[3]*y;f[4,3]=t[1]*y
 else:
  x=t[3]*t[7]-t[4]*t[6];y=t[3]*t[8]-t[5]*t[6]
  c[4,4]=t[1]*x;c[4,5]=t[1]*y
  c[5,4]=-t[0]*x;c[5,5]=-t[0]*y
  u=t[0]*t[5]-t[1]*t[4];v=t[0]*t[8]-t[1]*t[7]
  f[4,4]=t[6]*u;f[4,5]=-t[3]*u
  f[5,4]=t[6]*v;f[5,5]=-t[3]*v
 assert all(zero(b*c-f*b) for b in beta)
 assert c[0,0]==0 and not zero(c)
 # Non-scalar generically, hence End dimension>=2 on the entire affine family
 # by upper semicontinuity. We do not require this particular End to be nonzero
 # at every specialization.

def forced_four_block(beta,t,n):
 assert all(zero(b[:4,:4].subs(t[1],0)) for b in beta)
 # t1=0 sends the source I4 into the complementary target of dimension<=2.
 # Stability therefore forces t1!=0.
 beta=[b.subs(t[1],1) for b in beta]
 k=h['kappa'](beta)
 ii=[n*x+j for x in range(4) for j in range(4)]
 A=k.extract(ii,ii)
 assert not any(x.free_symbols for x in A)
 assert A.det()!=0
 return beta,k,ii

def family_six(index,t,beta):
 cp=SIX_FAMILIES[index]
 b,k,ii=forced_four_block(beta,t,6)
 if cp==0:
  # If t0=0 the complementary two-dimensional source maps into its
  # two-dimensional complementary target, contradicting stability.
  assert all(zero(x[:4,4:].subs(t[cp],0)) for x in b)
 else:
  # If this coefficient is zero, I4 maps into the target I4.
  assert all(zero(x[4:,:4].subs(t[cp],0)) for x in b)
 # A scalar change on the complementary source or target sets this coefficient
 # to1 while preserving the normalized internal I4 coefficient.
 b=[x.subs(t[cp],1) for x in b];k=h['kappa'](b)
 jj=[6*x+j for x in range(4) for j in [4,5]]
 S=(k.extract(jj,jj)-k.extract(jj,ii)*k.extract(ii,ii).inv()*k.extract(ii,jj)).applyfunc(sp.expand)
 if index==4:L=[t[2]-t[5],t[3]-3*t[5],t[4]-sp.Rational(4,3)*t[5]];sub={t[2]:t[5],t[3]:3*t[5],t[4]:sp.Rational(4,3)*t[5]}
 elif index==5:L=[t[2],t[3]];sub={t[2]:0,t[3]:0}
 elif index==6:L=[t[0]-sp.Rational(4,3)*t[5],t[2]-t[5],t[3]-t[5]/3];sub={t[0]:sp.Rational(4,3)*t[5],t[2]:t[5],t[3]:t[5]/3}
 elif index==9:L=[t[2]-t[3]/3,t[4],t[5]];sub={t[2]:t[3]/3,t[4]:0,t[5]:0}
 elif index==11:L=[t[0]-sp.Rational(15,14)*t[2]-sp.Rational(11,42)*t[4],t[5]];sub={t[0]:sp.Rational(15,14)*t[2]+sp.Rational(11,42)*t[4],t[5]:0}
 elif index==18:L=[t[2]-sp.Rational(14,15)*t[4]+sp.Rational(11,45)*t[5],t[3]];sub={t[2]:sp.Rational(14,15)*t[4]-sp.Rational(11,45)*t[5],t[3]:0}
 else:L=[t[0],t[2]-t[5],t[3]];sub={t[0]:0,t[2]:t[5],t[3]:0}
 variables=[x for x in t if x!=t[1] and x!=t[cp]]
 Lmat=sp.Matrix([[sp.Poly(f,*variables).coeff_monomial(v) for v in variables] for f in L])
 assert Lmat.rank()==len(L)
 assert zero(S.subs(sub))
 # All entries are linear and belong to span L, checked via the substitution.
 assert all(sp.Poly(x,*variables).total_degree()<=1 for x in S)
 products=[sp.expand(x*y) for i,x in enumerate(L) for y in L[i:]]
 monomials=[x*y for i,x in enumerate(variables) for y in variables[i:]]
 vec=lambda x: [sp.Poly(sp.expand(x),*variables).coeff_monomial(m) for m in monomials]
 product_rows=sp.Matrix([vec(x) for x in products])
 assert product_rows.rank()==len(products)
 minor_rows=[]
 for rr in combinations(range(8),2):
  for cc in combinations(range(8),2):
   d=sp.expand(S[rr[0],cc[0]]*S[rr[1],cc[1]]-S[rr[0],cc[1]]*S[rr[1],cc[0]])
   if d:minor_rows.append(vec(d))
 M=sp.Matrix(minor_rows)
 assert M.rank()==len(products)
 assert M.col_join(product_rows).rank()==len(products)
 # Thus I_2(S)=(L)^2. RankS<=1 forces L=0 over C and hence S=0.
 reduced=[x.subs(sub).applyfunc(sp.expand) for x in b]
 if index==4:
  for v in [sp.Matrix([-t[5],0,0,0,1,0]),sp.Matrix([0,-t[5],0,0,0,1])]:
   assert all(zero(v.T*x) for x in reduced)
 elif index==6:
  for v in [sp.Matrix([0,0,-t[5],0,1,0]),sp.Matrix([0,0,0,-t[5],0,1])]:
   assert all(zero(x*v) for x in reduced)
 elif index in [5,9,11]:assert all(zero(x[5,:]) for x in reduced)
 elif index in [18,20]:assert all(zero(x[:,4]) for x in reduced)
 else:raise AssertionError(index)
 return {'linear_forms':[str(x) for x in L],'quadratic_minor_span_dimension':len(products)}

def check(n,records):
 assert len(records)=={5:17,6:55}[n]
 count=Counter();rank_cases=[]
 for index,rec in enumerate(records):
  key=n,index
  if key in SPECIAL_TYPES:
   pair=tuple(tuple(tuple(z) for z in rec[k]) for k in ['C','F'])
   assert pair==SPECIAL_TYPES[key]
  bases=h['hom_basis'](rec['C'],rec['F']);assert len(bases)==rec['Hom_beta']
  hall,J,im=h['universal_hall'](bases)
  if not hall:
   assert len(im)<len(J) or (len(J)<n and len(im)<=len(J))
   count['universal_unstable_support']+=1;continue
  if key in OPEN:
   co,expected_end,expected_rank=OPEN[key]
   assert rec['Hom_beta']==rec['EndC_B']+rec['EndF_B']-1
   b=beta_of(bases,co,n)
   assert h['enddim_borel'](b,rec['C'],rec['F'])==1
   assert h['enddim'](b)==expected_end
   assert h['cl'].rank_q(h['kappa'](b))==expected_rank
   count['open_orbit_non_Schur' if expected_end>1 else 'open_orbit_high_rank']+=1
   if expected_end==1:assert expected_rank>{5:14,6:17}[n]
   continue
  t=sp.symbols('t0:'+str(len(bases)));beta=beta_of(bases,t,n)
  if key in END_OBSTRUCTIONS:
   verify_polynomial_end(n,t,beta);count['polynomial_non_scalar_End']+=1;continue
  if key==(5,1):
   forced_four_block(beta,t,n);count['forced_invertible_four_block']+=1;continue
  if n==6 and index in SIX_FAMILIES:
   certificate=family_six(index,t,beta);count['Schur_complement_exclusion']+=1
   rank_cases.append({'index':index,**certificate});continue
  raise AssertionError(('unhandled',key,rec))
 assert dict(count)==({
  'open_orbit_high_rank':1,'forced_invertible_four_block':1,
  'universal_unstable_support':9,'polynomial_non_scalar_End':3,
  'open_orbit_non_Schur':3} if n==5 else {
  'open_orbit_high_rank':7,'universal_unstable_support':40,
  'Schur_complement_exclusion':7,'polynomial_non_scalar_End':1})
 print(json.dumps({'n':n,'cases':dict(count),'stable_kappa_rank_lower_bound':{5:16,6:18}[n],'Schur_complement_certificates':rank_cases}),flush=True)

if a.candidate_input:
 data=json.loads(a.candidate_input.read_text())
 lookup={r['n']:r['survivors'] for r in data}
else:lookup={n:h['enumerate_types'](n)['survivors'] for n in [5,6]}
for n in [5,6]:check(n,lookup[n])
print('All exact dimension-five/six stable boundary exclusions passed.')
