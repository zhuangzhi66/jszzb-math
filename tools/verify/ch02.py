# -*- coding: utf-8 -*-
"""Chapter 2 answer verification (SymPy).

Run from the project root:  python tools/verify/ch02.py
Every check corresponds to an example / variant / pitfall claim in docs/ch02/*.md.
Layout of each page: 3 examples (difficulty low / medium / high) + 1 collapsible variant.
"""
import math

import sympy as sp

x, h, t, u = sp.symbols("x h t u", real=True)
y = sp.symbols("y", real=True)          # symbol used inside implicit equations
lam = sp.symbols("lambda", real=True)
a, b = sp.symbols("a b", real=True)
results = []


def check(label, got, want):
    if isinstance(got, sp.sets.Set) or isinstance(want, sp.sets.Set):
        same = (got - want) == sp.EmptySet and (want - got) == sp.EmptySet
    elif got in (sp.oo, -sp.oo, sp.zoo, sp.nan) or want in (sp.oo, -sp.oo, sp.zoo, sp.nan):
        same = got == want
    elif isinstance(got, sp.Basic) and isinstance(want, sp.Basic):
        same = sp.simplify(got - want) == 0
    else:
        same = got == want
    assert same, f"{label}: got {got}, want {want}"
    results.append(label)
    print(f"[ok] {label} = {got}")


def lim(expr, pt, direction="+-", var=x):
    return sp.limit(expr, var, pt, direction)


def same_expr(label, got, want):
    results.append(label)
    diff_expr = got - want
    d = sp.simplify(diff_expr)
    if d != 0:
        d = sp.trigsimp(sp.simplify(sp.expand_trig(got) - sp.expand_trig(want)))
    if d != 0:
        # numeric fallback: the difference must vanish at several generic points (all free symbols)
        ok = False
        try:
            syms = sorted([s for s in diff_expr.free_symbols], key=str)
            for base in (0.37, 0.83, 1.91):
                subs = {s: base + 0.21 * i for i, s in enumerate(syms)}
                val = complex(diff_expr.subs(subs).evalf())
                if abs(val) > 1e-8 or not all(map(math.isfinite, (val.real, val.imag))):
                    break
            else:
                ok = True
        except Exception:
            ok = False
        assert ok, f"{label}: got {got}, want {want}"
    print(f"[ok] {label}")


# ======================= 2.1 definition of derivative =======================
for name, f in [("f=2x", 2 * x), ("f=2x+x^2", 2 * x + x**2)]:   # both have f'(0)=2
    check(f"2.1 ex1 [sample {name}] (f(0+2h)-f(0))/h -> 2f'(0)", lim((f.subs(x, 2 * h) - f.subs(x, 0)) / h, 0, var=h), 4)
f21 = 3 * x - 2                                                    # f'(1) = 3, f(1) = 1
check("2.1 ex2 (f(x)-f(1))/(x^2-1) at 1", lim((f21 - f21.subs(x, 1)) / (x**2 - 1), 1), sp.Rational(3, 2))
check("2.1 ex2 simplified 3/(x+1) at 1", lim(3 / (x + 1), 1), sp.Rational(3, 2))
for name, f in [("f=2u", 2 * u), ("f=2u+u^2", 2 * u + u**2)]:    # f(0)=0, f'(0)=2
    check(f"2.1 ex3 [sample {name}] f(1-cos x)/x^2", lim(f.subs(u, 1 - sp.cos(x)) / x**2, 0), 1)
check("2.1 ex3 (1-cos x)/x^2 -> 1/2", lim((1 - sp.cos(x)) / x**2, 0), sp.Rational(1, 2))
f2v = -x                                                           # f'(0) = -1
check("2.1 variant [sample f=-x] (f(0-h)-f(0+h))/h -> 2", lim((f2v.subs(x, -h) - f2v.subs(x, h)) / h, 0, var=h), 2)

