# -*- coding: utf-8 -*-
"""Mock paper 01 (docs/mock/paper-01.md) answer verification with SymPy.

Run from the project root:  python tools/verify/mock01.py
Every check corresponds to one question of the mock paper.  The paper follows the
official structure: 8 single choice x 4 + 6 fill-in x 4 + 8 computation x 8
+ 1 proof x 10 + 2 comprehensive x 10 = 150 points.

Layout: Q1-Q8 choice, Q9-Q14 fill-in, Q15-Q22 computation, Q23 proof,
Q24-Q25 comprehensive.  The proof (Q23) is checked numerically over random
intervals; everything else is checked symbolically where SymPy can do it.
Only ASCII is printed (Windows console).
"""
import mpmath as mp
import sympy as sp

x, y, t, n, r, theta = sp.symbols("x y t n r theta", real=True)
a, b = sp.symbols("a b", positive=True)
f = sp.Function("f")
results = []


def check(label, got, want):
    if isinstance(got, sp.Basic) and isinstance(want, sp.Basic):
        ok = bool(got == want or sp.simplify(got - want) == 0)
    else:
        ok = got == want
    assert ok, f"{label}: got {got}, want {want}"
    results.append(label)
    print(f"[ok] {label} = {got}")


# ---------------------------------------------------------------- choice 1-8
# Q1  x - sin x is a higher-order infinitesimal than x^2
check("Q1 lim (x-sin x)/x^2", sp.limit((x - sp.sin(x)) / x**2, x, 0), 0)

# Q2  x = 0 is a jump discontinuity of arctan(1/x)
check("Q2 left limit", sp.limit(sp.atan(1 / x), x, 0, "-"), -sp.pi / 2)
check("Q2 right limit", sp.limit(sp.atan(1 / x), x, 0, "+"), sp.pi / 2)

# Q3  f(0)=0, f'(0)=1  =>  f(1-cos x)/x^2 -> 1/2
#     write f(u) = u + o(u); the leading term is (1-cos x)/x^2
check("Q3 lim f(1-cos x)/x^2", sp.limit((1 - sp.cos(x)) / x**2, x, 0), sp.Rational(1, 2))

# Q4  f'(x) = (x-1)^2 (x+2): sign does not change at x=1, changes - to + at x=-2
df = (x - 1) ** 2 * (x + 2)
check("Q4 f' sign left of -2", sp.sign(df.subs(x, -3)), -1)
check("Q4 f' sign between -2 and 1", sp.sign(df.subs(x, 0)), 1)
check("Q4 f' sign right of 1", sp.sign(df.subs(x, 2)), 1)

# Q5  F(x) = int_0^x (x-t) f(t) dt  =>  F'' = f(x)
F = sp.integrate((x - t) * f(t), (t, 0, x))
check("Q5 F'(x)", sp.simplify(sp.diff(F, x)), sp.Integral(f(t), (t, 0, x)))
check("Q5 F''(x)", sp.simplify(sp.diff(F, x, 2)), f(x))

# Q6  conditional convergence of sum (-1)^n / sqrt(n)
u_alt = (-1) ** n / sp.sqrt(n)
u_abs = 1 / sp.sqrt(n)
check("Q6 alt series converges", sp.Sum(u_alt, (n, 1, sp.oo)).is_convergent(), True)
check("Q6 absolute series diverges", sp.Sum(u_abs, (n, 1, sp.oo)).is_convergent(), False)
check("Q6 A: sum 1/n^2 converges", sp.Sum(1 / n**2, (n, 1, sp.oo)).is_convergent(), True)
check("Q6 C: term n/(n+1) -> 1", sp.limit(n / (n + 1), n, sp.oo), 1)
check("Q6 D: sum 1/n! converges", sp.Sum(1 / sp.factorial(n), (n, 1, sp.oo)).is_convergent(), True)

# Q7  A is 3x3, |A| = 2  =>  |A*| = |A|^(n-1) = 4
A7 = sp.Matrix([[2, 0, 0], [0, 1, 1], [0, 2, 3]])
check("Q7 det A", A7.det(), 2)
check("Q7 det adj(A)", A7.adjugate().det(), 4)

