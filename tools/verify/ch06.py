# -*- coding: utf-8 -*-
"""Chapter 6 (ODE) answer verification with SymPy.

Run:  python tools/verify/ch06.py
Every check corresponds to an example / variant / pitfall claim in docs/ch06/*.md.
Layout of each page: 3 examples (difficulty low / medium / high) + 1 collapsible variant.

How ODE answers are verified: the claimed solution is substituted into the equation and
"left side - right side" is simplified to 0; every initial condition is asserted one by one.
For second-order non-homogeneous equations the particular part and the homogeneous part
are asserted separately. Only ASCII is printed (Windows console).
"""
import sympy as sp

x, y, t = sp.symbols("x y t")
C, C1, C2, a, b, p, q = sp.symbols("C C1 C2 a b p q")
r = sp.symbols("r")
results = []


def check(label, got, want):
    """got/want: SymPy expressions (their difference must simplify to 0) or plain Python values."""
    if isinstance(got, sp.Basic) and isinstance(want, sp.Basic):
        same = sp.simplify(got - want) == 0
    else:
        same = got == want
    assert same, f"{label}: got {got}, want {want}"
    results.append(label)
    print(f"[ok] {label} = {got}")


def dy(f, n=1):
    return sp.diff(f, x, n)


def resid(f, pcoef, qcoef, rhs):
    """Residual of f in the equation  y'' + p y' + q y = rhs  (not simplified)."""
    return sp.diff(f, x, 2) + pcoef * sp.diff(f, x) + qcoef * f - rhs


def wron(f, g):
    """Wronskian of two functions of x (nonzero => linearly independent)."""
    return sp.simplify(sp.Matrix([[f, g], [dy(f), dy(g)]]).det())


def nconst(f, var=x):
    """Number of arbitrary constants appearing in f (var is the independent variable; pi etc. do not count)."""
    return len({s for s in f.free_symbols if s != var and not isinstance(s, sp.NumberSymbol)})


def disc(pa, qa):
    return pa**2 - 4 * qa


# ======================= 6.1 concepts: order / solution / general / particular =======================
Y = sp.Function("Y")


def ode_order(expr):
    """Order of the highest Derivative appearing in expr."""
    return max(sum(n for (_, n) in d.variable_count) for d in sp.preorder_traversal(expr) if isinstance(d, sp.Derivative))


# ex1 (low, choice): order of  y''' - x (y'')^2 + y = 0   ->  3 (the square does not count)
e61 = sp.diff(Y(x), x, 3) - x * sp.diff(Y(x), x, 2) ** 2 + Y(x)
orders = sorted({sum(n for (_, n) in d.variable_count) for d in sp.preorder_traversal(e61)
                 if isinstance(d, sp.Derivative)})
check("6.1 ex1 orders of the derivatives that appear in the equation", orders, [2, 3])
check("6.1 ex1 order of the equation = order of the highest derivative", ode_order(e61), 3)
# section 2: illustrative equations  y' = 2x (first order),  y'' - 5y' + 6y = 0 (second order)
check("6.1 section: y' = 2x is first order", ode_order(sp.diff(Y(x), x) - 2 * x), 1)
check("6.1 section: y'' - 5y' + 6y = 0 is second order", ode_order(sp.diff(Y(x), x, 2) - 5 * sp.diff(Y(x), x) + 6 * Y(x)), 2)
r1, r2 = sp.symbols("r1 r2")
check("6.1 section: (r - r1)(r - r2) = r^2 - (r1 + r2) r + r1 r2", sp.expand((r - r1) * (r - r2)),
      r**2 - (r1 + r2) * r + r1 * r2)

# ex2 (medium, choice): general solution of y'' - y = 0
opts = [
    ("A", C * sp.exp(x)),
    ("B", C1 * sp.exp(x) + C2 * sp.exp(-x)),
    ("C", sp.exp(x) + sp.exp(-x)),
    ("D", C1 * sp.exp(x) + C2 * sp.exp(x)),
]
for name, f in opts:
    check(f"6.1 ex2 option {name}: is a solution of y'' - y = 0", sp.simplify(dy(f, 2) - f), 0)
check("6.1 ex2 option A: number of arbitrary constants", nconst(opts[0][1]), 1)
check("6.1 ex2 option B: number of arbitrary constants", nconst(opts[1][1]), 2)
check("6.1 ex2 option C: number of arbitrary constants", nconst(opts[2][1]), 0)
check("6.1 ex2 option B: e^x and e^-x are linearly independent (Wronskian -2)", wron(sp.exp(x), sp.exp(-x)), -2)
check("6.1 ex2 option B: e^x / e^-x = e^{2x} is not a constant", sp.simplify(sp.exp(x) / sp.exp(-x)), sp.exp(2 * x))
check("6.1 ex2 option D: e^x and e^x are linearly dependent (Wronskian 0)", wron(sp.exp(x), sp.exp(x)), 0)
check("6.1 ex2 option D collapses to (C1+C2) e^x, i.e. only 1 independent constant",
      sp.simplify(opts[3][1] - (C1 + C2) * sp.exp(x)), 0)

# ex3 (high, fill-in): general solution y = C1 e^{-x} + C2 e^{3x}  ->  y'' - 2y' - 3y = 0
f63 = C1 * sp.exp(-x) + C2 * sp.exp(3 * x)
check("6.1 ex3 y'", dy(f63), -C1 * sp.exp(-x) + 3 * C2 * sp.exp(3 * x))
check("6.1 ex3 y''", dy(f63, 2), C1 * sp.exp(-x) + 9 * C2 * sp.exp(3 * x))
check("6.1 ex3 y'' + p y' + q y grouped by e^{-x} and e^{3x}", sp.expand(resid(f63, p, q, 0)),
      (1 - p + q) * C1 * sp.exp(-x) + (9 + 3 * p + q) * C2 * sp.exp(3 * x))
check("6.1 ex3 subtracting the two equations gives 8 + 4p = 0", (9 + 3 * p + q) - (1 - p + q), 8 + 4 * p)
check("6.1 ex3 solve p, q", sp.solve([sp.Eq(1 - p + q, 0), sp.Eq(9 + 3 * p + q, 0)], [p, q], dict=True),
      [{p: -2, q: -3}])