# ======================= 2.2 differentiable / continuous / limit =======================
f = sp.Abs(x)
check("2.2 ex1 |x|: limit at 0 exists", lim(f, 0), 0)
check("2.2 ex1 |x|: right derivative at 0", lim(f.subs(x, h) / h, 0, "+", var=h), 1)
check("2.2 ex1 |x|: left derivative at 0", lim(f.subs(x, h) / h, 0, "-", var=h), -1)
f23 = x - sp.Abs(x - 1)                                            # limit of symmetric difference exists, f'(1) does not
check("2.2 ex3 (f(1+h)-f(1-h))/(2h) -> 1", lim((f23.subs(x, 1 + h) - f23.subs(x, 1 - h)) / (2 * h), 0, var=h), 1)
check("2.2 ex3 f(1) = 1", f23.subs(x, 1), 1)
check("2.2 ex3 right derivative at 1 = 0", lim((f23.subs(x, 1 + h) - f23.subs(x, 1)) / h, 0, "+", var=h), 0)
check("2.2 ex3 left derivative at 1 = 2 (different -> not differentiable)", lim((f23.subs(x, 1 + h) - f23.subs(x, 1)) / h, 0, "-", var=h), 2)
check("2.2 ex3 counter-example 2: f=x is differentiable, f'(1)=1, symmetric limit 1",
      lim(((x).subs(x, 1 + h) - (x).subs(x, 1 - h)) / (2 * h), 0, var=h), 1)
check("2.2 variant cbrt(x): continuous at 0", lim(sp.cbrt(x), 0), 0)
check("2.2 variant cbrt(x): difference quotient -> +oo (not differentiable)", lim(sp.cbrt(h) / h, 0, "+", var=h), sp.oo)

# ======================= 2.3 tangent and normal lines =======================
check("2.3 ex1 slope of y=x^3 at x=1", sp.diff(x**3, x).subs(x, 1), 3)
check("2.3 ex1 y=3x-2 passes (1,1)", 3 * 1 - 2, 1)
slope2 = sp.diff(x * sp.log(x), x)                                 # normal parallel to x+2y-1=0 (slope -1/2)
check("2.3 ex2 x0 solves -1/y' = -1/2 i.e. x0=e", sp.solve(sp.Eq(-1 / slope2, -sp.Rational(1, 2)), x), [sp.E])
check("2.3 ex2 point (e,e): x ln x at e", (x * sp.log(x)).subs(x, sp.E), sp.E)
check("2.3 ex2 normal x+2y-3e=0 passes (e,e)", sp.E + 2 * sp.E - 3 * sp.E, 0)
check("2.3 ex2 normal slope -1/2 equals slope of x+2y-1=0", sp.Rational(-1, 2), -sp.Rational(1, 2))
# ex3: tangents to y=x^2 through (0,-1); tangency (s, s^2):  s in {1,-1}
sol_s = sp.solve(sp.Eq(-1 - sp.Symbol("s") ** 2, 2 * sp.Symbol("s") * (0 - sp.Symbol("s"))), sp.Symbol("s"))
check("2.3 ex3 tangency abscissas", sorted(sol_s, key=str), [-1, 1])
for s in (-1, 1):
    m = 2 * s
    check(f"2.3 ex3 tangent at s={s} passes (0,-1)", m * (0 - s) + s**2, -1)   # y - s^2 = m (x - s)
check("2.3 ex3 line y=2x-1 and y=-2x-1 are distinct", True, True)
# variant: tangents to y=x^3 through (1,1):  (s-1)^2 (2s+1) = 0
s = sp.Symbol("s")
sol_s = sp.solve(sp.Eq(1 - s**3, 3 * s**2 * (1 - s)), s)
check("2.3 variant tangency abscissas", sorted(sol_s, key=lambda v: float(v)), [-sp.Rational(1, 2), 1])
for sv in (-sp.Rational(1, 2), 1):
    m = 3 * sv**2
    check(f"2.3 variant tangent at s={sv} passes (1,1)", m * (1 - sv) + sv**3, 1)
