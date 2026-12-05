#!/usr/bin/env python3
"""Exact finite Cartan ranks for the nilradical and its square.

Rows are u^beta s^(2e-j)t^j, |beta|=d; columns are
u^alpha f_k s^(2e-4-r)t^r, |alpha|=d-1, 0<=r<=2e-4.
The integral matrix splits by SL2 weight. Full-rank cases are certified
by nonzero minors modulo 1009, checked independently. The deficient
(d,e)=(2,3) case additionally uses exact rational elimination on every
weight block; a deficient finite-field rank alone is never used as an
upper bound in characteristic zero.

Place next to compute_hochschild.py, or pass --repo-root.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
import importlib.util
import json
from math import comb
from pathlib import Path
import numpy as np


@lru_cache(None)
def monomials(n, degree):
    if n == 1:
        return ((degree,),)
    return tuple((a,) + tail for a in range(degree + 1)
                 for tail in monomials(n - 1, degree - a))


def weight(alpha):
    return sum((8 - 2*i)*exponent for i, exponent in enumerate(alpha))


def blocks(d, e):
    rows_by_weight, cols_by_weight = {}, {}
    for beta in monomials(9, d):
        for j in range(2*e + 1):
            rows_by_weight.setdefault(weight(beta) + 2*e - 2*j, []).append((beta, j))
    for alpha in monomials(9, d - 1):
        for k in range(13):
            for r in range(2*e - 3):
                cols_by_weight.setdefault(weight(alpha) + 12 - 2*k + 2*e - 4 - 2*r, []).append((alpha, k, r))
    for w in sorted(set(rows_by_weight) | set(cols_by_weight)):
        rows = rows_by_weight.get(w, [])
        columns = cols_by_weight.get(w, [])
        index = {key: i for i, key in enumerate(rows)}
        matrix = np.zeros((len(rows), len(columns)), dtype=np.int64)
        for col, (alpha, k, r) in enumerate(columns):
            for b in range(5):
                i = k - b
                if 0 <= i <= 8:
                    beta = list(alpha)
                    beta[i] += 1
                    matrix[index[tuple(beta), b + r], col] += comb(4, b)
        yield w, matrix


def rational_rank(matrix):
    """Ordinary exact Gaussian elimination, independent of modular code."""
    rows, cols = matrix.shape
    a = [[Fraction(int(matrix[i, j])) for j in range(cols)] for i in range(rows)]
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for i in range(rank + 1, rows):
            if a[i][col]:
                ratio = a[i][col] / a[rank][col]
                for j in range(col, cols):
                    a[i][j] -= ratio*a[rank][j]
        rank += 1
        if rank == rows:
            break
    return rank


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    path = args.repo_root / 'scripts/compute_hochschild.py'
    spec = importlib.util.spec_from_file_location('mu_hochschild', path)
    hh = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hh)
    expected = {(1, 3): 39, (2, 3): 294, (2, 4): 405,
                (1, 4): 65, (1, 5): 91, (1, 6): 117}
    report = []
    for (d, e), expected_rank in expected.items():
        rows = columns = rank_sum = 0
        largest_shape = [0, 0]
        determinant_product = 1
        cokernel_weights = {}
        for w, matrix in blocks(d, e):
            rank, certificate = hh.rank_mod(matrix, 1009)
            determinant = hh.minor_determinant(matrix, certificate['rows'],
                                             certificate['columns'], 1009)
            assert determinant == certificate['determinant_mod_p'] != 0
            if (d, e) == (2, 3):
                assert rational_rank(matrix) == rank
            elif d == 1:
                assert rank == matrix.shape[1]
            else:
                assert rank == matrix.shape[0]
            rows += matrix.shape[0]
            columns += matrix.shape[1]
            rank_sum += rank
            determinant_product = determinant_product*determinant % 1009
            if matrix.size > largest_shape[0]*largest_shape[1]:
                largest_shape = list(matrix.shape)
            defect = matrix.shape[0] - rank
            if defect:
                cokernel_weights[w] = defect
        assert rows == comb(d + 8, 8)*(2*e + 1)
        assert columns == comb(d + 7, 8)*13*(2*e - 3)
        assert rank_sum == expected_rank
        if (d, e) == (2, 3):
            expected_weights = {w: sum(abs(w) <= n for n in (10, 6, 2))
                                for w in range(-10, 11, 2)}
            assert cokernel_weights == expected_weights
        report.append({'mu_degree': d, 'pi_degree': e,
                       'shape': [rows, columns], 'rank_Q': rank_sum,
                       'cokernel_dimension_Q': rows - rank_sum,
                       'largest_weight_block_shape': largest_shape,
                       'independent_minor_product_F1009': determinant_product,
                       'rational_elimination_also_checked': (d, e) == (2, 3),
                       'cokernel_weights': cokernel_weights})
    print(json.dumps({'ranks': report,
                      'consequences_require_the_filtered_proof': {
                          'M3_Hilbert_mu': [7, 24, 21],
                          'M4_Hilbert_mu': [9, 16],
                          'M5_Hilbert_mu': [11, 8],
                          'M6_Hilbert_mu': [13],
                          'nilradical_square_length': 699,
                          'nilradical_square_Hilbert_maximal_ideal': [108, 261, 330],
                          'nilradical_mu_torsion_length': 779}}, indent=2))


if __name__ == '__main__':
    main()
