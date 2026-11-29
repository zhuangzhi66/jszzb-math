# -*- coding: utf-8 -*-
"""Chapter 3 answer verification (SymPy).

Run from the project root:  python tools/verify/ch03.py
Every check corresponds to an example / variant / pitfall claim in docs/ch03/*.md.
Layout of each page: 3 examples (difficulty low / medium / high) + 1 collapsible variant.
"""
import math

import sympy as sp

x, t, y, b = sp.symbols("x t y b", real=True)
b = sp.symbols("b", positive=True)
results = []


def check(label, got, want):
    if got in (sp.oo, -sp.oo, sp.zoo, sp.nan) or want in (sp.oo, -sp.oo, sp.zoo, sp.nan):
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


def anti(label, integrand, F, var=x):
    """F (without the constant) must be an antiderivative of integrand."""
    same_expr(label, sp.diff(F, var), integrand)


# ======================= 3.1 antiderivative / indefinite integral concept =======================
anti("3.1 ex1 antiderivative of 2x+e^x", 2 * x + sp.exp(x), x**2 + sp.exp(x))
same_expr("3.1 ex2 f(x) = (x ln x)'", sp.diff(x * sp.log(x), x), sp.log(x) + 1)
same_expr("3.1 ex2 f'(x) = 1/x", sp.diff(sp.log(x) + 1, x), 1 / x)
fa = sp.Function("f")
same_expr("3.1 ex3 option B: d/dx of Int f dx is f(x)", sp.Integral(fa(x), x).diff(x), fa(x))
fv = x**3 / 3 + sp.Rational(5, 3)                                        # variant: slope x^2, passes (1,2)
same_expr("3.1 variant slope of y = x^3/3 + 5/3 is x^2", sp.diff(fv, x), x**2)
check("3.1 variant passes (1,2)", fv.subs(x, 1), 2)

# ======================= 3.2 first substitution =======================
anti("3.2 ex1 Int (2x+1)^10 dx", (2 * x + 1) ** 10, (2 * x + 1) ** 11 / 22)
anti("3.2 ex2 Int x sqrt(1+x^2) dx", x * sp.sqrt(1 + x**2), (1 + x**2) ** sp.Rational(3, 2) / 3)
anti("3.2 ex3 Int dx/(x^2+2x+5)", 1 / (x**2 + 2 * x + 5), sp.atan((x + 1) / 2) / 2)
same_expr("3.2 ex3 completing the square", x**2 + 2 * x + 5, (x + 1) ** 2 + 4)
anti("3.2 variant Int dx/(sqrt(x)(1+x))", 1 / (sp.sqrt(x) * (1 + x)), 2 * sp.atan(sp.sqrt(x)))
anti("3.2 formula Int du/(a^2+u^2) = (1/a) atan(u/a)", 1 / (sp.Symbol("a", positive=True) ** 2 + x**2),
      sp.atan(x / sp.Symbol("a", positive=True)) / sp.Symbol("a", positive=True))

# ======================= 3.3 second substitution =======================
anti("3.3 ex1 Int dx/(1+sqrt x)", 1 / (1 + sp.sqrt(x)), 2 * sp.sqrt(x) - 2 * sp.log(1 + sp.sqrt(x)))
anti("3.3 ex2 Int sqrt(4-x^2) dx", sp.sqrt(4 - x**2), 2 * sp.asin(x / 2) + x * sp.sqrt(4 - x**2) / 2)
anti("3.3 ex3 Int dx/(x^2 sqrt(1+x^2))", 1 / (x**2 * sp.sqrt(1 + x**2)), -sp.sqrt(1 + x**2) / x)
anti("3.3 variant Int dx/sqrt(x^2-1) (x>1)", 1 / sp.sqrt(x**2 - 1), sp.log(x + sp.sqrt(x**2 - 1)))
same_expr("3.3 identity 1 + tan^2 = sec^2", 1 + sp.tan(x) ** 2, sp.sec(x) ** 2)
same_expr("3.3 identity sec^2 - 1 = tan^2", sp.sec(x) ** 2 - 1, sp.tan(x) ** 2)

# ======================= 3.4 integration by parts =======================
anti("3.4 ex1 Int x e^x dx", x * sp.exp(x), (x - 1) * sp.exp(x))
anti("3.4 ex2 Int x ln x dx", x * sp.log(x), x**2 * sp.log(x) / 2 - x**2 / 4)
anti("3.4 ex3 Int e^x sin x dx", sp.exp(x) * sp.sin(x), sp.exp(x) * (sp.sin(x) - sp.cos(x)) / 2)
anti("3.4 variant Int x atan x dx", x * sp.atan(x), (x**2 + 1) * sp.atan(x) / 2 - x / 2)

