#!/usr/bin/env python3
"""Exact first inverse-Serre obstruction for a four-vertex Faenzi thread.

The complex computes Ext^q_Lambda(DLambda,
Lambda), split into its sixteen pairs of indecomposable summands.
Vanishing for q < 3 is the FIRST 3RI test, not a sufficient all-iterate test.
Ranks are exact over Q. For the known AS models, finite-field ranks attain
the characteristic-zero upper bounds supplied by d^2=0 and previously
certified ranks; this proves exactness in the first three positions.
"""
import argparse
import importlib.util
import json
from collections import defaultdict
from pathlib import Path
import sympy as sp

G = [[1,4,8,8],[0,1,3,7],[0,0,1,7],[0,0,0,1]]


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Thread:
    def __init__(self, cl, first_product, second_product):
        self.cl = cl
        ab, bc = first_product, second_product
        r, s = cl.kernel(ab), cl.kernel(bc)
        self.k = {(i,0):sp.ones(1,1) for i in range(4)}
        self.k.update({(i,1):sp.eye(G[i][i+1]) for i in range(3)})
        self.k[0,2], self.k[1,2] = r, s
        self.k[0,3] = cl.kernel(sp.Matrix.vstack(
            sp.kronecker_product(ab,sp.eye(7)),
            sp.kronecker_product(sp.eye(4),bc)))
        assert self.k[0,3].cols == 8
        relations3 = sp.Matrix.hstack(sp.kronecker_product(r,sp.eye(7)),
                                      sp.kronecker_product(sp.eye(4),s))
        q = cl.kernel(relations3.T).T
        assert q.shape == (8,84)
        self.products = {(0,1,2):ab,(1,2,3):bc,
            (0,1,3):q*sp.kronecker_product(sp.eye(4),cl.right_inverse(bc)),
            (0,2,3):q*sp.kronecker_product(cl.right_inverse(ab),sp.eye(7))}
        assert (self.products[0,1,3]*sp.kronecker_product(sp.eye(4),bc)
                ==self.products[0,2,3]*sp.kronecker_product(ab,sp.eye(7)))
        self.splits = {}
        for n in range(1,4):
            for i in range(4-n):
                j=i+n
                if n==1:
                    left=right=self.k[i,n]
                else:
                    left=sp.kronecker_product(sp.eye(G[i][i+1]),
                          cl.left_inverse(self.k[i+1,n-1]))*self.k[i,n]
                    right=sp.kronecker_product(cl.left_inverse(self.k[i,n-1]),
                           sp.eye(G[j-1][j]))*self.k[i,n]
                    assert (sp.kronecker_product(sp.eye(G[i][i+1]),
                            self.k[i+1,n-1])*left==self.k[i,n])
                    assert (sp.kronecker_product(self.k[i,n-1],
                            sp.eye(G[j-1][j]))*right==self.k[i,n])
                self.splits[i,n]=(left,right)

    def product(self,i,j,k):
        if i==j or j==k:
            return sp.eye(G[i][k])
        return self.products[i,j,k]

    def complex(self, source, target, acyclic_certificate=None):
        # Source injective I_s=D(Lambda e_s); target projective P_t=e_t Lambda.
        bases=[]
        lookup=[]
        for n in range(4):
            basis=[(i,m,k,o) for i in range(4-n)
                   for m in range(G[i][source])
                   for k in range(self.k[i,n].cols)
                   for o in range(G[target][i+n])]
            bases.append(basis)
            lookup.append({x:j for j,x in enumerate(basis)})
        differentials=[]
        for n in range(3):
            entries=defaultdict(lambda:sp.S.Zero)
            for row,(i,m,k,o) in enumerate(bases[n+1]):
                j=i+n+1
                left,right=self.splits[i,n+1]
                if i+1<=source:
                    action=self.product(i,i+1,source)
                    taildim=self.k[i+1,n].cols
                    for x in range(G[i][i+1]):
                        for kt in range(taildim):
                            z=left[x*taildim+kt,k]
                            if not z: continue
                            for m2 in range(G[i+1][source]):
                                c=action[m,x*G[i+1][source]+m2]
                                if c:
                                    col=lookup[n][i+1,m2,kt,o]
                                    entries[row,col]+=z*c
                if target<=j-1:
                    action=self.product(target,j-1,j)
                    for kh in range(self.k[i,n].cols):
                        for x in range(G[j-1][j]):
                            z=right[kh*G[j-1][j]+x,k]
                            if not z: continue
                            for o2 in range(G[target][j-1]):
                                c=action[o,o2*G[j-1][j]+x]
                                if c:
                                    col=lookup[n][i,m,kh,o2]
                                    entries[row,col]+=(-1)**(n+1)*z*c
            d=sp.SparseMatrix(len(bases[n+1]),len(bases[n]),dict(entries))
            differentials.append(d)
        for n in range(2):
            assert self.cl.product_is_zero(differentials[n+1],differentials[n])
        dims=list(map(len,bases))
        if acyclic_certificate is None:
            ranks=[len(self.cl.domain(d).rref(method='CD')[1]) for d in differentials]
        else:
            ranks=[self.cl.rank_mod(acyclic_certificate,d) if d.rows and d.cols else 0
                   for d in differentials]
        ext=[dims[q]-(ranks[q-1] if q else 0)-(ranks[q] if q<3 else 0)
             for q in range(4)]
        if acyclic_certificate is not None:
            assert ext[:3]==[0,0,0]
            # rank(d0)=dim(C0), then rank(d1)<=dim(C1)-rank(d0), etc.
            # The modular lower bounds attain all these rational upper bounds.
        return {'I':source,'P':target,'cochain_dimensions':dims,
                'differential_ranks_Q':ranks,'Ext_dimensions_Q':ext}


