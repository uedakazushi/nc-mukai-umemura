#!/usr/bin/env python3
"""Exact constant-rank-six net with a corank-one quadratic obstruction.

No floating point arithmetic.  The six possible rank-drop parameters of A
are determined by its four 3-minors in the accompanying TeX proof.
"""
import json
import sympy as s


def main():
    a, b, c = s.symbols("a b c")
    aa = s.Matrix([[a, 0, 0], [0, b, 0], [0, 0, c], [b+c, a+c, a+b]])
    bb = s.Matrix([[0, c, -b, -c], [-c, 0, a, -a],
                   [b, -a, 0, 2*b], [c, a, -2*b, 0]])
    beta = s.zeros(7)
    beta[:3, 3:] = aa.T
    beta[3:, :3] = -aa
    beta[3:, 3:] = bb
    points = [(1, 0, 0), (0, 1, 0), (0, 0, 1),
              (0, -1, 1), (1, 0, -1), (-1, 1, 0)]
    ranks = []
    for p in points:
        sub = dict(zip((a,b,c), p))
        assert aa.subs(sub).rank() == 2
        ranks.append(beta.subs(sub).rank())
    assert ranks == [6]*6
    minors = [s.factor(aa.extract(rows, range(3)).det())
              for rows in ((0,1,2), (0,1,3), (0,2,3), (1,2,3))]
    assert minors == [a*b*c, a*b*(a+b), -a*c*(a+c), b*c*(b+c)]

    zs = s.symbols("z0:12")
    z = s.Matrix(4, 3, zs)
    pairs = ((0,1), (0,2), (1,2))
    equations = []
    for param in (a,b,c):
        ai, bi = aa.diff(param), bb.diff(param)
        mat = ai.T*z-z.T*ai+z.T*bi*z
        equations.extend(mat[i,j] for i,j in pairs)
    equations = s.Matrix(equations)
    jac = equations.jacobian(zs).subs(dict.fromkeys(zs, 0))
    assert jac.rank() == 8
    conormal = s.Matrix([[0,0,1,0,-1,0,1,0,0]])
    assert conormal*jac == s.zeros(1,12)
    tangent = []
    for i in range(3):
        zz = s.zeros(4,3)
        zz[i,i] = 1
        tangent.append(s.Matrix(12,1,list(zz)))
    tangent.append(s.ones(12,1))
    tangent = s.Matrix.hstack(*tangent)
    assert tangent.rank() == 4 and jac*tangent == s.zeros(9,4)
    ts = s.symbols("t0:4")
    sub = dict(zip(zs, tangent*s.Matrix(ts)))
    obstruction = s.expand((conormal*equations)[0].subs(sub))
    hessian = s.hessian(obstruction,ts)
    expected = s.Matrix([[0,1,1,1],[1,0,1,1],[1,1,0,4],[1,1,4,0]])
    assert hessian == expected
    assert hessian.rank() == 3 and hessian.det() == 0

    null = s.Matrix([2,2,-1,-1])
    assert hessian*null == s.zeros(4,1)
    first = tangent*null
    rhs = equations.subs(dict(zip(zs,first)))
    assert (conormal*rhs)[0] == 0
    second, params = jac.gauss_jordan_solve(-rhs)
    second = second.subs(dict.fromkeys(params,0))
    t = s.symbols("t")
    formal = equations.subs(dict(zip(zs, t*first+t*t*second)))
    cubic = s.expand((conormal*formal)[0]).coeff(t,3)
    print(json.dumps({
        "A_maximal_minors": [str(x) for x in minors],
        "rank_at_six_parameters": ranks,
        "Jacobian_rank": jac.rank(),
        "quadratic_obstruction": str(obstruction),
        "Hessian": hessian.tolist(),
        "Hessian_rank": hessian.rank(),
        "Hessian_determinant": str(hessian.det()),
        "null_direction": list(null),
        "reduced_cubic_on_null_direction": str(cubic),
    }, default=str, indent=2))


if __name__ == "__main__":
    main()