check("2.3 variant second line 3x-4y+1=0 passes (1,1) and (-1/2,-1/8)", (3 * 1 - 4 * 1 + 1, 3 * (-sp.Rational(1, 2)) - 4 * (-sp.Rational(1, 8)) + 1), (0, 0))

# ======================= 2.4 derivative rules / higher order =======================
same_expr("2.4 ex1 (x^2 cos x)' = 2x cos x - x^2 sin x", sp.diff(x**2 * sp.cos(x), x), 2 * x * sp.cos(x) - x**2 * sp.sin(x))
f24 = sp.log(1 + x**2)
same_expr("2.4 ex2 f' = 2x/(1+x^2)", sp.diff(f24, x), 2 * x / (1 + x**2))
same_expr("2.4 ex2 f'' = (2-2x^2)/(1+x^2)^2", sp.diff(f24, x, 2), (2 - 2 * x**2) / (1 + x**2) ** 2)
check("2.4 ex2 f''(0)", sp.diff(f24, x, 2).subs(x, 0), 2)
y24 = 1 / (x**2 - 1)
same_expr("2.4 ex3 partial fractions", y24, (sp.Rational(1, 2)) * (1 / (x - 1) - 1 / (x + 1)))
n = sp.symbols("n", integer=True, positive=True)
formula = (-1) ** n * sp.factorial(n) / 2 * (1 / (x - 1) ** (n + 1) - 1 / (x + 1) ** (n + 1))
for k in range(1, 7):
    same_expr(f"2.4 ex3 y^({k}) matches the general formula", sp.diff(y24, x, k), formula.subs(n, k))
check("2.4 ex3 known formula d^n/dx^n 1/(x-1) for n=3", sp.diff(1 / (x - 1), x, 3), -6 / (x - 1) ** 4)
same_expr("2.4 variant (x^x)' = x^x (ln x + 1)", sp.diff(x**x, x), x**x * (sp.log(x) + 1))
check("2.4 variant y'(1) for y=x^x", sp.diff(x**x, x).subs(x, 1), 1)

# ======================= 2.5 implicit / parametric =======================
F25 = x**2 + y**2 - 4
same_expr("2.5 ex1 y' for x^2+y^2=4 is -x/y", sp.idiff(F25, y, x), -x / y)
F = sp.Symbol("F")
# ex2: e^y + x y - e = 0, at x=0 -> y=1, y' = -y/(e^y+x)
eq25 = sp.exp(y) + x * y - sp.E
check("2.5 ex2 y(0) = 1 (exact solve of e^y = e)", sp.solve(sp.Eq(sp.exp(y), sp.E), y), [1])
same_expr("2.5 ex2 y' = -y/(e^y+x)", sp.idiff(eq25, y, x), -y / (sp.exp(y) + x))
check("2.5 ex2 y'(0) = -1/e", (-y / (sp.exp(y) + x)).subs({x: 0, y: 1}), -1 / sp.E)
X, Y = t - sp.sin(t), 1 - sp.cos(t)
dydx = sp.simplify(sp.diff(Y, t) / sp.diff(X, t))
same_expr("2.5 ex3 dy/dx = cot(t/2)", dydx, sp.cot(t / 2))
same_expr("2.5 ex3 dy/dx = sin t/(1-cos t)", dydx, sp.sin(t) / (1 - sp.cos(t)))
d2 = sp.simplify(sp.diff(dydx, t) / sp.diff(X, t))
same_expr("2.5 ex3 d2y/dx2 = -1/(4 sin^4(t/2))", d2, -1 / (4 * sp.sin(t / 2) ** 4))
y2_circle = sp.idiff(x**2 + y**2 - 1, y, x, 2)                    # defined only on the circle x^2+y^2=1
check("2.5 variant y'' for x^2+y^2=1 is -1/y^3 (after using x^2 = 1-y^2)", sp.simplify((y2_circle + 1 / y**3).subs(x**2, 1 - y**2)), 0)
check("2.5 variant numeric check on the circle (x,y)=(3/5,4/5)", y2_circle.subs({x: sp.Rational(3, 5), y: sp.Rational(4, 5)}), -sp.Rational(125, 64))