def check(thread,name,acyclic_certificate=None):
    rows=[thread.complex(s,t,acyclic_certificate) for s in range(4) for t in range(4)]
    ext=[sum(r['Ext_dimensions_Q'][q] for r in rows) for q in range(4)]
    dims=[sum(r['cochain_dimensions'][q] for r in rows) for q in range(4)]
    assert dims==[195,2104,4550,3864]
    initial=rows[0]
    assert (initial['I'],initial['P'])==(0,0)
    assert initial['cochain_dimensions']==[1,16,32,64]
    initial_gate=initial['differential_ranks_Q']==[1,15,17]
    assert initial_gate==(initial['Ext_dimensions_Q'][1:3]==[0,0])
    terminal=rows[-1]
    assert (terminal['I'],terminal['P'])==(3,3)
    assert terminal['cochain_dimensions']==[1,49,98,64]
    gate=terminal['differential_ranks_Q']==[1,48,50]
    assert gate==(terminal['Ext_dimensions_Q'][1:3]==[0,0])
    return {'model':name,'cochain_dimensions':dims,'Ext_dimensions_Q':ext,
            'first_3RI_test':ext[:3]==[0,0,0],
            'initial_recognition_test':initial_gate,
            'terminal_recognition_test':gate,'blocks':rows}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[1])
    args=parser.parse_args()
    cl=load(args.repo_root/'scripts/verify_classification.py','serre_cl')
    bad=load(args.repo_root/'scripts/verify_completion_obstruction.py','serre_bad')
    hh=cl.load_model(args.repo_root)
    beta_bad=bad.bad_second_product(hh)[1]
    results=[]
    for tau in [0,1]:
        f=cl.build_fiber(hh,tau)
        examples=[(f['bc'],f'AS_tau_{tau}')]
        if tau==0:
            examples.append((beta_bad,f'bad_tau_{tau}'))
        for beta,name in examples:
            result=check(Thread(cl,f['ab'],beta),name,
                         hh if name.startswith('AS') else None)
            if name.startswith('AS'):
                assert result['Ext_dimensions_Q']==[0,0,0,1223]
            else:
                assert not result['first_3RI_test']
            results.append(result)
            print(json.dumps(result),flush=True)
    print(json.dumps({'exact_characteristic_zero_dimensions':True,
                      'Q_complexes_modular_bounds_for_AS_models':True,'models':[
        {k:r[k] for k in ['model','cochain_dimensions','Ext_dimensions_Q',
                         'first_3RI_test','initial_recognition_test','terminal_recognition_test']}
        for r in results]},indent=2))


if __name__=='__main__':
    main()