check("6.1 ex3 answer: y = C1 e^{-x} + C2 e^{3x} satisfies y'' - 2y' - 3y = 0", sp.simplify(resid(f63, -2, -3, 0)), 0)
check("6.1 ex3 shortcut: roots of r^2 - 2r - 3 = 0", sp.solve(r**2 - 2 * r - 3, r), [-1, 3])
check("6.1 ex3 shortcut: (r+1)(r-3) expanded", sp.expand((r + 1) * (r - 3)), r**2 - 2 * r - 3)
# pitfall 3: wrong roots 1 and 3 give y'' - 4y' + 3y = 0, of which e^{-x} is NOT a solution
check("6.1 ex3 pitfall: (r-1)(r-3) expanded", sp.expand((r - 1) * (r - 3)), r**2 - 4 * r + 3)
check("6.1 ex3 pitfall: e^{-x} substituted into y'' - 4y' + 3y gives 8 e^{-x}",
      sp.simplify(resid(sp.exp(-x), -4, 3, 0)), 8 * sp.exp(-x))

# variant: general solution y = (C1 + C2 x) e^{2x}  ->  y'' - 4y' + 4y = 0
f1v = (C1 + C2 * x) * sp.exp(2 * x)
lv1 = sp.expand(resid(f1v, p, q, 0) / sp.exp(2 * x))
check("6.1 variant coefficient of x: C2 (2p + q + 4)", sp.expand(lv1).coeff(x, 1), C2 * (2 * p + q + 4))
check("6.1 variant constant term: C1 (2p + q + 4) + C2 (p + 4)", sp.expand(lv1).coeff(x, 0),
      C1 * (2 * p + q + 4) + C2 * (p + 4))
check("6.1 variant solve p, q", sp.solve([sp.Eq(2 * p + q + 4, 0), sp.Eq(p + 4, 0)], [p, q], dict=True),
      [{p: -4, q: 4}])
check("6.1 variant answer: y = (C1+C2 x) e^{2x} satisfies y'' - 4y' + 4y = 0", sp.simplify(resid(f1v, -4, 4, 0)), 0)
check("6.1 variant r = 2 is a double root of r^2 - 4r + 4 = 0 (discriminant 0)", disc(-4, 4), 0)
check("6.1 variant e^{2x} and x e^{2x} are linearly independent", wron(sp.exp(2 * x), x * sp.exp(2 * x)), sp.exp(4 * x))

# ======================= 6.2 separable equations =======================
# ex1 (low): y' = e^{x-y}  ->  y = ln(e^x + C)
f = sp.log(sp.exp(x) + C)
check("6.2 ex1 answer satisfies y' = e^{x-y}", sp.simplify(dy(f) - sp.exp(x - f)), 0)
check("6.2 ex1 intermediate: e^y - e^x is a constant", sp.simplify(sp.diff(sp.exp(f) - sp.exp(x), x)), 0)
check("6.2 ex1 integral: antiderivative of e^y is e^y", sp.integrate(sp.exp(y), y), sp.exp(y))
# pitfall 1: writing e^y = e^{x+C} gives y = x + C, for which y' = 1 but e^{x-y} = e^{-C}
fw = x + C
check("6.2 ex1 pitfall: for y = x + C, y' - e^{x-y} = 1 - e^{-C}", sp.simplify(dy(fw) - sp.exp(x - fw)), 1 - sp.exp(-C))

# ex2 (medium): y' = x/y, y(0) = 1  ->  y = sqrt(1 + x^2)
f = sp.sqrt(1 + x**2)
check("6.2 ex2 answer satisfies y' = x/y", sp.simplify(dy(f) - x / f), 0)
check("6.2 ex2 initial condition y(0)", f.subs(x, 0), 1)
check("6.2 ex2 intermediate: y^2 - x^2 = C with C = 1", sp.simplify(f**2 - x**2), 1)
# pitfall 2: the negative branch also solves the ODE but violates the initial condition
g = -sp.sqrt(1 + x**2)
check("6.2 ex2 pitfall: negative branch satisfies the ODE", sp.simplify(dy(g) - x / g), 0)
check("6.2 ex2 pitfall: negative branch at x = 0 equals -1 (not 1)", g.subs(x, 0), -1)

# ex3 (high): cos y dx + (1+e^{-x}) sin y dy = 0, y(0) = pi/3  ->  cos y = (e^x + 1)/4
f = sp.acos((sp.exp(x) + 1) / 4)
check("6.2 ex3 answer: cos y + (1+e^{-x}) sin y y' = 0", sp.simplify(sp.cos(f) + (1 + sp.exp(-x)) * sp.sin(f) * dy(f)), 0)
check("6.2 ex3 initial condition y(0) = pi/3", sp.simplify(f.subs(x, 0)), sp.pi / 3)
check("6.2 ex3 integral: d/dx ln(e^x + 1) equals 1/(1+e^{-x})", sp.simplify(sp.diff(sp.log(sp.exp(x) + 1), x) - 1 / (1 + sp.exp(-x))), 0)
check("6.2 ex3 integral: d/dy (-ln cos y) = tan y", sp.simplify(sp.diff(-sp.log(sp.cos(y)), y) - sp.tan(y)), 0)
check("6.2 ex3 constant C = cos(pi/3) / (1 + 1)", sp.cos(sp.pi / 3) / 2, sp.Rational(1, 4))
fg = sp.acos(C * (sp.exp(x) + 1))
check("6.2 ex3 intermediate: general solution cos y = C (e^x + 1) satisfies the equation",
      sp.simplify(sp.cos(fg) + (1 + sp.exp(-x)) * sp.sin(fg) * dy(fg)), 0)
# pitfall 3: the antiderivative of 1/(1+e^{-x}) is NOT ln(1+e^{-x})
check("6.2 ex3 pitfall: d/dx ln(1+e^{-x}) = -1/(e^x + 1)", sp.simplify(sp.diff(sp.log(1 + sp.exp(-x)), x)),
      -1 / (sp.exp(x) + 1))
check("6.2 ex3 pitfall: 1/(1+e^{-x}) - d/dx ln(1+e^{-x}) = 1 (not 0)",
      sp.simplify(1 / (1 + sp.exp(-x)) - sp.diff(sp.log(1 + sp.exp(-x)), x)), 1)

# variant: y' = e^{2x-y}, y(0) = 0  ->  y = ln((e^{2x} + 1)/2)
f = sp.log((sp.exp(2 * x) + 1) / 2)
check("6.2 variant answer satisfies y' = e^{2x-y}", sp.simplify(dy(f) - sp.exp(2 * x - f)), 0)
check("6.2 variant initial condition y(0)", sp.simplify(f.subs(x, 0)), 0)
check("6.2 variant intermediate: e^y - e^{2x}/2 is the constant 1/2", sp.simplify(sp.exp(f) - sp.exp(2 * x) / 2), sp.Rational(1, 2))

