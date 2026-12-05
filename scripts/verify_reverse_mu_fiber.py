#!/usr/bin/env python3
"""Exact certificate for the projective reverse MU completion fiber.

Uses the existing exhaustive Borel interval enumerator in dimensions <= 4.
Checks the dual arrow convention, all small stable candidates, every proper
polystable partition of 4, and the ordinary Petri tangent at the surviving point.
Also checks the beta-image tangent and its transverse PGL2 character.
No claim is inferred from numerical sampling.
"""
from pathlib import Path
import argparse
import json
import sys
import sympy as sp

_here = Path(__file__).resolve()
_default = _here.parents[1]
if not (_default / 'scripts/verify_borel_boundary.py').is_file():
    _default = _here.parent / 'nc-mukai-umemura'
parser = argparse.ArgumentParser()
parser.add_argument('--repo-root', type=Path, default=_default)
args = parser.parse_args()
repo = args.repo_root.resolve()
source = repo / 'scripts/verify_borel_boundary.py'
code, separator, _ = source.read_text().partition('\nresult=[]\nfor dimension')
assert separator, 'The existing Borel helper boundary was not found.'
original_argv = sys.argv
sys.argv = [str(source), '--repo-root', str(repo)]
h = {'__file__': str(source), '__name__': 'reverse_mu_borel_helpers'}
try:
    exec(compile(code, str(source), 'exec'), h)
finally:
    sys.argv = original_argv
rank = h['cl'].rank_q
unit = h['cl'].elementary

# H has unit weight steps: [H,E]=E and [E,F]=2H.
E = sp.zeros(7)
F = sp.zeros(7)
H = sp.diag(*range(-3, 4))
for i in range(1, 7):
    E[i, i-1] = 1
    F[i-1, i] = i*(7-i)
assert H*E-E*H == E and E*F-F*E == 2*H
raw = h['hom_basis'](((0,7),), ((0,7),))[0]
assert raw == [-E/6, H/6, F/6]
# The first relation is an inclusion into A tensor B. Its Borel arrow
# representation is contragredient to the arrow basis of multiplication beta.
beta = [raw[2], -2*raw[1], raw[0]]
assert beta == [F/6, -H/3, -E/6]
expected_ranks = {1:[6], 2:[14], 3:[21], 4:[20,27,28,27]}
expected_end = {1:[1], 2:[1], 3:[1], 4:[1,1,4,1]}
rows = []
canonical = None
for n in range(1,5):
    data = h['enumerate_types'](n)
    assert len(data['survivors']) == h['EXPECTED_COUNT'][n]
    assert len(data['survivors']) == len(expected_ranks[n])
    for j, rec in enumerate(data['survivors']):
        bases = h['hom_basis'](rec['C'], rec['F'])
        assert len(bases) == rec['Hom_beta']
        assert len(bases) == rec['EndC_B'] + rec['EndF_B'] - 1
        coefficients = h['WITNESSES'][n][j]
        assert len(coefficients) == len(bases)
        net = [sum((c*b[k] for c,b in zip(coefficients,bases)), sp.zeros(n))
               for k in range(3)]
        assert h['enddim_borel'](net,rec['C'],rec['F']) == 1
        ordinary_end = h['enddim'](net)
        assert ordinary_end == expected_end[n][j]
        kappa = sum((sp.kronecker_product(net[k],beta[k]) for k in range(3)),
                    sp.zeros(7*n))
        kr = rank(kappa)
        assert kr == expected_ranks[n][j]
        rows.append({'n':n,'type':j,'source':rec['C'],'target':rec['F'],
                     'coefficients':coefficients,'End':ordinary_end,'rank':kr})
        if n == 4 and j == 0:
            canonical = net
            K = sp.Matrix.hstack(*kappa.nullspace())
            Q = sp.Matrix.vstack(*[v.T for v in kappa.T.nullspace()])
            assert K.shape == (28,8) and Q.shape == (8,28)
            columns = []
            for k in range(3):
                for ij in range(16):
                    columns.append(sp.Matrix(list(
                        Q*sp.kronecker_product(unit(4,4,ij),beta[k])*K)))
            P = sp.Matrix.hstack(*columns)
            gauge_columns = []
            for ij in range(16):
                x = unit(4,4,ij)
                gauge_columns.append(sp.Matrix([v for b in net for v in b*x]))
            for ij in range(16):
                y = unit(4,4,ij)
                gauge_columns.append(sp.Matrix([v for b in net for v in -y*b]))
            G = sp.Matrix.hstack(*gauge_columns)
            assert P.shape == (64,48) and rank(P) == 17
            assert rank(G) == 31 and P*G == sp.zeros(64,32)
            assert 48-rank(P)-rank(G) == 0

