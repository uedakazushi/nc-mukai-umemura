#!/usr/bin/env python3
"""Certify the Cartan surjection used for the cube-zero nilradical.

The integral matrix represents products u^alpha f_k s^(2-r)t^r,
where |alpha|=2, r=0,1,2 and
f_k=sum_{i+b=k} binom(4,b) u_i s^(4-b)t^b.
Its target is the bidegree (u-degree 3, (s,t)-degree 6) component.
Full row rank over F_1009 certifies surjectivity over Q and C.
No geometric claim is inferred from a deficient finite-field rank.

For integration place this next to compute_hochschild.py; otherwise pass
--repo-root /absolute/path/to/nc-mukai-umemura.
"""
import argparse
import importlib.util
from functools import lru_cache
from math import comb
from pathlib import Path
import json
import numpy as np

@lru_cache(None)
def monomials(n, degree):
    if n == 1:
        return ((degree,),)
    return tuple((a,) + tail for a in range(degree + 1)
                 for tail in monomials(n - 1, degree - a))

def cartan_matrix():
    source = monomials(9, 2)
    target = monomials(9, 3)
    lookup = {alpha: index for index, alpha in enumerate(target)}
    matrix = np.zeros((len(target) * 7, len(source) * 13 * 3),
                      dtype=np.int64)
    column = 0
    for alpha in source:
        for k in range(13):
            for r in range(3):
                for b in range(5):
                    i = k - b
                    if 0 <= i <= 8:
                        beta = list(alpha)
                        beta[i] += 1
                        row = lookup[tuple(beta)] * 7 + b + r
                        matrix[row, column] += comb(4, b)
                column += 1
    assert matrix.shape == (1155, 1755)
    return matrix

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    path = args.repo_root / 'scripts/compute_hochschild.py'
    spec = importlib.util.spec_from_file_location('mu_hochschild', path)
    hh = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hh)
    matrix = cartan_matrix()
    rank, certificate = hh.rank_mod(matrix, 1009)
    assert rank == matrix.shape[0] == 1155
    # The selected minor is recomputed without pivoting by the existing
    # independent certificate checker; it is nonzero in the same field.
    determinant = hh.minor_determinant(matrix, certificate['rows'],
                                     certificate['columns'], 1009)
    assert determinant == certificate['determinant_mod_p'] != 0
    print(json.dumps({'matrix_shape': list(matrix.shape), 'prime': 1009,
                      'rank_F1009': rank,
                      'independent_minor_determinant_F1009': determinant,
                      'surjective_over_Q': True,
                      'consequence_with_proved_Cartan_derivative':
                      'nilradical cube zero; its square is nonzero by dimension count'},
                     indent=2))

if __name__ == '__main__':
    main()
