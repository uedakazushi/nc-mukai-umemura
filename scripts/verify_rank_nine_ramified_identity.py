#!/usr/bin/env python3
"""Certify the universal coefficient identities in the ramification normal form."""

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx


def cancel_matrix(matrix):
    return matrix.applyfunc(sp.cancel)


def main():
    f0, f1, f2, f3, h0, h1, h2, h3, o0, o1, o2 = parameters = sp.symbols(
        "f0 f1 f2 f3 h0 h1 h2 h3 o0 o1 o2"
    )
    b = sp.Matrix(sp.symbols("b0 b1 b2"))
    b0, b1, b2 = b
    d0 = b2/f0
    u0 = (o0*(h0*b0+b2) + o1*(h1*b0+f1*d0)
          + o2*b0/f0 + b1/f0 + f1*b0/f0**2)/o1
    d1 = (u0-h0*b1)/f0
    p1_02 = h3*b0+f3*d0-b1/f0
    d2 = (-o0*h0*b2-o1*p1_02-o2*b2/f0-d1-f1*b2/f0**2)/(o0*f0)
    d = sp.Matrix([d0, d1, d2])
    j0 = h0*b2+f0*d2
    p1_01 = h2*b0+f2*d0-j0-b0/f0
    u1 = h1*b1+f1*d1-p1_01
    u2 = h1*b2+f1*d2-p1_02
    p2_11 = -o0*u0-o1*p1_01-o2*b1/f0-f1*b1/f0**2
    p1_12 = h3*b1+f3*d1-p2_11
    j2 = h2*b2+f2*d2-p1_12-b2/f0
    u = sp.Matrix([u0, u1, u2])
    V = cancel_matrix(sp.Matrix.hstack(b, d, u, sp.Matrix([j0, u2, j2])))
    first_rows = V[0, :].jacobian(b).T
    v = cancel_matrix((-first_rows[:, :3].inv()*first_rows[:, 3]).col_join(sp.ones(1, 1)))
    rho = cancel_matrix((V*v).jacobian(b))
    assert rho[0, :] == sp.zeros(1, 3)

    ring = fmpq_mpoly_ctx.get(tuple(map(str, parameters)))

    def clear_denominators(matrix):
        matrix = cancel_matrix(matrix)
        common = sp.lcm_list([sp.denom(a) for a in matrix])
        return [
            [
                ring.from_dict({
                    monomial: fmpq(int(c.p), int(c.q))
                    for monomial, c in sp.Poly(sp.cancel(common*a), *parameters).terms()
                })
                for a in row
            ]
            for row in matrix.tolist()
        ]

    ell, m = clear_denominators(rho[1:, :])
    maps = clear_denominators(d.col_join(u).jacobian(b))
    b_star = [ell[(i+1)%3]*m[(i+2)%3]-ell[(i+2)%3]*m[(i+1)%3] for i in range(3)]

    def dot(left, right):
        return sum((a*b for a, b in zip(left, right)), ring.constant(0))

    d_star = [dot(row, b_star) for row in maps[:3]]
    u_star = [dot(row, b_star) for row in maps[3:]]
    assert not dot(ell, d_star)
    assert not (ring.gen(0)*dot(m, d_star)-dot(ell, u_star))
    assert not (ring.gen(1)*dot(m, d_star)-dot(m, u_star))

    # Verify that invertibility at the roots holds on a nonempty open subset.
    point = dict(zip(parameters, (2, -1, 2, 1, 1, 1, 0, 1, 2, 3, 7)))
    z = sp.Symbol("z")
    f0, f1, f2, f3, h0, h1, h2, h3, o0, o1, o2 = (point[a] for a in parameters)
    quartic = z**4+f3*z**3+f2*z**2+f1*z+f0
    tau, delta, U, J = sp.eye(4).columnspace()
    H0 = sp.Matrix.hstack(h0*tau+f0*delta, U, J)
    column = h1*tau+f1*delta-U
    W = -sp.Rational(f1, f0**2)*tau-o0*H0[:, 0]-o1*column-sp.Rational(o2, f0)*tau
    H1 = sp.Matrix.hstack(column, (h2-sp.Rational(1, f0))*tau+f2*delta-J, h3*tau+f3*delta-W)
    H2 = sp.Matrix.hstack(tau/f0, W, delta)
    rho_at_point = rho.subs(point)
    assert rho_at_point.rank() == 2
    b_at_point = rho_at_point[1, :].cross(rho_at_point[2, :])
    V_at_point = V.subs(point).subs(dict(zip(b, b_at_point)), simultaneous=True)
    assert V_at_point.rank() == 3
    assert sp.degree(sp.gcd(sp.expand((V_at_point*(H0+z*H1+z*z*H2)).det()), quartic), z) == 0
    print("Universal identities and nonempty invertibility chart verified")


if __name__ == "__main__":
    main()
