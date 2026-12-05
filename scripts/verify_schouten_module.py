#!/usr/bin/env python3
"""Finite weight-block checks for the relative Schouten 4-jet theorem.

The linear presentation is Phi_1: C[u](-1)^13 -> C[u]^5 with
(Phi_1)_{b,k}=binom(4,b)*u_{k-b} (out-of-range subscripts mean zero).
For u-degrees 1,...,5, the integral matrices are split by SL2 weight.
Full column ranks in degrees 1,...,4 and full rank in degree 5 certify
the claimed characteristic-zero ranks. Each selected minor is checked
independently with the existing minor checker.

The filtered/Nakayama argument connecting these ranks to arbitrary
higher-coefficient Schouten matrices is proved in papers/sections/schouten.tex;
a rank table alone does not establish that argument.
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

def weight(alpha):
    return sum((8 - 2*i) * exponent for i, exponent in enumerate(alpha))

def blocks(degree):
    row_groups, column_groups = {}, {}
    for beta in monomials(9, degree):
        for b in range(5):
            row_groups.setdefault(weight(beta) + 4 - 2*b, []).append((beta, b))
    for alpha in monomials(9, degree - 1):
        for k in range(13):
            column_groups.setdefault(weight(alpha) + 12 - 2*k, []).append((alpha, k))
    for w in sorted(set(row_groups) | set(column_groups)):
        rows, columns = row_groups.get(w, []), column_groups.get(w, [])
        row_index = {key: index for index, key in enumerate(rows)}
        matrix = np.zeros((len(rows), len(columns)), dtype=np.int64)
        for column, (alpha, k) in enumerate(columns):
            for b in range(5):
                i = k - b
                if 0 <= i <= 8:
                    beta = list(alpha)
                    beta[i] += 1
                    matrix[row_index[tuple(beta), b], column] += comb(4, b)
        yield w, matrix

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    path = args.repo_root / 'scripts/compute_hochschild.py'
    spec = importlib.util.spec_from_file_location('mu_hochschild', path)
    hh = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hh)
    report = []
    expected_ranks = [13, 117, 585, 2145, 6435]
    for degree in range(1, 6):
        rows = columns = rank_sum = block_count = 0
        determinant_product = 1
        largest_entries = 0
        for w, matrix in blocks(degree):
            rank, certificate = hh.rank_mod(matrix, 1009)
            assert rank == matrix.shape[1], (degree, w, matrix.shape, rank)
            if degree == 5:
                assert matrix.shape[0] == matrix.shape[1]
            determinant = hh.minor_determinant(matrix, certificate['rows'],
                                             certificate['columns'], 1009)
            assert determinant == certificate['determinant_mod_p'] != 0
            determinant_product = determinant_product * determinant % 1009
            rows += matrix.shape[0]
            columns += matrix.shape[1]
            rank_sum += rank
            block_count += 1
            largest_entries = max(largest_entries, matrix.size)
        assert rank_sum == expected_ranks[degree - 1]
        assert rows == 5 * comb(degree + 8, 8)
        assert columns == 13 * comb(degree + 7, 8)
        report.append({'mu_degree': degree, 'total_shape': [rows, columns],
                       'rank_Q_certified': rank_sum,
                       'cokernel_dimension_Q': rows - rank_sum,
                       'weight_blocks': block_count,
                       'largest_block_entries': largest_entries,
                       'minor_determinant_product_F1009': determinant_product})
    print(json.dumps({'prime': 1009, 'degrees': report,
                      'linear_cokernel_Hilbert_function': [5, 32, 108, 240, 330],
                      'linear_cokernel_length': 715,
                      'higher_coefficient_case':
                      'proved for arbitrary higher coefficients in papers/sections/schouten.tex (jet:filtered-lemma, jet:finite-determinacy)'}, indent=2))

if __name__ == '__main__':
    main()