# ======================= 6.3 homogeneous equations =======================
# positive symbols so that ln(y/x) simplifications are valid (initial points are x = 1)
xp = sp.symbols("x", positive=True)
u = sp.symbols("u", positive=True)

# ex1 (low): y' = y/x + tan(y/x)  ->  sin(y/x) = Cx, i.e. y = x arcsin(Cx)
f = xp * sp.asin(C * xp)
check("6.3 ex1 answer y = x arcsin(Cx) satisfies y' = y/x + tan(y/x)",
      sp.simplify(sp.diff(f, xp) - (f / xp + sp.tan(f / xp))), 0)
check("6.3 ex1 answer rewritten: sin(y/x) = Cx", sp.simplify(sp.sin(f / xp) - C * xp), 0)
check("6.3 ex1 product rule: y' = u + x u' for u = y/x", sp.simplify(sp.diff(f, xp) - f / xp - xp * sp.diff(f / xp, xp)), 0)
check("6.3 ex1 integral: d/du ln(sin u) = cot u", sp.simplify(sp.diff(sp.log(sp.sin(u)), u) - sp.cot(u)), 0)
check("6.3 ex1 simplification used: tan(arcsin u) = u / sqrt(1 - u^2)", sp.simplify(sp.tan(sp.asin(u))), u / sp.sqrt(1 - u**2))
# pitfall 1 (ex1): taking y' = u leaves tan u = 0, i.e. only y = k pi x, which is not a general solution
g = sp.pi * xp
check("6.3 ex1 pitfall: y = pi x solves the equation but carries no arbitrary constant",
      (sp.simplify(sp.diff(g, xp) - (g / xp + sp.tan(g / xp))), nconst(g, xp)), (0, 0))

# ex2 (medium): x y' = y (1 + ln(y/x)), y(1) = e^2  ->  y = x e^{2x}
f = xp * sp.exp(2 * xp)
check("6.3 ex2 ln(y/x) = ln e^{2x} = 2x", sp.simplify(sp.expand_log(sp.log(f / xp), force=True)), 2 * xp)
check("6.3 ex2 answer satisfies x y' = y (1 + ln(y/x))",
      sp.simplify(xp * sp.diff(f, xp) - f * (1 + sp.expand_log(sp.log(f / xp), force=True))), 0)
check("6.3 ex2 initial condition y(1) = e^2", sp.simplify(f.subs(xp, 1) - sp.exp(2)), 0)
Cg = sp.symbols("Cg", real=True)
fg = xp * sp.exp(Cg * xp)
check("6.3 ex2 general solution y = x e^{Cx} satisfies the equation",
      sp.simplify(xp * sp.diff(fg, xp) - fg * (1 + sp.expand_log(sp.log(fg / xp), force=True))), 0)
check("6.3 ex2 intermediate: ln(y/x) = Cx", sp.simplify(sp.expand_log(sp.log(fg / xp), force=True) - Cg * xp), 0)
check("6.3 ex2 constant C from e^2 = e^C", sp.solve(sp.Eq(sp.exp(2), sp.exp(Cg)), Cg), [2])
check("6.3 ex2 integral: d/du ln(ln u) = 1/(u ln u)", sp.simplify(sp.diff(sp.log(sp.log(u)), u) - 1 / (u * sp.log(u))), 0)
# pitfall 3: dropping one logarithm layer gives u = Cx, i.e. y = C x^2, which is not a solution
Cp = sp.symbols("Cp", positive=True)
g = Cp * xp**2
check("6.3 ex2 pitfall: for y = C x^2, x y' - y(1 + ln(y/x)) = C x^2 (1 - ln(Cx))",
      sp.simplify(xp * sp.diff(g, xp) - g * (1 + sp.expand_log(sp.log(g / xp), force=True))),
      Cp * xp**2 * (1 - sp.log(Cp * xp)))

# ex3 (high): (x^2 + y^2) dx - x y dy = 0, y(1) = 2  ->  y^2 = 2 x^2 (ln x + 2), y > 0
f = xp * sp.sqrt(2 * sp.log(xp) + 4)
check("6.3 ex3 answer satisfies y' = (x^2 + y^2)/(xy)", sp.simplify(sp.diff(f, xp) - (xp**2 + f**2) / (xp * f)), 0)
check("6.3 ex3 initial condition y(1) = 2", f.subs(xp, 1), 2)
uu = f / xp
check("6.3 ex3 intermediate: u^2/2 - ln x = C with C = 2", sp.simplify(uu**2 / 2 - sp.log(xp)), 2)
check("6.3 ex3 answer squared: y^2 = 2 x^2 (ln x + 2)", sp.expand(f**2), 2 * xp**2 * (sp.log(xp) + 2))
# pitfall 1: y' is u + x u', not u
check("6.3 ex3 pitfall: y' - u = x u' = 1/sqrt(2 ln x + 4) (so y' is not u)",
      sp.simplify(sp.diff(f, xp) - uu), 1 / sp.sqrt(2 * sp.log(xp) + 4))
check("6.3 ex3 pitfall: u = 1/u + u (i.e. 1/u = 0) has no solution", sp.solve(u - 1 / u - u, u), [])
# pitfall 2: integrating "dx with y constant, dy with x constant" gives x^3/3 + x y^2/2 = C, not constant
gw = xp**3 / 3 + xp * f**2 / 2
check("6.3 ex3 pitfall: x^3/3 + x y^2/2 along the true solution = x^3 (ln x + 7/3)",
      sp.simplify(gw), xp**3 * (sp.log(xp) + sp.Rational(7, 3)))
check("6.3 ex3 pitfall: its derivative is x^2 (3 ln x + 8), not 0", sp.simplify(sp.diff(gw, xp)), xp**2 * (3 * sp.log(xp) + 8))

# variant: y' = (x+y)/(x-y)  ->  arctan(y/x) - ln(x^2 + y^2)/2 = C
X, yy = sp.symbols("X Y", positive=True)
slope = (X + yy) / (X - yy)
F = sp.atan(yy / X) - sp.log(X**2 + yy**2) / 2
check("6.3 variant: d/dx [arctan(y/x) - ln(x^2+y^2)/2] along the equation = 0",
      sp.simplify(sp.diff(F, X) + sp.diff(F, yy) * slope), 0)