# ======================= 3.5 rational integrals =======================
anti("3.5 ex1 Int x^2/(1+x^2) dx", x**2 / (1 + x**2), x - sp.atan(x))
anti("3.5 ex2 Int dx/(x^2-1)", 1 / (x**2 - 1), sp.log((x - 1) / (x + 1)) / 2)
same_expr("3.5 ex3 partial fractions", (2 * x + 1) / (x**2 + 3 * x + 2), 3 / (x + 2) - 1 / (x + 1))
anti("3.5 ex3 Int (2x+1)/(x^2+3x+2) dx", (2 * x + 1) / (x**2 + 3 * x + 2), -sp.log(x + 1) + 3 * sp.log(x + 2))
same_expr("3.5 variant partial fractions", (x + 1) / (x**2 - 4), sp.Rational(3, 4) / (x - 2) + sp.Rational(1, 4) / (x + 2))
anti("3.5 variant Int (x+1)/(x^2-4) dx", (x + 1) / (x**2 - 4), sp.Rational(3, 4) * sp.log(x - 2) + sp.Rational(1, 4) * sp.log(x + 2))

# ======================= 3.6 definite integral properties / symmetry =======================
g = x * sp.cos(x) / (1 + x**2)
same_expr("3.6 ex1 integrand is odd", g.subs(x, -x), -g)
check("3.6 ex1 Int_{-1}^{1} x cos x/(1+x^2) dx (numeric)", abs(float(sp.Integral(g, (x, -1, 1)).evalf())) < 1e-10, True)
check("3.6 ex2 Int_{-pi/2}^{pi/2} (x^3 + cos^2 x) dx", sp.integrate(x**3 + sp.cos(x) ** 2, (x, -sp.pi / 2, sp.pi / 2)), sp.pi / 2)
check("3.6 ex2 even part Int_{-pi/2}^{pi/2} cos^2 x dx", sp.integrate(sp.cos(x) ** 2, (x, -sp.pi / 2, sp.pi / 2)), sp.pi / 2)
g = x**3 * sp.cos(x)
same_expr("3.6 ex3 first term is odd", g.subs(x, -x), -g)
check("3.6 ex3 Int_{-1}^{1} |x| dx", sp.integrate(sp.Abs(x), (x, -1, 1)), 1)
check("3.6 ex3 total", sp.integrate(x**3 * sp.cos(x) + sp.Abs(x), (x, -1, 1)), 1)
g = x**2 * sp.sin(x)
same_expr("3.6 variant first term is odd", g.subs(x, -x), -g)
check("3.6 variant Int_{-pi}^{pi} cos^2 x dx", sp.integrate(sp.cos(x) ** 2, (x, -sp.pi, sp.pi)), sp.pi)
check("3.6 comparison on [0,1]: Int sqrt x, Int x, Int x^2", [sp.integrate(f, (x, 0, 1)) for f in (sp.sqrt(x), x, x**2)],
      [sp.Rational(2, 3), sp.Rational(1, 2), sp.Rational(1, 3)])

# ======================= 3.7 variable-upper-limit function =======================
same_expr("3.7 ex1 d/dx Int_0^x e^(-t^2) dt", sp.Integral(sp.exp(-t**2), (t, 0, x)).diff(x), sp.exp(-x**2))
same_expr("3.7 ex2 d/dx Int_0^{x^2} dt/(1+t^3)", sp.Integral(1 / (1 + t**3), (t, 0, x**2)).diff(x), 2 * x / (1 + x**6))
same_expr("3.7 ex2 inner: 2x * 1/(1+(x^2)^3)", 2 * x / (1 + x**6), 2 * x / (1 + (x**2) ** 3))
Phi = sp.integrate(sp.sqrt(1 + t**2) - 1, (t, 0, x))
check("3.7 ex3 lim (Int_0^x (sqrt(1+t^2)-1) dt)/x^3", lim(Phi / x**3, 0), sp.Rational(1, 6))
check("3.7 ex3 after L'Hopital: lim (sqrt(1+x^2)-1)/(3x^2)", lim((sp.sqrt(1 + x**2) - 1) / (3 * x**2), 0), sp.Rational(1, 6))
same_expr("3.7 variant d/dx Int_x^{x^2} cos(t^2) dt", sp.Integral(sp.cos(t**2), (t, x, x**2)).diff(x), 2 * x * sp.cos(x**4) - sp.cos(x**2))