# Q8  alpha1, alpha2, alpha3 independent: which triple is dependent?
check("Q8 C det = 0", sp.Matrix([[1, -1, 0], [0, 1, -1], [-1, 0, 1]]).det(), 0)
check("Q8 A det != 0", sp.Matrix([[1, 0, 1], [1, 1, 0], [0, 1, 1]]).det(), 2)
check("Q8 B det != 0", sp.Matrix([[1, 1, 1], [0, 1, 1], [0, 0, 1]]).det(), 1)
check("Q8 D det != 0", sp.Matrix([[1, 0, 0], [0, 1, 1], [0, 0, 1]]).det(), 1)

# ------------------------------------------------------------- fill-in 9-14
# Q9  (1+3x)^(1/x) -> e^3
check("Q9 limit", sp.limit((1 + 3 * x) ** (1 / x), x, 0), sp.exp(3))

# Q10 y' = 2xy, y(0) = 1  =>  y = e^(x^2)
y10 = sp.Function("y")
sol10 = sp.dsolve(sp.Eq(y10(x).diff(x), 2 * x * y10(x)), y10(x), ics={y10(0): 1})
check("Q10 solution", sol10.rhs, sp.exp(x**2))

# Q11 int_0^1 x e^(x^2) dx = (e-1)/2
check("Q11 integral", sp.integrate(x * sp.exp(x**2), (x, 0, 1)), (sp.E - 1) / 2)

# Q12 z = arctan(y/x), dz at (1,1) = (-dx+dy)/2
z12 = sp.atan(y / x)
check("Q12 z_x(1,1)", sp.diff(z12, x).subs({x: 1, y: 1}), -sp.Rational(1, 2))
check("Q12 z_y(1,1)", sp.diff(z12, y).subs({x: 1, y: 1}), sp.Rational(1, 2))

# Q13 sum (x-1)^n/(n 3^n): R = 3, convergence set [-2, 4)
coef = lambda m: 1 / (m * 3**m)  # noqa: E731
rho = sp.limit(sp.Abs(coef(n + 1) / coef(n)), n, sp.oo)
check("Q13 rho", rho, sp.Rational(1, 3))
check("Q13 R", 1 / rho, 3)
check("Q13 x=4 diverges (harmonic)",
      sp.Sum(1 / n, (n, 1, sp.oo)).is_convergent(), False)
check("Q13 x=-2 converges (Leibniz)",
      sp.Sum((-1) ** n / n, (n, 1, sp.oo)).is_convergent(), True)

# Q14 A is 4x5, r(A)=3 => nullity 5-3=2 (no symbolic check needed)
check("Q14 nullity", 5 - 3, 2)

# ----------------------------------------------------------- computation 15-22
# Q15 (1+sin^2 x)^(1/(1-cos x)) -> e^2
check("Q15 limit", sp.limit((1 + sp.sin(x) ** 2) ** (1 / (1 - sp.cos(x))), x, 0), sp.exp(2))

# Q16 x = t - sin t, y = 1 - cos t
xp, yp = sp.diff(t - sp.sin(t), t), sp.diff(1 - sp.cos(t), t)
dydx = sp.simplify(yp / xp)
d2ydx2 = sp.simplify(sp.diff(dydx, t) / xp)
# rewrite to exp: SymPy's trig simplifier does not combine cot(t/2) identities
check("Q16 dy/dx", sp.simplify((dydx - sp.cot(t / 2)).rewrite(sp.exp)), 0)
check("Q16 d2y/dx2", sp.simplify((d2ydx2 + 1 / (4 * sp.sin(t / 2) ** 4)).rewrite(sp.exp)), 0)

# Q17 int x arctan x dx = (x^2+1)/2 arctan x - x/2 + C
prim = (x**2 + 1) / 2 * sp.atan(x) - x / 2
check("Q17 derivative back", sp.simplify(sp.diff(prim, x) - x * sp.atan(x)), 0)

# Q18 double integral over x^2+y^2 <= 2x:  int r^3 dr dtheta
check("Q18 polar integral",
      sp.integrate(r**3, (r, 0, 2 * sp.cos(theta)), (theta, -sp.pi / 2, sp.pi / 2)),
      3 * sp.pi / 2)