U = yy / X
F1 = sp.atan(U) - sp.log(1 + U**2) / 2 - sp.log(X)
check("6.3 variant: intermediate form arctan u - ln(1+u^2)/2 - ln x is constant along the equation",
      sp.simplify(sp.diff(F1, X) + sp.diff(F1, yy) * slope), 0)
check("6.3 variant: intermediate form equals the final answer for x > 0", sp.simplify(F1 - F), 0)
check("6.3 variant: after substitution x u' = (1+u)/(1-u) - u = (1+u^2)/(1-u)", sp.simplify((1 + U) / (1 - U) - U), (1 + U**2) / (1 - U))
check("6.3 variant: antiderivative of (1-u)/(1+u^2) du", sp.integrate((1 - u) / (1 + u**2), u), sp.atan(u) - sp.log(u**2 + 1) / 2)

# ======================= 6.4 first-order linear equations =======================
Yf = sp.Function("Yf")
# section 4/5: product-rule identities used to recognise the left side
check("6.4 section: x y' + y = (x y)'", sp.simplify(x * sp.diff(Yf(x), x) + Yf(x) - sp.diff(x * Yf(x), x)), 0)
check("6.4 section: x y' - y = x^2 (y/x)'", sp.simplify(x * sp.diff(Yf(x), x) - Yf(x) - x**2 * sp.diff(Yf(x) / x, x)), 0)
# section 3: the general-solution formula satisfies y' + P y = Q
#   M(x) = exp(int P dx), so M' = P M ;  G(x) = int Q M dx, so G' = Q M ;  y = (G + C)/M
Pf, Qf, Mf, Gf = sp.Function("P"), sp.Function("Q"), sp.Function("M"), sp.Function("G")
yf = (Gf(x) + C) / Mf(x)
res_formula = sp.diff(yf, x) + Pf(x) * yf - Qf(x)
res_formula = res_formula.subs(sp.Derivative(Gf(x), x), Qf(x) * Mf(x)).subs(sp.Derivative(Mf(x), x), Pf(x) * Mf(x))
check("6.4 section: the formula y = e^{-int P}[int Q e^{int P} dx + C] satisfies y' + P y = Q", sp.simplify(res_formula), 0)
# section 4: constant variation  y = C(x) e^{-int P dx}  gives  y' + P y = C'(x) e^{-int P dx}
Cf = sp.Function("C")
y_cv = Cf(x) / Mf(x)
res_cv = sp.diff(y_cv, x) + Pf(x) * y_cv
res_cv = res_cv.subs(sp.Derivative(Mf(x), x), Pf(x) * Mf(x))
check("6.4 section: constant variation, y' + P y = C'(x) / M  (the C(x) terms cancel)",
      sp.simplify(res_cv), sp.Derivative(Cf(x), x) / Mf(x))

# ex1 (low): y' + y = e^{-x}  ->  y = (x + C) e^{-x}
f = (x + C) * sp.exp(-x)
check("6.4 ex1 answer satisfies y' + y = e^{-x}", sp.simplify(dy(f) + f - sp.exp(-x)), 0)
check("6.4 ex1 after multiplying by e^x: (e^x y)' = 1", sp.simplify(dy(sp.exp(x) * f) - 1), 0)
check("6.4 ex1 homogeneous part C e^{-x} solves y' + y = 0", sp.simplify(dy(C * sp.exp(-x)) + C * sp.exp(-x)), 0)
check("6.4 ex1 particular part x e^{-x} solves y' + y = e^{-x}", sp.simplify(dy(x * sp.exp(-x)) + x * sp.exp(-x) - sp.exp(-x)), 0)
# pitfall 1: forgetting to multiply the right-hand side by e^x gives y = C e^{-x} - e^{-2x}
fw = C * sp.exp(-x) - sp.exp(-2 * x)
check("6.4 ex1 pitfall: y = C e^{-x} - e^{-2x} put into y' + y gives e^{-2x} (not e^{-x})", sp.simplify(dy(fw) + fw), sp.exp(-2 * x))

# ex2 (medium): y' - y/x = x sin x, y(pi) = pi  ->  y = -x cos x
f = -xp * sp.cos(xp)
check("6.4 ex2 answer satisfies y' - y/x = x sin x", sp.simplify(sp.diff(f, xp) - f / xp - xp * sp.sin(xp)), 0)
check("6.4 ex2 initial condition y(pi) = pi", sp.simplify(f.subs(xp, sp.pi)), sp.pi)
check("6.4 ex2 after multiplying by 1/x: (y/x)' = sin x", sp.simplify(sp.diff(f / xp, xp) - sp.sin(xp)), 0)
check("6.4 ex2 intermediate: y/x + cos x is the constant C = 0", sp.simplify(f / xp + sp.cos(xp)), 0)
check("6.4 ex2 integrating factor exp(int -1/x dx) = 1/x", sp.simplify(sp.exp(sp.integrate(-1 / xp, xp))), 1 / xp)
check("6.4 ex2 constant C from 1 = -cos(pi) + C", sp.solve(sp.Eq(1, -sp.cos(sp.pi) + C), C), [0])
# pitfall 2: with the wrong sign (P = 1/x) the left side x y' - y is not (xy)'
check("6.4 ex2 pitfall: (x y' - y) - (x y)' = -2y",
      sp.simplify(xp * sp.diff(Yf(xp), xp) - Yf(xp) - sp.diff(xp * Yf(xp), xp)), -2 * Yf(xp))

# ex3 (high): y dx + (x - y^3) dy = 0  ->  x = y^3/4 + C/y
yv = sp.symbols("yv", nonzero=True)
fx = yv**3 / 4 + C / yv
check("6.4 ex3 answer satisfies dx/dy + x/y = y^2", sp.simplify(sp.diff(fx, yv) + fx / yv - yv**2), 0)
check("6.4 ex3 answer satisfies dx/dy = (y^3 - x)/y (the original differential form)",
      sp.simplify(sp.diff(fx, yv) - (yv**3 - fx) / yv), 0)
check("6.4 ex3 after multiplying by y: d(xy)/dy = y^3", sp.simplify(sp.diff(fx * yv, yv) - yv**3), 0)
check("6.4 ex3 intermediate: x y - y^4/4 is the constant", sp.simplify(sp.diff(fx * yv - yv**4 / 4, yv)), 0)
check("6.4 ex3 integral: antiderivative of y^3 is y^4/4", sp.integrate(yv**3, yv), yv**4 / 4)