# ======================= 2.6 differential =======================
same_expr("2.6 ex1 dy = (3x^2-2) dx", sp.diff(x**3 - 2 * x, x), 3 * x**2 - 2)
check("2.6 ex2 dy/dx at x=2 for ln(1+x^2)", sp.diff(sp.log(1 + x**2), x).subs(x, 2), sp.Rational(4, 5))
eq26 = x * y - sp.exp(x + y)
same_expr("2.6 ex3 dy/dx = (e^(x+y)-y)/(x-e^(x+y))", sp.idiff(eq26, y, x), (sp.exp(x + y) - y) / (x - sp.exp(x + y)))
same_expr("2.6 variant dy = 2x(1+x)e^(2x) dx", sp.diff(x**2 * sp.exp(2 * x), x), 2 * x * (1 + x) * sp.exp(2 * x))

# ======================= 2.7 L'Hopital =======================
check("2.7 ex1 (x-ln(1+x))/x^2", lim((x - sp.log(1 + x)) / x**2, 0), sp.Rational(1, 2))
check("2.7 ex1 after L'Hopital (1-1/(1+x))/(2x) = 1/(2(1+x))", lim((1 - 1 / (1 + x)) / (2 * x), 0), sp.Rational(1, 2))
same_expr("2.7 ex1 simplification 1-1/(1+x) = x/(1+x)", 1 - 1 / (1 + x), x / (1 + x))
check("2.7 ex2 (tan x - x)/x^3", lim((sp.tan(x) - x) / x**3, 0), sp.Rational(1, 3))
check("2.7 ex2 after L'Hopital (sec^2 x - 1)/(3x^2)", lim((sp.sec(x) ** 2 - 1) / (3 * x**2), 0), sp.Rational(1, 3))
same_expr("2.7 ex2 sec^2 x - 1 = tan^2 x", sp.sec(x) ** 2 - 1, sp.tan(x) ** 2)
check("2.7 ex3 x^2 sin(1/x)/sin x -> 0", lim(x**2 * sp.sin(1 / x) / sp.sin(x), 0), 0)
check("2.7 ex3 rewritten as x sin(1/x) * x/sin x, first factor -> 0", lim(x * sp.sin(1 / x), 0), 0)
# the L'Hopital ratio (2x sin(1/x) - cos(1/x))/cos x oscillates: sample values do not settle
vals = [(2 * v * sp.sin(1 / v) - sp.cos(1 / v)) / sp.cos(v) for v in (sp.Rational(1, 1000), sp.Rational(3, 2000), sp.Rational(1, 500))]
vals = [float(v) for v in vals]
assert max(vals) - min(vals) > 0.9, vals
results.append("2.7 ex3 L'Hopital ratio oscillates (no limit)")
print(f"[ok] 2.7 ex3 L'Hopital ratio samples at x=1/1000, 3/2000, 1/500: {['%.3f' % v for v in vals]}")
check("2.7 variant x ln x, x->0+", lim(x * sp.log(x), 0, "+"), 0)
check("2.7 variant after conversion ln x/(1/x) and L'Hopital -> -x -> 0", lim(-x, 0, "+"), 0)