# ======================= 3.8 Newton-Leibniz, substitution, by parts =======================
check("3.8 ex1 Int_0^1 (x^2+e^x) dx", sp.integrate(x**2 + sp.exp(x), (x, 0, 1)), sp.E - sp.Rational(2, 3))
check("3.8 ex2 Int_0^pi x sin x dx", sp.integrate(x * sp.sin(x), (x, 0, sp.pi)), sp.pi)
check("3.8 ex3 Int_0^4 x/(1+sqrt x) dx", sp.integrate(x / (1 + sp.sqrt(x)), (x, 0, 4)), sp.Rational(16, 3) - 2 * sp.log(3))
same_expr("3.8 ex3 substitution x = t^2 turns the integrand into 2t^3/(1+t) dt",
          (x / (1 + sp.sqrt(x))).subs(x, t**2) * sp.diff(t**2, t), 2 * t**3 / (1 + t))
same_expr("3.8 ex3 polynomial division 2t^3/(1+t) = 2(t^2 - t + 1) - 2/(1+t)", 2 * t**3 / (1 + t), 2 * (t**2 - t + 1) - 2 / (1 + t))
check("3.8 ex3 after substitution: Int_0^2 (2(t^2-t+1) - 2/(1+t)) dt",
      sp.integrate(2 * (t**2 - t + 1) - 2 / (1 + t), (t, 0, 2)), sp.Rational(16, 3) - 2 * sp.log(3))
check("3.8 variant Int_0^1 x e^x dx", sp.integrate(x * sp.exp(x), (x, 0, 1)), 1)

# ======================= 3.9 improper integrals =======================
check("3.9 ex1 Int_1^inf dx/x^2", sp.integrate(1 / x**2, (x, 1, sp.oo)), 1)
check("3.9 ex2 limit of 1 - (b+1)e^(-b)", lim(1 - (b + 1) * sp.exp(-b), sp.oo, var=b), 1)
check("3.9 ex2 Int_0^b x e^(-x) dx = 1 - (b+1)e^(-b)", sp.integrate(x * sp.exp(-x), (x, 0, b)), 1 - (b + 1) * sp.exp(-b))
check("3.9 ex3 right half: lim Int_0^b 2x/(1+x^2) dx = +inf", lim(sp.log(1 + b**2) / 2, sp.oo, var=b), sp.oo)
check("3.9 ex3 left half: lim Int_{-b}^0 2x/(1+x^2) dx = -inf", lim(-sp.log(1 + b**2) / 2, sp.oo, var=b), -sp.oo)
check("3.9 variant Int_0^inf dx/(1+x^2)", sp.integrate(1 / (1 + x**2), (x, 0, sp.oo)), sp.pi / 2)
for pv, want in ((sp.Integer(2), sp.Rational(1, 1)), (sp.Integer(3), sp.Rational(1, 2)), (sp.Integer(1), sp.oo), (sp.Rational(1, 2), sp.oo)):
    check(f"3.9 p-integral Int_1^inf dx/x^{pv}", sp.integrate(1 / x**pv, (x, 1, sp.oo)), want)

# ======================= 3.10 area =======================
check("3.10 ex1 intersections of y=x^2 and y=x", sp.solve(sp.Eq(x**2, x), x), [0, 1])
check("3.10 ex1 area Int_0^1 (x-x^2) dx", sp.integrate(x - x**2, (x, 0, 1)), sp.Rational(1, 6))
check("3.10 ex2 area Int_0^1 (e-e^x) dx", sp.integrate(sp.E - sp.exp(x), (x, 0, 1)), 1)
check("3.10 ex3 intersections (in y): y^2 = 2(y+4)", sp.solve(sp.Eq(y**2, 2 * (y + 4)), y), [-2, 4])
check("3.10 ex3 area Int_{-2}^{4} (y+4-y^2/2) dy", sp.integrate(y + 4 - y**2 / 2, (y, -2, 4)), 18)
check("3.10 variant vertices: y=x meets y=2 at x=2; xy=1 meets y=2 at x=1/2; y=x meets xy=1 at (1,1)",
      (sp.solve(sp.Eq(x, 2), x)[0], sp.solve(sp.Eq(1 / x, 2), x)[0], sp.solve(sp.Eq(x, 1 / x), x)), (2, sp.Rational(1, 2), [-1, 1]))