# variant: (x^2 - 1) y' + 2 x y = cos x, y(0) = 1  ->  y = (sin x - 1)/(x^2 - 1)
f = (sp.sin(x) - 1) / (x**2 - 1)
check("6.4 variant answer satisfies (x^2-1) y' + 2 x y = cos x",
      sp.simplify((x**2 - 1) * dy(f) + 2 * x * f - sp.cos(x)), 0)
check("6.4 variant initial condition y(0) = 1", f.subs(x, 0), 1)
check("6.4 variant after multiplying by (x^2 - 1): [(x^2-1) y]' = cos x", sp.simplify(dy((x**2 - 1) * f) - sp.cos(x)), 0)
check("6.4 variant integral of P dx: int 2x/(x^2-1) dx = ln(x^2 - 1)", sp.simplify(sp.integrate(2 * x / (x**2 - 1), x)), sp.log(x**2 - 1))
check("6.4 variant constant C from (x^2-1) y = sin x + C at x = 0", sp.solve(sp.Eq((x**2 - 1) * f, sp.sin(x) + C), C), [-1])

# ======================= 6.5 applications =======================
# section 2: intercepts of the tangent line at (x0, y0) with slope s
X0, Y0, S, Xt = sp.symbols("X0 Y0 S Xt")
Tt = Y0 + S * (Xt - X0)
check("6.5 section: y-intercept of the tangent line is y0 - x0*s", Tt.subs(Xt, 0), Y0 - S * X0)
check("6.5 section: x-intercept of the tangent line is x0 - y0/s", sp.solve(sp.Eq(Tt, 0), Xt), [X0 - Y0 / S])

# ex1 (low): curve through (0,1) with slope 2xy  ->  y = e^{x^2}
f = sp.exp(x**2)
check("6.5 ex1 answer: y' = 2 x y", sp.simplify(dy(f) - 2 * x * f), 0)
check("6.5 ex1 answer passes through (0, 1)", f.subs(x, 0), 1)
check("6.5 ex1 slope relation at x = 1: y'(1) = 2 * 1 * y(1)", sp.simplify(dy(f).subs(x, 1) - 2 * f.subs(x, 1)), 0)
fg = C * sp.exp(x**2)
check("6.5 ex1 general solution y = C e^{x^2} satisfies y' = 2xy", sp.simplify(dy(fg) - 2 * x * fg), 0)
check("6.5 ex1 intermediate: ln y = x^2 (the constant C1 is 0 for the answer)",
      sp.simplify(sp.expand_log(sp.log(f), force=True) - x**2), 0)
check("6.5 ex1 constant C from y(0) = 1", sp.solve(sp.Eq(fg.subs(x, 0), 1), C), [1])

# ex2 (medium): tangent intercept on the y-axis equals x^2, through (1,1)  ->  y = 2x - x^2
f = 2 * x - x**2
check("6.5 ex2 answer satisfies y - x y' = x^2", sp.simplify(f - x * dy(f) - x**2), 0)
check("6.5 ex2 answer passes through (1, 1)", f.subs(x, 1), 1)
intercepts = []
for xv in (sp.Rational(1, 2), 1, 2, 3):
    tangent = f.subs(x, xv) + dy(f).subs(x, xv) * (Xt - xv)  # tangent line at (x0, y0)
    intercepts.append(sp.simplify(tangent.subs(Xt, 0) - xv**2))
check("6.5 ex2 geometric check: (y-intercept of the tangent) - x0^2 at x0 = 1/2, 1, 2, 3", intercepts, [0, 0, 0, 0])
fg = x * (C - x)
check("6.5 ex2 general solution y = x(C - x) satisfies y - x y' = x^2", sp.simplify(fg - x * dy(fg) - x**2), 0)
check("6.5 ex2 after multiplying by 1/x: (y/x)' = -1", sp.simplify(dy(fg / x) + 1), 0)
check("6.5 ex2 constant C from y(1) = 1", sp.solve(sp.Eq(fg.subs(x, 1), 1), C), [2])
# pitfall 2: wrong sign y + x y' = x^2 leads to y = (x^3 + 2)/(3x), whose tangent intercept at x = 2 is -2/3
fw = (x**3 + 2) / (3 * x)
check("6.5 ex2 pitfall: y = (x^3+2)/(3x) satisfies the wrong equation y + x y' = x^2 and passes (1,1)",
      (sp.simplify(fw + x * dy(fw) - x**2), sp.simplify(fw.subs(x, 1))), (0, 1))
check("6.5 ex2 pitfall: its tangent intercept at x = 2 is -2/3, not 4", sp.simplify((fw - x * dy(fw)).subs(x, 2)), -sp.Rational(2, 3))

# ex3 (high): f(x) = e^x + int_0^x f(t) dt  ->  f(x) = (x + 1) e^x
f = (x + 1) * sp.exp(x)
ft = (t + 1) * sp.exp(t)
check("6.5 ex3 int_0^x f(t) dt = x e^x", sp.simplify(sp.integrate(ft, (t, 0, x))), x * sp.exp(x))
check("6.5 ex3 answer satisfies the integral equation f = e^x + int_0^x f",
      sp.simplify(f - sp.exp(x) - sp.integrate(ft, (t, 0, x))), 0)
check("6.5 ex3 ODE f' - f = e^x", sp.simplify(dy(f) - f - sp.exp(x)), 0)
check("6.5 ex3 hidden initial condition f(0) = e^0 = 1", f.subs(x, 0), 1)
check("6.5 ex3 after multiplying by e^{-x}: (e^{-x} f)' = 1", sp.simplify(dy(sp.exp(-x) * f) - 1), 0)
check("6.5 ex3 general solution f = (x + C) e^x solves f' - f = e^x",
      sp.simplify(dy((x + C) * sp.exp(x)) - (x + C) * sp.exp(x) - sp.exp(x)), 0)
# pitfall 3: with C != 1 the general solution does not satisfy the integral equation
ftg = (t + C) * sp.exp(t)
check("6.5 ex3 pitfall: (x + C) e^x - int_0^x (t + C) e^t dt - e^x = C - 1",
      sp.simplify((x + C) * sp.exp(x) - sp.integrate(ftg, (t, 0, x)) - sp.exp(x)), C - 1)

