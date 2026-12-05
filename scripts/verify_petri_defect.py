#!/usr/bin/env python3
"""Exact integer checks for the Schur/Petri defect reduction, v0.9.

The proof of the Hom bounds and Petri injection is in papers/sections/completion-petri.tex.
This script checks their finite numerical consequence; it does not construct
any unstable W point or claim existence of the surviving cases.
"""
import json


def chi(x, y):
    c, f = x
    cp, fp = y
    return c * cp + f * fp - 3 * c * fp


def main():
    # A positive-defect subrepresentation has c <= 6 because beta is onto.
    allowed = []
    for c in range(1, 7):
        for f in range(c):
            u, v = (c, f), (7 - c, 7 - f)
            if chi(v, u) <= 0:  # Hom(V,U)=0 for Schur T.
                allowed.append((c, f))
    assert allowed == [(3, 2), (4, 3), (5, 4)]

    out = []
    for c in (3, 4, 5):
        u, v = (c, c - 1), (7 - c, 8 - c)
        d = -chi(v, u)
        assert d == {3: 2, 4: 3, 5: 2}[c]
        assert chi((7, 7), v) == 7 * c - 63
        assert chi(u, (7, 7)) == -7 * c - 7
        surviving = set()
        for p in range(1, d + 1):
            for q in range(1, d + 2 - p):
                assert p + q <= d + 1
                if c == 3 and p != 1:
                    continue
                if c == 5 and q != 1:
                    continue
                for h in range(2 if c == 4 else 1):
                    for hut in range(p, p + h + 1):
                        for htv in range(q, q + h + 1):
                            eu = 7 * c - 13 - htv
                            ev = 43 - 7 * c - hut
                            assert eu >= 0 and ev >= 0
                            for a in range(5):
                                for b in range(5):
                                    r = a + b - 4
                                    if not 0 <= r <= min(a, b):
                                        continue
                                    if eu <= 8 * (4 - b) and ev <= 8 * (4 - a):
                                        surviving.add((a, b, r))
        assert surviving == {(c - 2, 6 - c, 0)}
        a, b, r = next(iter(surviving))
        out.append({
            'subrepresentation_dimension': u,
            'quotient_dimension': v,
            'Ext1_VU_dimension': d,
            'necessary_coker_kappa_U': a,
            'necessary_kernel_kappa_V': b,
            'necessary_connecting_rank_at_e': r,
            'necessary_kappa_U_rank': 4 * (c - 1) - a,
            'necessary_kappa_V_rank': 4 * (7 - c) - b,
            'unique_destabilizer_required_linear_mu_rank': d - 1,
            'linear_mu_target_dimension': a * b,
        })

    print(json.dumps({
        'Schur_positive_defect_types': allowed,
        'necessary_W_conditions_only': out,
        'conciseness_assumption_used': False,
        'existence_of_survivors_proved': False,
    }, indent=2))


if __name__ == '__main__':
    main()