check("3.10 variant area Int_1^2 (y-1/y) dy", sp.integrate(y - 1 / y, (y, 1, 2)), sp.Rational(3, 2) - sp.log(2))

# ======================= 3.11 volume of revolution =======================
check("3.11 ex1 V = pi Int_0^1 x dx", sp.pi * sp.integrate(x, (x, 0, 1)), sp.pi / 2)
check("3.11 ex2 V = pi Int_0^1 (x^2-x^4) dx", sp.pi * sp.integrate(x**2 - x**4, (x, 0, 1)), 2 * sp.pi / 15)
check("3.11 ex3 V = pi Int_0^1 (y-y^2) dy", sp.pi * sp.integrate(y - y**2, (y, 0, 1)), sp.pi / 6)
check("3.11 variant V = pi Int_0^pi sin^2 x dx", sp.pi * sp.integrate(sp.sin(x) ** 2, (x, 0, sp.pi)), sp.pi**2 / 2)

# ======================= 3.12 comprehensive =======================
F1 = sp.integrate(2 * t - 1, (t, 0, x))
check("3.12 ex1 F(x) = x^2 - x", sp.expand(F1), x**2 - x)
check("3.12 ex1 critical point", sp.solve(sp.diff(F1, x), x), [sp.Rational(1, 2)])
check("3.12 ex1 minimum value", F1.subs(x, sp.Rational(1, 2)), -sp.Rational(1, 4))
check("3.12 ex1 F'' = 2 > 0", sp.diff(F1, x, 2), 2)
check("3.12 ex2 tangent slope at (1,1)", sp.diff(x**2, x).subs(x, 1), 2)
check("3.12 ex2 tangent y = 2x-1 passes (1,1) and hits the x-axis at x = 1/2", (2 * 1 - 1, sp.solve(sp.Eq(2 * x - 1, 0), x)), (1, [sp.Rational(1, 2)]))
check("3.12 ex2 tangent meets the curve only at x = 1", sp.solve(sp.Eq(x**2, 2 * x - 1), x), [1])
same_expr("3.12 ex2 x^2 - (2x-1) = (x-1)^2 (double root: the line is tangent)", x**2 - (2 * x - 1), (x - 1) ** 2)
check("3.12 ex2 area part 1 Int_0^{1/2} x^2 dx", sp.integrate(x**2, (x, 0, sp.Rational(1, 2))), sp.Rational(1, 24))
check("3.12 ex2 area part 2 Int_{1/2}^{1} (x^2-(2x-1)) dx  (curve above tangent)", sp.integrate(x**2 - (2 * x - 1), (x, sp.Rational(1, 2), 1)), sp.Rational(1, 24))
check("3.12 ex2 pitfall: wrong order (2x-1-x^2) gives -1/24", sp.integrate(2 * x - 1 - x**2, (x, sp.Rational(1, 2), 1)), -sp.Rational(1, 24))
check("3.12 ex2 curve above tangent at x=3/4: x^2-(2x-1) = 1/16 > 0", (x**2 - (2 * x - 1)).subs(x, sp.Rational(3, 4)), sp.Rational(1, 16))
check("3.12 ex2 total area", sp.Rational(1, 24) + sp.Rational(1, 24), sp.Rational(1, 12))
check("3.12 ex3 S", sp.integrate(x - x**2, (x, 0, 1)), sp.Rational(1, 6))
check("3.12 ex3 V", sp.pi * sp.integrate(x**2 - x**4, (x, 0, 1)), 2 * sp.pi / 15)
fv = sp.integrate((t - 1) * sp.exp(t), (t, 0, x))
check("3.12 variant f(x) = (x-2)e^x + 2", sp.simplify(fv - ((x - 2) * sp.exp(x) + 2)), 0)
check("3.12 variant f'(x) = (x-1)e^x", sp.simplify(sp.diff(fv, x) - (x - 1) * sp.exp(x)), 0)
check("3.12 variant critical point", sp.solve(sp.diff(fv, x), x), [1])
check("3.12 variant minimum value f(1) = 2 - e", fv.subs(x, 1), 2 - sp.E)
check("3.12 variant f''(1) = e > 0", sp.diff(fv, x, 2).subs(x, 1), sp.E)

print(f"\nALL {len(results)} CHECKS PASSED")