# variant: cooling  dT/dt = -k (T - 20), T(0) = 80, T(10) = 40
k = sp.symbols("k", positive=True)
check("6.5 variant k from 60 e^{-10k} = 20", sp.simplify(sp.solve(sp.Eq(60 * sp.exp(-10 * k), 20), k)[0]), sp.log(3) / 10)
kv = sp.log(3) / 10
T = 20 + 60 * sp.exp(-kv * t)
check("6.5 variant answer satisfies dT/dt = -k (T - 20) with k = ln3/10", sp.simplify(sp.diff(T, t) + kv * (T - 20)), 0)
check("6.5 variant cooling speed -T' equals k (T - 20)", sp.simplify(-sp.diff(T, t) - kv * (T - 20)), 0)
check("6.5 variant T(0) = 80", T.subs(t, 0), 80)
check("6.5 variant T(10) = 40", sp.simplify(T.subs(t, 10)), 40)
check("6.5 variant general solution T - 20 = C e^{-kt} with C = 60", sp.simplify(T - 20 - 60 * sp.exp(-kv * t)), 0)

# ======================= 6.6 second-order homogeneous =======================
# section 3: when Delta < 0 the roots are alpha +- beta i with alpha = -p/2, beta = sqrt(4q - p^2)/2
Dp = sp.symbols("Dp", positive=True)  # Dp stands for 4q - p^2 > 0
check("6.6 section: sqrt(p^2 - 4q) = i sqrt(4q - p^2) when 4q - p^2 > 0", sp.simplify(sp.sqrt(-Dp)), sp.I * sp.sqrt(Dp))
check("6.6 section: roots of r^2 + pr + q = 0 are -p/2 +- sqrt(p^2 - 4q)/2", sp.solve(r**2 + p * r + q, r),
      [-p / 2 - sp.sqrt(p**2 - 4 * q) / 2, -p / 2 + sp.sqrt(p**2 - 4 * q) / 2])

# ex1 (low): y'' - 5 y' + 6 y = 0  ->  y = C1 e^{2x} + C2 e^{3x}
check("6.6 ex1 characteristic roots", sp.solve(r**2 - 5 * r + 6, r), [2, 3])
check("6.6 ex1 discriminant", disc(-5, 6), 1)
f = C1 * sp.exp(2 * x) + C2 * sp.exp(3 * x)
check("6.6 ex1 answer satisfies y'' - 5y' + 6y = 0", sp.simplify(resid(f, -5, 6, 0)), 0)
check("6.6 ex1 e^{2x} and e^{3x} are linearly independent", wron(sp.exp(2 * x), sp.exp(3 * x)), sp.exp(5 * x))
# pitfall 1: wrong signs r^2 + 5r + 6 = 0 give r = -2, -3, but e^{-2x} is not a solution
check("6.6 ex1 pitfall: roots of the wrong characteristic equation r^2 + 5r + 6 = 0", sp.solve(r**2 + 5 * r + 6, r), [-3, -2])
check("6.6 ex1 pitfall: e^{-2x} put into y'' - 5y' + 6y gives 20 e^{-2x}", sp.simplify(resid(sp.exp(-2 * x), -5, 6, 0)), 20 * sp.exp(-2 * x))

# ex2 (medium): y'' + 2 y' + 5 y = 0  ->  y = e^{-x} (C1 cos 2x + C2 sin 2x)
check("6.6 ex2 characteristic roots", sp.solve(r**2 + 2 * r + 5, r), [-1 - 2 * sp.I, -1 + 2 * sp.I])
check("6.6 ex2 discriminant", disc(2, 5), -16)
f = sp.exp(-x) * (C1 * sp.cos(2 * x) + C2 * sp.sin(2 * x))
check("6.6 ex2 answer satisfies y'' + 2y' + 5y = 0", sp.simplify(resid(f, 2, 5, 0)), 0)
check("6.6 ex2 e^{-x} cos 2x and e^{-x} sin 2x are linearly independent",
      wron(sp.exp(-x) * sp.cos(2 * x), sp.exp(-x) * sp.sin(2 * x)), 2 * sp.exp(-2 * x))
# pitfall 2: dropping e^{-x}
check("6.6 ex2 pitfall: cos 2x put into y'' + 2y' + 5y gives cos 2x - 4 sin 2x",
      sp.simplify(resid(sp.cos(2 * x), 2, 5, 0)), sp.cos(2 * x) - 4 * sp.sin(2 * x))
check("6.6 ex2 pitfall: cos 2x - 4 sin 2x is not the zero function", bool(sp.simplify(sp.cos(2 * x) - 4 * sp.sin(2 * x)) != 0), True)

# ex3 (high): y'' - 4 y' + 4 y = 0, y(0) = 1, y'(0) = 1  ->  y = (1 - x) e^{2x}
check("6.6 ex3 characteristic roots (double root)", sp.solve(r**2 - 4 * r + 4, r), [2])
check("6.6 ex3 discriminant", disc(-4, 4), 0)
check("6.6 ex3 (r-2)^2 expanded", sp.expand((r - 2) ** 2), r**2 - 4 * r + 4)
g = (C1 + C2 * x) * sp.exp(2 * x)
check("6.6 ex3 general solution satisfies the equation", sp.simplify(resid(g, -4, 4, 0)), 0)
check("6.6 ex3 derivative of the general solution (divided by e^{2x})", sp.expand(sp.diff(g, x) / sp.exp(2 * x)), C2 + 2 * C1 + 2 * C2 * x)
check("6.6 ex3 system C1 = 1, C2 + 2 C1 = 1", sp.solve([sp.Eq(C1, 1), sp.Eq(C2 + 2 * C1, 1)], [C1, C2], dict=True),
      [{C1: 1, C2: -1}])
f = (1 - x) * sp.exp(2 * x)
check("6.6 ex3 answer satisfies y'' - 4y' + 4y = 0", sp.simplify(resid(f, -4, 4, 0)), 0)
check("6.6 ex3 initial condition y(0) = 1", f.subs(x, 0), 1)
check("6.6 ex3 initial condition y'(0) = 1", sp.diff(f, x).subs(x, 0), 1)
check("6.6 ex3 x e^{2x} is the second independent solution", sp.simplify(resid(x * sp.exp(2 * x), -4, 4, 0)), 0)
# pitfall 3: y = C e^{2x} has one constant only, so it cannot meet both initial conditions
h = C * sp.exp(2 * x)
check("6.6 ex3 pitfall: for y = C e^{2x}, (y(0), y'(0)) = (C, 2C)", (h.subs(x, 0), sp.diff(h, x).subs(x, 0)), (C, 2 * C))
check("6.6 ex3 pitfall: y(0) = 1 forces C = 1, then y'(0) = 2, not 1", sp.diff(h, x).subs(x, 0).subs(C, 1), 2)
check("6.6 ex3 pitfall: no C satisfies both initial conditions",
      sp.solve([sp.Eq(h.subs(x, 0), 1), sp.Eq(sp.diff(h, x).subs(x, 0), 1)], C), [])