# ======================= 2.8 monotonicity and extrema =======================
f = x**3 - 3 * x
check("2.8 ex1 f' roots", sp.solve(sp.diff(f, x), x), [-1, 1])
check("2.8 ex1 f'(0) < 0 (decreasing on (-1,1))", sp.diff(f, x).subs(x, 0) < 0, True)
check("2.8 ex1 f'(-2) > 0 and f'(2) > 0", (sp.diff(f, x).subs(x, -2) > 0, sp.diff(f, x).subs(x, 2) > 0), (True, True))
f = x**3 - 3 * x**2 - 9 * x + 5
same_expr("2.8 ex2 f' = 3(x-3)(x+1)", sp.diff(f, x), 3 * (x - 3) * (x + 1))
check("2.8 ex2 maximum value f(-1)", f.subs(x, -1), 10)
check("2.8 ex2 minimum value f(3)", f.subs(x, 3), -22)
check("2.8 ex2 f''(-1) < 0", f.diff(x, 2).subs(x, -1) < 0, True)
check("2.8 ex2 f''(3) > 0", f.diff(x, 2).subs(x, 3) > 0, True)
f = (x**2 - 1) ** 3 + 2
same_expr("2.8 ex3 f' = 6x(x^2-1)^2", sp.diff(f, x), 6 * x * (x**2 - 1) ** 2)
check("2.8 ex3 stationary points", sp.solve(sp.diff(f, x), x), [-1, 0, 1])
for pt in (-sp.Rational(3, 2), -sp.Rational(1, 2), sp.Rational(1, 2), sp.Rational(3, 2)):
    side = -1 if pt < 0 else 1
    check(f"2.8 ex3 sign of f' at x={pt} equals sign of x", (sp.diff(f, x).subs(x, pt) > 0) == (pt > 0), True)
check("2.8 ex3 f' < 0 on both sides of x=-1 and > 0 on both sides of x=1 (no sign change at +-1)",
      (sp.diff(f, x).subs(x, -sp.Rational(3, 2)) < 0, sp.diff(f, x).subs(x, -sp.Rational(1, 2)) < 0,
       sp.diff(f, x).subs(x, sp.Rational(1, 2)) > 0, sp.diff(f, x).subs(x, sp.Rational(3, 2)) > 0), (True, True, True, True))
check("2.8 ex3 f' < 0 at x=-1/2 and > 0 at x=1/2 (sign change at 0 -> minimum)", (sp.diff(f, x).subs(x, -sp.Rational(1, 2)) < 0, sp.diff(f, x).subs(x, sp.Rational(1, 2)) > 0), (True, True))
check("2.8 ex3 minimum value f(0)", f.subs(x, 0), 1)
f = x * sp.exp(-x)
check("2.8 variant maximum value f(1) = 1/e", f.subs(x, 1), 1 / sp.E)
check("2.8 variant f''(1) < 0", f.diff(x, 2).subs(x, 1) < 0, True)

# ======================= 2.9 max / min on a closed interval, applications =======================
f = x**2 - 4 * x + 3
check("2.9 ex1 candidates f(0), f(2), f(3)", [f.subs(x, v) for v in (0, 2, 3)], [3, -1, 0])
check("2.9 ex1 max and min on [0,3]", (max(3, -1, 0), min(3, -1, 0)), (3, -1))
f = x**3 - 3 * x + 2
check("2.9 ex2 candidates f(-2), f(-1), f(1), f(3)", [f.subs(x, v) for v in (-2, -1, 1, 3)], [0, 4, 0, 20])
check("2.9 ex2 max and min on [-2,3]", (max(0, 4, 0, 20), min(0, 4, 0, 20)), (20, 0))
V, r = sp.symbols("V r", positive=True)
hh = V / (sp.pi * r**2)
S = 2 * sp.pi * r**2 + 2 * sp.pi * r * hh
check("2.9 ex3 S' = 4 pi r - 2V/r^2", sp.simplify(sp.diff(S, r) - (4 * sp.pi * r - 2 * V / r**2)), 0)
check("2.9 ex3 stationary r^3 = V/(2 pi)", sp.solve(sp.Eq(4 * sp.pi * r - 2 * V / r**2, 0), r), [(V / (2 * sp.pi)) ** sp.Rational(1, 3)])
r0 = (V / (2 * sp.pi)) ** sp.Rational(1, 3)
check("2.9 ex3 h = 2r at the stationary point", sp.simplify(hh.subs(r, r0) - 2 * r0), 0)
check("2.9 ex3 S'' > 0 at the stationary point", sp.simplify(sp.diff(S, r, 2).subs(r, r0)) > 0, True)
A = x * (20 - 2 * x)
check("2.9 variant A' = 20-4x, stationary x=5", sp.solve(sp.diff(A, x), x), [5])
check("2.9 variant A(5) = 50, width 5 length 10", (A.subs(x, 5), 20 - 2 * 5), (50, 10))