# Q19 z = x^3 + y^3 - 3xy
z19 = x**3 + y**3 - 3 * x * y
crit = sp.solve([sp.diff(z19, x), sp.diff(z19, y)], [x, y], dict=True)
check("Q19 critical points", sorted([(c[x], c[y]) for c in crit]), [(0, 0), (1, 1)])
H = sp.hessian(z19, (x, y))
check("Q19 H(0,0) det", H.subs({x: 0, y: 0}).det(), -9)
check("Q19 H(1,1) det", H.subs({x: 1, y: 1}).det(), 27)
check("Q19 z(1,1)", z19.subs({x: 1, y: 1}), -1)

# Q20 y'' + y = sin x  =>  y = C1 cos x + C2 sin x - (x/2) cos x
y20 = sp.Function("y")
sol20 = sp.dsolve(sp.Eq(y20(x).diff(x, 2) + y20(x), sp.sin(x)), y20(x))
particular = -x * sp.cos(x) / 2
check("Q20 particular", sp.simplify(sp.diff(particular, x, 2) + particular - sp.sin(x)), 0)
check("Q20 dsolve form", sp.simplify(sol20.rhs - (sp.Symbol("C1") * sp.cos(x) + sp.Symbol("C2") * sp.sin(x) - x * sp.cos(x) / 2)), 0)

# Q21 A X = B with A=[[1,2],[1,3]], B=[[2,1],[1,2]]
A21 = sp.Matrix([[1, 2], [1, 3]])
B21 = sp.Matrix([[2, 1], [1, 2]])
check("Q21 X", A21.inv() * B21, sp.Matrix([[4, -1], [-1, 1]]))
check("Q21 A X = B", A21 * (A21.inv() * B21), B21)

# Q22 system
A22 = sp.Matrix([[1, 1, -1], [2, 3, 1], [1, 2, 2]])
b22 = sp.Matrix([1, 4, 3])
check("Q22 rank A", A22.rank(), 2)
check("Q22 rank augmented", A22.row_join(b22).rank(), 2)
sol22 = sp.linsolve((A22, b22))
free = list(sol22)[0]
tau0 = free[0].free_symbols.pop()  # linsolve names its parameter tau0
check("Q22 general solution", tuple(sp.simplify(e.subs(tau0, t)) for e in free),
      (4 * t - 1, 2 - 3 * t, t))
check("Q22 particular check", A22 * sp.Matrix([-1, 2, 0]), b22)

# ------------------------------------------------------------------ proof 23
# (b-a)/b < ln(b/a) < (b-a)/a  for 0 < a < b: MVT with 1/b < 1/xi < 1/a
for av, bv in [(1, 3), (sp.Rational(1, 2), 5), (2, sp.E)]:
    lhs = (bv - av) / bv
    rhs = (bv - av) / av
    mid = sp.log(bv / av)
    assert lhs < mid < rhs, (av, bv, lhs, mid, rhs)
results.append("Q23 inequality sampled")
print("[ok] Q23 inequality holds for sample intervals")

# ----------------------------------------------------------- comprehensive 24-25
# Q24 area and volume between y=x^2 and y=2x
area = sp.integrate(2 * x - x**2, (x, 0, 2))
vol = sp.pi * sp.integrate((2 * x) ** 2 - (x**2) ** 2, (x, 0, 2))
check("Q24 area", area, sp.Rational(4, 3))
check("Q24 volume", vol, 64 * sp.pi / 15)

# Q25 f(x) = x + int_0^x (x-t) f(t) dt  =>  f = (e^x - e^-x)/2
f25 = (sp.exp(x) - sp.exp(-x)) / 2
check("Q25 ODE f'' - f", sp.simplify(sp.diff(f25, x, 2) - f25), 0)
check("Q25 f(0)", f25.subs(x, 0), 0)
check("Q25 f'(0)", sp.diff(f25, x).subs(x, 0), 1)
def fnum(s):
    return float(f25.subs(x, s))


for xv in [sp.Rational(1, 2), 1, sp.Rational(3, 2)]:
    xf = float(xv)
    lhs = xf + xf * mp.quad(fnum, [0, xf]) - mp.quad(lambda s: s * fnum(s), [0, xf])
    assert abs(lhs - fnum(xf)) < 1e-12
results.append("Q25 integral equation sampled")
print("[ok] Q25 integral equation holds at sample points")

print(f"\nAll {len(results)} checks passed.")