# variant: y'' + 4 y = 0, y(0) = 1, y'(0) = 2  ->  y = cos 2x + sin 2x
check("6.6 variant characteristic roots", sp.solve(r**2 + 4, r), [-2 * sp.I, 2 * sp.I])
f = sp.cos(2 * x) + sp.sin(2 * x)
check("6.6 variant answer satisfies y'' + 4y = 0", sp.simplify(resid(f, 0, 4, 0)), 0)
check("6.6 variant initial condition y(0) = 1", f.subs(x, 0), 1)
check("6.6 variant initial condition y'(0) = 2", sp.diff(f, x).subs(x, 0), 2)

# ======================= 6.7 second-order non-homogeneous =======================
# section 4: particular-solution forms listed in the table (a is the coefficient of the free term)
check("6.7 table: f = a with q != 0  ->  y* = a/q", sp.simplify(resid(a / q, p, q, a)), 0)
check("6.7 table: f = a with q = 0 (0 a simple root)  ->  y* = (a/p) x", sp.simplify(resid(a / p * x, p, 0, a)), 0)
lam = sp.symbols("lam", nonzero=True)
check("6.7 table: f = a e^{lx}, l not a root  ->  y* = a e^{lx} / (l^2 + p l + q)",
      sp.simplify(resid(a * sp.exp(lam * x) / (lam**2 + p * lam + q), p, q, a * sp.exp(lam * x))), 0)
check("6.7 table: f = a e^{lx}, l a simple root  ->  LHS of A x e^{lx} is A (2l + p) e^{lx}",
      sp.simplify(resid(a * x * sp.exp(lam * x), p, -lam**2 - p * lam, 0)), a * (2 * lam + p) * sp.exp(lam * x))
check("6.7 table: f = a e^{lx}, l a simple root  ->  y* = a x e^{lx} / (2l + p)",
      sp.simplify(resid(a * x * sp.exp(lam * x) / (2 * lam + p), p, -lam**2 - p * lam, a * sp.exp(lam * x))), 0)
check("6.7 table: f = a e^{lx}, l a double root  ->  LHS of A x^2 e^{lx} is 2A e^{lx}",
      sp.simplify(resid(a * x**2 * sp.exp(lam * x), -2 * lam, lam**2, 0)), 2 * a * sp.exp(lam * x))
check("6.7 table: f = a e^{lx}, l a double root  ->  y* = (a/2) x^2 e^{lx}",
      sp.simplify(resid(a * x**2 * sp.exp(lam * x) / 2, -2 * lam, lam**2, a * sp.exp(lam * x))), 0)

# ex1 (low): y'' - y = e^{2x}  ->  y = C1 e^x + C2 e^{-x} + e^{2x}/3
check("6.7 ex1 characteristic roots", sp.solve(r**2 - 1, r), [-1, 1])
check("6.7 ex1 lambda = 2 is not a characteristic root (2^2 - 1 = 3)", (r**2 - 1).subs(r, 2), 3)
check("6.7 ex1 coefficient: 4A - A = 1 gives A = 1/3", sp.solve(sp.Eq(4 * a - a, 1), a), [sp.Rational(1, 3)])
yp = sp.exp(2 * x) / 3
Yh = C1 * sp.exp(x) + C2 * sp.exp(-x)
check("6.7 ex1 particular part e^{2x}/3 satisfies y'' - y = e^{2x}", sp.simplify(resid(yp, 0, -1, sp.exp(2 * x))), 0)
check("6.7 ex1 homogeneous part C1 e^x + C2 e^{-x} satisfies y'' - y = 0", sp.simplify(resid(Yh, 0, -1, 0)), 0)
check("6.7 ex1 full answer satisfies y'' - y = e^{2x}", sp.simplify(resid(Yh + yp, 0, -1, sp.exp(2 * x))), 0)

# ex2 (medium): y'' - 2 y' - 3 y = 3x + 1  ->  y = C1 e^{3x} + C2 e^{-x} - x + 1/3
check("6.7 ex2 characteristic roots", sp.solve(r**2 - 2 * r - 3, r), [-1, 3])
check("6.7 ex2 lambda = 0 is not a characteristic root (q = -3)", (r**2 - 2 * r - 3).subs(r, 0), -3)
check("6.7 ex2 LHS for y = ax + b", sp.expand(resid(a * x + b, -2, -3, 0)), -3 * a * x - 2 * a - 3 * b)
check("6.7 ex2 coefficients: -3a = 3 and -2a - 3b = 1", sp.solve([sp.Eq(-3 * a, 3), sp.Eq(-2 * a - 3 * b, 1)], [a, b], dict=True),
      [{a: -1, b: sp.Rational(1, 3)}])
yp = -x + sp.Rational(1, 3)
Yh = C1 * sp.exp(3 * x) + C2 * sp.exp(-x)
check("6.7 ex2 particular part -x + 1/3 satisfies y'' - 2y' - 3y = 3x + 1", sp.simplify(resid(yp, -2, -3, 3 * x + 1)), 0)
check("6.7 ex2 homogeneous part C1 e^{3x} + C2 e^{-x} satisfies y'' - 2y' - 3y = 0", sp.simplify(resid(Yh, -2, -3, 0)), 0)
check("6.7 ex2 full answer satisfies y'' - 2y' - 3y = 3x + 1", sp.simplify(resid(Yh + yp, -2, -3, 3 * x + 1)), 0)
# pitfall 1: the particular solution alone carries no arbitrary constant
check("6.7 ex2 pitfall: -x + 1/3 contains no arbitrary constant", nconst(yp), 0)
# pitfall 2: the incomplete ansatz y = ax leads to a contradiction
check("6.7 ex2 pitfall: LHS for y = ax", sp.expand(resid(a * x, -2, -3, 0)), -3 * a * x - 2 * a)
check("6.7 ex2 pitfall: -3a = 3 and -2a = 1 cannot both hold", sp.solve([sp.Eq(-3 * a, 3), sp.Eq(-2 * a, 1)], [a], dict=True), [])

# ex3 (high): y'' - 5 y' + 6 y = x e^{2x}  ->  y = C1 e^{2x} + C2 e^{3x} - (x^2/2 + x) e^{2x}
check("6.7 ex3 characteristic roots", sp.solve(r**2 - 5 * r + 6, r), [2, 3])
check("6.7 ex3 lambda = 2 is a simple characteristic root", sp.solve(r**2 - 5 * r + 6, r).count(2), 1)
g = (a * x**2 + b * x) * sp.exp(2 * x)
check("6.7 ex3 (y*)' for y* = (ax^2 + bx) e^{2x}, divided by e^{2x}", sp.expand(sp.diff(g, x) / sp.exp(2 * x)),
      2 * a * x**2 + (2 * a + 2 * b) * x + b)