proper_partitions = [(1,1,1,1),(2,1,1),(2,2),(3,1)]
partition_ranks = [sum(expected_ranks[n][0] for n in p) for p in proper_partitions]
assert partition_ranks == [24,26,28,27]
assert all(r > 20 for r in partition_ranks)

# Identify the surviving net with the existing MU first relation after the
# same dual change of arrows. This also records a rational basis certificate.
old = h['mu_net']()
dual_old = [old[2], -old[1]/2, old[0]]
X = sp.zeros(4)
Y = sp.zeros(4)
for i, value in enumerate([6,6,sp.Rational(3,2),1]):
    X[i,3-i] = value
for i, value in enumerate([6,2,1,1]):
    Y[i,3-i] = value
assert X.det() == 54 and Y.det() == 12
for k in range(3):
    assert canonical[k]*X == Y*dual_old[k]
assert rank(sp.Matrix.vstack(*canonical)) == 4

# Tangent of the reverse image when beta is allowed to vary.
P_beta = sp.Matrix.hstack(*[
    sp.Matrix(list(Q*sp.kronecker_product(canonical[b], unit(7,7,ij))*K))
    for b in range(3) for ij in range(49)])
left = sp.Matrix.vstack(*[v.T for v in P.T.nullspace()])
obstruction = left*P_beta
orbit_columns = []
for ij in range(49):
    x = unit(7,7,ij)
    orbit_columns.append(sp.Matrix([v for b in beta for v in b*x]))
for ij in range(49):
    y = unit(7,7,ij)
    orbit_columns.append(sp.Matrix([v for b in beta for v in -y*b]))
for i in range(3):
    for j in range(3):
        orbit_columns.append(sp.Matrix([
            v for b in range(3) for v in (beta[j] if b == i else sp.zeros(7))]))
G_beta = sp.Matrix.hstack(*orbit_columns)
assert rank(P_beta) == rank(P.row_join(P_beta)) == 50
assert rank(obstruction) == 33 and rank(G_beta) == 102
assert obstruction*G_beta == sp.zeros(47,107)
# Half-Cartan weights; sums also certify that tangent and orbit decompose
# into their intersections with the coordinate weight spaces.
weights = [(f-c)+(1-b) for b in range(3) for f in range(7) for c in range(7)]
character = {}
tangent_sum = orbit_sum = 0
for w in sorted(set(weights)):
    indices = [i for i, value in enumerate(weights) if value == w]
    tangent = len(indices)-rank(obstruction[:,indices])
    orbit = rank(G_beta[indices,:])
    tangent_sum += tangent
    orbit_sum += orbit
    if tangent-orbit:
        character[w] = tangent-orbit
assert tangent_sum == 114 and orbit_sum == 102
assert character == {-4:1,-3:1,-2:1,-1:2,0:2,1:2,2:1,3:1,4:1}
reverse_image = {'Petri_beta_rank':50,'combined_Petri_rank':50,
                 'beta_obstruction_rank':33,'tangent_dimension':114,
                 'basis_change_orbit_rank':102,'transverse_H_character':character}

print(json.dumps({'Borel_rows':rows,'proper_partitions':proper_partitions,
                  'partition_ranks':partition_ranks,
                  'reverse_image':reverse_image,
                  'canonical':{'rank':20,'End':1,'Petri_rank':17,
                               'gauge_rank':31,'moduli_tangent':0}},indent=2))
print('All reverse MU fiber certificate checks passed over Q.')