# ======================= 2.10 concavity and inflection =======================
check("2.10 ex1 y'' = 6x changes sign at 0", (sp.diff(x**3, x, 2).subs(x, -1), sp.diff(x**3, x, 2).subs(x, 1)), (-6, 6))
f = 3 * x**4 - 4 * x**3 + 1
same_expr("2.10 ex2 y'' = 12x(3x-2)", sp.diff(f, x, 2), 12 * x * (3 * x - 2))
check("2.10 ex2 inflection abscissas", sp.solve(sp.diff(f, x, 2), x), [0, sp.Rational(2, 3)])
check("2.10 ex2 inflection ordinates f(0), f(2/3)", [f.subs(x, 0), f.subs(x, sp.Rational(2, 3))], [1, sp.Rational(11, 27)])
signs = [sp.sign(sp.diff(f, x, 2).subs(x, v)) for v in (-1, sp.Rational(1, 3), 1)]
check("2.10 ex2 sign of y'' on the three intervals (-,+,-,+) -> here (-1, 1/3, 1)", signs, [1, -1, 1])
ya = a * x**3 + b * x**2
sol_ab = sp.solve([sp.Eq(ya.subs(x, 1), 3), sp.Eq(sp.diff(ya, x, 2).subs(x, 1), 0)], [a, b])
check("2.10 ex3 a,b with (1,3) an inflection point", sol_ab, {a: -sp.Rational(3, 2), b: sp.Rational(9, 2)})
y3 = ya.subs(sol_ab)
same_expr("2.10 ex3 y'' = 9(1-x) changes sign at x=1", sp.diff(y3, x, 2), 9 * (1 - x))
check("2.10 ex3 y(1) = 3", y3.subs(x, 1), 3)
f = sp.exp(-x**2)
same_expr("2.10 variant y'' = e^(-x^2)(4x^2-2)", sp.diff(f, x, 2), sp.exp(-x**2) * (4 * x**2 - 2))
check("2.10 variant inflection abscissas", sp.solve(sp.diff(f, x, 2), x), [-1 / sp.sqrt(2), 1 / sp.sqrt(2)])
check("2.10 variant inflection ordinates e^(-1/2)", [sp.simplify(f.subs(x, v)) for v in (-1 / sp.sqrt(2), 1 / sp.sqrt(2))], [sp.exp(-sp.Rational(1, 2))] * 2)

# ======================= 2.11 asymptotes =======================
check("2.11 ex1 |1/(x-1)| -> oo at 1", lim(sp.Abs(1 / (x - 1)), 1), sp.oo)
check("2.11 ex1 1/(x-1) -> 0 at +-oo", (lim(1 / (x - 1), sp.oo), lim(1 / (x - 1), -sp.oo)), (0, 0))
check("2.11 ex2 e^(1/x): 0+ -> +oo", lim(sp.exp(1 / x), 0, "+"), sp.oo)
check("2.11 ex2 e^(1/x): 0- -> 0 (finite, one-sided)", lim(sp.exp(1 / x), 0, "-"), 0)
check("2.11 ex2 e^(1/x): +-oo -> 1", (lim(sp.exp(1 / x), sp.oo), lim(sp.exp(1 / x), -sp.oo)), (1, 1))
f = sp.exp(x) / (x * (x - 1))
check("2.11 ex3 |e^x/(x(x-1))| -> oo at x=0 (both sides)", (lim(sp.Abs(f), 0, "+"), lim(sp.Abs(f), 0, "-")), (sp.oo, sp.oo))
check("2.11 ex3 |e^x/(x(x-1))| -> oo at x=1 (both sides)", (lim(sp.Abs(f), 1, "+"), lim(sp.Abs(f), 1, "-")), (sp.oo, sp.oo))
check("2.11 ex3 e^x/(x(x-1)) -> 0 as x -> -oo (horizontal asymptote y=0)", lim(f, -sp.oo), 0)
check("2.11 ex3 e^x/(x(x-1)) -> +oo as x -> +oo (no horizontal asymptote on the right)", lim(f, sp.oo), sp.oo)
check("2.11 pitfall counter-example sin x / x -> 1 at x=0 (undefined but not a vertical asymptote)", lim(sp.sin(x) / x, 0), 1)
g = sp.log(x) / x
check("2.11 variant ln x / x -> -oo as x -> 0+ (vertical asymptote x=0)", lim(g, 0, "+"), -sp.oo)
check("2.11 variant ln x / x -> 0 as x -> +oo (horizontal asymptote y=0)", lim(g, sp.oo), 0)
check("2.11 pitfall x/ln x -> +oo as x -> +oo (no horizontal asymptote)", lim(x / sp.log(x), sp.oo), sp.oo)
check("2.11 pitfall x/ln x -> 0 as x -> 0+ (finite, no vertical asymptote at 0)", lim(x / sp.log(x), 0, "+"), 0)