check("6.7 ex3 (y*)'' for y* = (ax^2 + bx) e^{2x}, divided by e^{2x}", sp.expand(sp.diff(g, x, 2) / sp.exp(2 * x)),
      4 * a * x**2 + (8 * a + 4 * b) * x + (2 * a + 4 * b))
check("6.7 ex3 LHS for y* = (ax^2 + bx) e^{2x}, divided by e^{2x}", sp.expand(resid(g, -5, 6, 0) / sp.exp(2 * x)),
      -2 * a * x + (2 * a - b))
check("6.7 ex3 coefficients: -2a = 1 and 2a - b = 0", sp.solve([sp.Eq(-2 * a, 1), sp.Eq(2 * a - b, 0)], [a, b], dict=True),
      [{a: -sp.Rational(1, 2), b: -1}])
yp = -(x**2 / 2 + x) * sp.exp(2 * x)
Yh = C1 * sp.exp(2 * x) + C2 * sp.exp(3 * x)
check("6.7 ex3 particular part -(x^2/2 + x) e^{2x} satisfies y'' - 5y' + 6y = x e^{2x}",
      sp.simplify(resid(yp, -5, 6, x * sp.exp(2 * x))), 0)
check("6.7 ex3 homogeneous part C1 e^{2x} + C2 e^{3x} satisfies y'' - 5y' + 6y = 0", sp.simplify(resid(Yh, -5, 6, 0)), 0)
check("6.7 ex3 full answer satisfies y'' - 5y' + 6y = x e^{2x}", sp.simplify(resid(Yh + yp, -5, 6, x * sp.exp(2 * x))), 0)
# structure: the difference of two particular solutions solves the homogeneous equation
yp2 = yp + sp.exp(2 * x) + sp.exp(3 * x)
check("6.7 ex3 structure: another particular solution (y* + e^{2x} + e^{3x}) also solves the equation",
      sp.simplify(resid(yp2, -5, 6, x * sp.exp(2 * x))), 0)
check("6.7 ex3 structure: difference of the two particular solutions solves the homogeneous equation",
      sp.simplify(resid(sp.expand(yp2 - yp), -5, 6, 0)), 0)
# pitfall 3: without the factor x the LHS is -a e^{2x}, which can never equal x e^{2x}
gw = (a * x + b) * sp.exp(2 * x)
check("6.7 ex3 pitfall: LHS for y* = (ax + b) e^{2x} is -a e^{2x} (no x term)", sp.simplify(resid(gw, -5, 6, 0)), -a * sp.exp(2 * x))
sol_a = sp.solve(sp.Eq(-a * sp.exp(2 * x), x * sp.exp(2 * x)), a)
check("6.7 ex3 pitfall: -a e^{2x} = x e^{2x} would force a = -x", sol_a, [-x])
check("6.7 ex3 pitfall: -x depends on x, so no CONSTANT a works", sp.diff(sol_a[0], x), -1)

# variant: y'' - 4 y' + 4 y = e^{2x}  ->  y = (C1 + C2 x + x^2/2) e^{2x}
check("6.7 variant lambda = 2 is a double characteristic root", sp.solve(r**2 - 4 * r + 4, r), [2])
check("6.7 variant LHS for A x^2 e^{2x} is 2A e^{2x}", sp.simplify(resid(a * x**2 * sp.exp(2 * x), -4, 4, 0)), 2 * a * sp.exp(2 * x))
check("6.7 variant coefficient: 2A = 1 gives A = 1/2", sp.solve(sp.Eq(2 * a, 1), a), [sp.Rational(1, 2)])
yp = x**2 * sp.exp(2 * x) / 2
Yh = (C1 + C2 * x) * sp.exp(2 * x)
check("6.7 variant particular part (x^2/2) e^{2x} satisfies y'' - 4y' + 4y = e^{2x}", sp.simplify(resid(yp, -4, 4, sp.exp(2 * x))), 0)
check("6.7 variant homogeneous part (C1 + C2 x) e^{2x} satisfies y'' - 4y' + 4y = 0", sp.simplify(resid(Yh, -4, 4, 0)), 0)
check("6.7 variant full answer satisfies y'' - 4y' + 4y = e^{2x}", sp.simplify(resid(Yh + yp, -4, 4, sp.exp(2 * x))), 0)
# pitfall: a single factor x (k = 1) is not enough -- A x e^{2x} is a homogeneous solution, LHS = 0
check("6.7 variant pitfall: A x e^{2x} is a solution of the HOMOGENEOUS equation, so the LHS is 0 for every A",
      sp.simplify(resid(a * x * sp.exp(2 * x), -4, 4, 0)), 0)
check("6.7 variant pitfall: LHS - e^{2x} = -e^{2x} for every A (no A can work)",
      sp.simplify(resid(a * x * sp.exp(2 * x), -4, 4, sp.exp(2 * x))), -sp.exp(2 * x))

# ======================= structure / superposition properties stated on pages 6.6 / 6.7 =======================
F1, F2 = sp.Function("F1"), sp.Function("F2")
f1, f2 = sp.symbols("f1 f2")


def lin(f, rhs):
    return sp.diff(f, x, 2) + p * sp.diff(f, x) + q * f - rhs


check("6.6 superposition: C1 y1 + C2 y2 solves the homogeneous equation if y1, y2 do",
      sp.simplify(sp.diff(C1 * F1(x) + C2 * F2(x), x, 2) + p * sp.diff(C1 * F1(x) + C2 * F2(x), x)
                  + q * (C1 * F1(x) + C2 * F2(x)) - C1 * lin(F1(x), 0) - C2 * lin(F2(x), 0)), 0)
check("6.7 structure: (Y + y*) with LHS(Y) = 0 and LHS(y*) = f gives LHS(Y + y*) = f",
      sp.simplify(lin(F1(x) + F2(x), f1) - lin(F1(x), 0) - lin(F2(x), f1)), 0)
check("6.7 superposition: y1* + y2* solves the equation with right side f1 + f2",
      sp.simplify(lin(F1(x) + F2(x), f1 + f2) - lin(F1(x), f1) - lin(F2(x), f2)), 0)

print(f"\nALL {len(results)} CHECKS PASSED")