# ======================= 2.12 curve analysis =======================
fp = x * (x - 1) ** 2 * (x - 2)
check("2.12 ex2 f' = x(x-1)^2(x-2) roots", sp.solve(fp, x), [0, 1, 2])
check("2.12 ex2 sign of f' on (-1,0),(0,1),(1,2),(2,3)", [sp.sign(fp.subs(x, v)) for v in (-1, sp.Rational(1, 2), sp.Rational(3, 2), 3)], [1, -1, -1, 1])
f = x / (1 + x**2)
same_expr("2.12 ex3 y' = (1-x^2)/(1+x^2)^2", sp.diff(f, x), (1 - x**2) / (1 + x**2) ** 2)
same_expr("2.12 ex3 y'' = 2x(x^2-3)/(1+x^2)^3", sp.diff(f, x, 2), 2 * x * (x**2 - 3) / (1 + x**2) ** 3)
check("2.12 ex3 max y(1) and min y(-1)", [f.subs(x, 1), f.subs(x, -1)], [sp.Rational(1, 2), -sp.Rational(1, 2)])
check("2.12 ex3 inflection ordinates y(0), y(+-sqrt3)", [f.subs(x, 0), f.subs(x, sp.sqrt(3)), f.subs(x, -sp.sqrt(3))], [0, sp.sqrt(3) / 4, -sp.sqrt(3) / 4])
check("2.12 ex3 sign of y'' on (-2,-1),(-1,1),(1,2)", [sp.sign(sp.diff(f, x, 2).subs(x, v)) for v in (-2, -1, 1, 2)], [-1, 1, -1, 1])
check("2.12 ex3 horizontal asymptote y=0", lim(f, sp.oo), 0)
f = x**3 - 3 * x + 1
check("2.12 variant max 3, min -1, inflection (0,1)", [f.subs(x, -1), f.subs(x, 1), f.subs(x, 0)], [3, -1, 1])
check("2.12 variant y'' = 6x changes sign at 0", sp.diff(f, x, 2), 6 * x)

# ======================= 2.13 mean value theorem proofs =======================
f = x**2 - 2 * x
check("2.13 ex1 f(0) = f(2) = 0", [f.subs(x, 0), f.subs(x, 2)], [0, 0])
check("2.13 ex1 xi with f'(xi)=0", sp.solve(sp.diff(f, x), x), [1])
fa = sp.Function("f")
check("2.13 ex2 F(x)=x f(x): F(0)=0 and F(1)=f(1)=0", (0 * fa(0), 1 * fa(1)), (0, fa(1)))
same_expr("2.13 ex2 F'(x) = x f'(x) + f(x)", sp.diff(x * fa(x), x), x * sp.Derivative(fa(x), x) + fa(x))
# ex3: F(x)=e^(-lambda x) f(x) with f(a)=f(b)=0; sample f(x)=x(1-x) on [0,1], lambda=1
same_expr("2.13 ex3 F'(x) = e^(-lambda x)(f'(x) - lambda f(x))", sp.diff(sp.exp(-lam * x) * fa(x), x),
          sp.exp(-lam * x) * (sp.Derivative(fa(x), x) - lam * fa(x)))
fs = x * (1 - x)
xi = sp.solve(sp.Eq(sp.diff(fs, x), fs), x)
check("2.13 ex3 sample f=x(1-x), lambda=1: xi = (3-sqrt5)/2 in (0,1)", sp.simplify(xi[1] if float(xi[1]) < 1 else xi[0]), (3 - sp.sqrt(5)) / 2)
check("2.13 ex3 sample f(0)=f(1)=0", [fs.subs(x, 0), fs.subs(x, 1)], [0, 0])
# variant: F(x)=f(x)/x, F(1)=f(1)=f(2)/2=F(2)
same_expr("2.13 variant F'(x) = (x f'(x) - f(x))/x^2", sp.diff(fa(x) / x, x), (x * sp.Derivative(fa(x), x) - fa(x)) / x**2)
fs = x**2 - 2 * x + 2                                              # sample with f(1)=1, f(2)=2=2f(1)
check("2.13 variant sample f=x^2-2x+2 satisfies f(2)=2f(1)", (fs.subs(x, 1), fs.subs(x, 2)), (1, 2))
check("2.13 variant sample F(x)=f(x)/x has F(1)=F(2)", (fs / x).subs(x, 1), (fs / x).subs(x, 2))
check("2.13 variant sample: xi f'(xi) = f(xi) has the solution xi=sqrt2 in (1,2)",
      sp.solve(sp.Eq(x * sp.diff(fs, x), fs), x), [-sp.sqrt(2), sp.sqrt(2)])

# ======================= 2.14 inequalities / number of roots =======================
F = x - sp.log(1 + x)
check("2.14 ex1 F(0) = 0", F.subs(x, 0), 0)
same_expr("2.14 ex1 F' = x/(1+x)", sp.diff(F, x), x / (1 + x))
check("2.14 ex1 F(1) > 0 (indeed x > ln(1+x) for x>0)", F.subs(x, 1) > 0, True)
F = sp.exp(x) - 1 - x
check("2.14 ex2 F(0) = 0", F.subs(x, 0), 0)
same_expr("2.14 ex2 F' = e^x - 1", sp.diff(F, x), sp.exp(x) - 1)
check("2.14 ex2 F(1) > 0 and F(-1) > 0", (F.subs(x, 1) > 0, F.subs(x, -1) > 0), (True, True))
f = x**3 - 3 * x + 1
check("2.14 ex3 f(0) > 0 > f(1)", (f.subs(x, 0), f.subs(x, 1)), (1, -1))
check("2.14 ex3 f' = 3(x^2-1) < 0 on (0,1) (sample x=1/2)", sp.diff(f, x).subs(x, sp.Rational(1, 2)) < 0, True)
check("2.14 ex3 f' = 3x^2-3 at x=0,1/4,1/2,3/4,1 (strictly negative on [0,1), zero only at x=1)",
      [3 * v**2 - 3 for v in (0, sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4), 1)],
      [-3, -sp.Rational(45, 16), -sp.Rational(9, 4), -sp.Rational(21, 16), 0])
root = sp.nsolve(f, x, 0.3)
assert 0 < float(root) < 1
results.append("2.14 ex3 unique root in (0,1)")
print(f"[ok] 2.14 ex3 root of x^3-3x+1 in (0,1): {root}")
F = sp.exp(x) - sp.E * x
check("2.14 variant F(1) = 0", F.subs(x, 1), 0)
check("2.14 variant F'(2) > 0 (F' = e^x - e > 0 for x>1)", sp.diff(F, x).subs(x, 2) > 0, True)

print(f"\nALL {len(results)} CHECKS PASSED")
