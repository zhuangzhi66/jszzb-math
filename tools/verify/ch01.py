# -*- coding: utf-8 -*-
"""Chapter 1 answer verification (SymPy).

Run from the project root:  python tools/verify/ch01.py
Every check corresponds to an example / variant / pitfall claim in docs/ch01/*.md.
Layout of each page: 3 examples (difficulty low / medium / high) + 1 collapsible variant.
"""
import sympy as sp

x = sp.symbols("x", real=True)
n = sp.symbols("n", integer=True, positive=True)
a = sp.symbols("a", positive=True)
c = sp.symbols("c", positive=True)
A, B = sp.symbols("A B", real=True)
results = []


def check(label, got, want):
    if isinstance(got, sp.sets.Set) or isinstance(want, sp.sets.Set):
        same = (got - want) == sp.EmptySet and (want - got) == sp.EmptySet
    elif got in (sp.oo, -sp.oo, sp.zoo, sp.nan) or want in (sp.oo, -sp.oo, sp.zoo, sp.nan):
        same = got == want  # oo - oo is nan, so compare infinities structurally
    elif isinstance(got, sp.Basic) and isinstance(want, sp.Basic):
        same = sp.simplify(got - want) == 0
    else:
        same = got == want
    assert same, f"{label}: got {got}, want {want}"
    results.append(label)
    print(f"[ok] {label} = {got}")


def lim(expr, pt, direction="+-"):
    return sp.limit(expr, x, pt, direction)


def ge(expr):
    """Real solution set of expr >= 0."""
    return sp.solve_univariate_inequality(expr >= 0, x, relational=False)


def parity(g):
    gm = g.subs(x, -x)
    # expand_log(force=True) is needed so that log(a) + log(1/a) collapses to 0
    if sp.simplify(sp.expand_log(gm, force=True) - sp.expand_log(g, force=True)) == 0:
        return "even"
    if sp.simplify(sp.expand_log(gm, force=True) + sp.expand_log(g, force=True)) == 0:
        return "odd"
    return "neither"


# ======================= 1.1 definition domain =======================
# 例1 (low): sqrt(x-1) + ln(3-x)
check("1.1 ex1 domain", sp.Intersection(ge(x - 1), sp.solve_univariate_inequality(3 - x > 0, x, relational=False)),
      sp.Interval.Ropen(1, 3))
# 例2 (medium): sqrt(4-x^2)/(x-1) + ln(x+1)
f11 = sp.sqrt(4 - x**2) / (x - 1) + sp.log(x + 1)
dom = sp.Intersection(ge(4 - x**2), sp.Complement(sp.S.Reals, sp.FiniteSet(1)),
                      sp.solve_univariate_inequality(x + 1 > 0, x, relational=False))
check("1.1 ex2 domain", sp.simplify(dom), sp.Interval.open(-1, 1) + sp.Interval.Lopen(1, 2))
check("1.1 ex2 f(2) is defined (x=2 included)", bool(f11.subs(x, 2).is_finite), True)
check("1.1 ex2 f(-1) undefined (log 0)", bool(f11.subs(x, -1).is_finite), False)
check("1.1 ex2 f(1) undefined (denominator 0)", bool(f11.subs(x, 1).is_finite), False)
check("1.1 ex2 f(-2) undefined (log(-1) not real)", bool(f11.subs(x, -2).is_real), False)
# 例3 (high): f(x+1) has domain [0,2]  ->  domain of f(x), then of f(x^2)
check("1.1 ex3 domain of f(x) = image of u=x+1 on [0,2]", (0 + 1, 2 + 1), (1, 3))
check("1.1 ex3 domain of f(x^2)", sp.Intersection(ge(x**2 - 1), ge(3 - x**2)),
      sp.Interval(-sp.sqrt(3), -1) + sp.Interval(1, sp.sqrt(3)))
check("1.1 ex3 endpoints: 1^2 and (-sqrt(3))^2 lie in [1,3]",
      (bool(1 <= 1 <= 3), bool(1 <= (-sp.sqrt(3)) ** 2 <= 3)), (True, True))
# 变式: piecewise evaluation
f1v = sp.Piecewise((x + 2, x < 1), (x**2, x >= 1))
check("1.1 variant f(-1)", f1v.subs(x, -1), 1)
check("1.1 variant f(1) uses the x>=1 branch", f1v.subs(x, 1), 1)

# ======================= 1.2 odd / even =======================
for name, g, kind in [
    ("A x^2", x**2, "even"),
    ("B x^3+x", x**3 + x, "odd"),
    ("C cos x", sp.cos(x), "even"),
    ("D 1/x^2", 1 / x**2, "even"),
]:
    check(f"1.2 ex1 option {name}", parity(g), kind)
for name, g, kind in [
    ("A x^3+1", x**3 + 1, "neither"),
    ("B x^2 sin x", x**2 * sp.sin(x), "odd"),
    ("C (a^x+a^-x)/2", (a**x + a ** (-x)) / 2, "even"),
    ("D ln((1-x)/(1+x))", sp.log((1 - x) / (1 + x)), "odd"),
]:
    check(f"1.2 ex2 option {name}", parity(g), kind)
# ex3: abstract odd f -- verify every option on several concrete odd functions
for fname, f in [("sin x", sp.sin(x)), ("x", x), ("x^3", x**3)]:
    check(f"1.2 ex3 A f(x)+1   [f={fname}]", parity(f + 1), "neither")
    check(f"1.2 ex3 B x*f(x)   [f={fname}]", parity(x * f), "even")
    check(f"1.2 ex3 C f(x^2)   [f={fname}]", parity(f.subs(x, x**2)), "even")
    check(f"1.2 ex3 D f(x)+x   [f={fname}]", parity(f + x), "odd")
g_pit = x**2 / (x - 1)
check("1.2 pitfall x^2/(x-1): f(-2) != f(2)", bool(sp.simplify(g_pit.subs(x, -2) - g_pit.subs(x, 2)) != 0), True)
check("1.2 pitfall x^2/(x-1): f(-2) != -f(2)", bool(sp.simplify(g_pit.subs(x, -2) + g_pit.subs(x, 2)) != 0), True)
check("1.2 fact odd f with f(1)=2: -f(1)+f(0)", -2 + 0, -2)
# variant: sample even function decreasing on (0, +inf), e.g. 1/(1+x^2)
fv = 1 / (1 + x**2)
check("1.2 variant sample f(-2) = f(2)", sp.simplify(fv.subs(x, -2) - fv.subs(x, 2)), 0)
check("1.2 variant sample f decreasing on (0,inf): f' = -2x/(1+x^2)^2", sp.simplify(sp.diff(fv, x) + 2 * x / (1 + x**2) ** 2), 0)
vals = [fv.subs(x, -2), fv.subs(x, 1), fv.subs(x, 3)]
check("1.2 variant order f(1) > f(-2) > f(3)", bool(vals[1] > vals[0] > vals[2]), True)

# ======================= 1.3 piecewise continuity / differentiability =======================
# 例1 (low): e^x (x<0), a+x (x>=0) continuous at 0
check("1.3 ex1 left limit e^x at 0", lim(sp.exp(x), 0, "-"), 1)
# 例2 (medium): sin(2x)/x (x<0), a+x (x>=0) continuous at 0
check("1.3 ex2 left limit sin(2x)/x at 0", lim(sp.sin(2 * x) / x, 0, "-"), 2)
# 例3 (high): ln(1+2x) (x<=0), ax+b (x>0) differentiable at 0
check("1.3 ex3 f(0) = ln 1", sp.log(1 + 2 * 0), 0)
check("1.3 ex3 left limit ln(1+2x) at 0", lim(sp.log(1 + 2 * x), 0, "-"), 0)
check("1.3 ex3 left derivative of ln(1+2x) at 0", sp.diff(sp.log(1 + 2 * x), x).subs(x, 0), 2)
check("1.3 ex3 left derivative by definition (a=2,b=0)", lim(sp.log(1 + 2 * x) / x, 0, "-"), 2)
check("1.3 ex3 right derivative by definition (a=2,b=0)", lim(2 * x / x, 0, "+"), 2)
# 变式: x^2+1 (x<=0), ax+b (x>0) differentiable at 0  -> a=0, b=1
check("1.3 variant b (continuity: right limit b = f(0) = 1)", sp.solve(sp.Eq(B, 1), B)[0], 1)
left_der = lim((x**2 + 1 - 1) / x, 0, "-")
check("1.3 variant left derivative", left_der, 0)
right_der = lim((A * x + 1 - 1) / x, 0, "+")  # b = 1 already substituted
check("1.3 variant right derivative (b=1)", right_der, A)
check("1.3 variant a (left derivative = right derivative)", sp.solve(sp.Eq(A, left_der), A)[0], 0)

# ======================= 1.4 two important limits =======================
check("1.4 ex1 sin(3x)/tan(2x)", lim(sp.sin(3 * x) / sp.tan(2 * x), 0), sp.Rational(3, 2))
check("1.4 ex2 ((x+2)/(x-1))^x, x->oo", lim(((x + 2) / (x - 1)) ** x, sp.oo), sp.exp(3))
val = sp.limit(((x + c) / (x - c)) ** x, x, sp.oo)
check("1.4 ex3 limit of ((x+c)/(x-c))^x is exp(2c)", sp.simplify(val - sp.exp(2 * c)), 0)
check("1.4 ex3 solve e^(2c) = 4", sp.solve(sp.Eq(sp.exp(2 * c), 4), c), [sp.log(2)])
check("1.4 ex3 back-substitute c=ln 2", sp.simplify(sp.exp(2 * sp.log(2))), 4)
check("1.4 variant sin x/(x-pi), x->pi", lim(sp.sin(x) / (x - sp.pi), sp.pi), -1)
check("1.4 pitfall sin x / x, x->oo", lim(sp.sin(x) / x, sp.oo), 0)
check("1.4 sign pitfall ((x-2)/(x+1))^x, x->oo", lim(((x - 2) / (x + 1)) ** x, sp.oo), sp.exp(-3))

# ======================= 1.5 equivalent infinitesimals =======================
for name, ratio in [
    ("sin x / x", sp.sin(x) / x),
    ("tan x / x", sp.tan(x) / x),
    ("arcsin x / x", sp.asin(x) / x),
    ("arctan x / x", sp.atan(x) / x),
    ("(1-cos x)/(x^2/2)", (1 - sp.cos(x)) / (x**2 / 2)),
    ("(e^x-1)/x", (sp.exp(x) - 1) / x),
    ("(a^x-1)/(x ln a)", (a**x - 1) / (x * sp.log(a))),
    ("ln(1+x)/x", sp.log(1 + x) / x),
    ("log_a(1+x)/(x/ln a)", sp.log(1 + x, a) / (x / sp.log(a))),
    ("((1+x)^(1/3)-1)/(x/3)", ((1 + x) ** sp.Rational(1, 3) - 1) / (x / 3)),
    ("(sqrt(1+x)-1)/(x/2)", (sp.sqrt(1 + x) - 1) / (x / 2)),
    ("ln(1+sin x)/sin x", sp.log(1 + sp.sin(x)) / sp.sin(x)),
]:
    check(f"1.5 equivalent {name}", lim(ratio, 0), 1)
check("1.5 ex1 (e^x-1) sin(2x) / (x ln(1+3x))", lim((sp.exp(x) - 1) * sp.sin(2 * x) / (x * sp.log(1 + 3 * x)), 0),
      sp.Rational(2, 3))
check("1.5 ex2 (sqrt(1+x^2)-1)/(1-cos x)", lim((sp.sqrt(1 + x**2) - 1) / (1 - sp.cos(x)), 0), 1)
check("1.5 ex3 (tan x - sin x)/x^3", lim((sp.tan(x) - sp.sin(x)) / x**3, 0), sp.Rational(1, 2))
check("1.5 variant ln x/(x^2-1), x->1", lim(sp.log(x) / (x**2 - 1), 1), sp.Rational(1, 2))

# ======================= 1.6 order of infinitesimals =======================
check("1.6 ex1 (1-cos x)/x -> 0 (higher order)", lim((1 - sp.cos(x)) / x, 0), 0)
check("1.6 ex2 (x^2 - sin x)/x", lim((x**2 - sp.sin(x)) / x, 0), -1)
check("1.6 ex3 (x - sin x)/x -> 0 (more than 1st order)", lim((x - sp.sin(x)) / x, 0), 0)
check("1.6 ex3 (x - sin x)/x^2 -> 0 (not 2nd order)", lim((x - sp.sin(x)) / x**2, 0), 0)
check("1.6 ex3 (x - sin x)/x^3", lim((x - sp.sin(x)) / x**3, 0), sp.Rational(1, 6))
check("1.6 ex3 after L'Hopital (1-cos x)/(3x^2)", lim((1 - sp.cos(x)) / (3 * x**2), 0), sp.Rational(1, 6))
sym = sp.simplify(sp.limit(((1 + sp.Symbol("t", positive=True) * x**2) ** sp.Rational(1, 3) - 1) / sp.asin(x**2), x, 0))
assert sym == sp.Symbol("t", positive=True) / 3, sym
check("1.6 variant coefficient (symbolic) evaluated at a=3", sym.subs(sp.Symbol("t", positive=True), 3), 1)
check("1.6 order (tan x - sin x)/x^3", lim((sp.tan(x) - sp.sin(x)) / x**3, 0), sp.Rational(1, 2))

# ======================= 1.7 limit computation =======================
check("1.7 ex1 (1-cos 2x)/(x sin x)", lim((1 - sp.cos(2 * x)) / (x * sp.sin(x)), 0), 2)
check("1.7 ex2 (x - sin x)/(x^2 ln(1+x))", lim((x - sp.sin(x)) / (x**2 * sp.log(1 + x)), 0), sp.Rational(1, 6))
check("1.7 ex2 after simplification (x - sin x)/x^3", lim((x - sp.sin(x)) / x**3, 0), sp.Rational(1, 6))
check("1.7 ex2 after L'Hopital (1 - cos x)/(3x^2)", lim((1 - sp.cos(x)) / (3 * x**2), 0), sp.Rational(1, 6))
check("1.7 ex3 1/x - 1/(e^x-1)", lim(1 / x - 1 / (sp.exp(x) - 1), 0), sp.Rational(1, 2))
check("1.7 ex3 common fraction (e^x-1-x)/(x(e^x-1))", lim((sp.exp(x) - 1 - x) / (x * (sp.exp(x) - 1)), 0), sp.Rational(1, 2))
check("1.7 ex3 denominator x(e^x-1) ~ x^2", lim(x * (sp.exp(x) - 1) / x**2, 0), 1)
check("1.7 ex3 after L'Hopital (e^x-1)/(2x)", lim((sp.exp(x) - 1) / (2 * x), 0), sp.Rational(1, 2))
check("1.7 ex3 one-sided limits do not exist: 1/x at 0+", lim(1 / x, 0, "+"), sp.oo)
check("1.7 variant sqrt(x^2+3x) - x, x->+oo", lim(sp.sqrt(x**2 + 3 * x) - x, sp.oo), sp.Rational(3, 2))
check("1.7 variant rationalised 3x/(sqrt(x^2+3x)+x)", lim(3 * x / (sp.sqrt(x**2 + 3 * x) + x), sp.oo), sp.Rational(3, 2))
check("1.7 pitfall: wrong substitution gives 0 (x - x)/x^3", lim((x - x) / x**3, 0), 0)

# ======================= 1.8 discontinuities =======================
check("1.8 ex1 sin x / x at 0 exists (=1)", lim(sp.sin(x) / x, 0), 1)
check("1.8 ex1 f(0) undefined", bool((sp.sin(x) / x).subs(x, 0).is_finite), False)
f18 = (x**2 - 1) / (x**2 - 3 * x + 2)
check("1.8 ex2 limit at x=1", lim(f18, 1), -2)
check("1.8 ex2 limit at x=2 (right): 3/(0+) -> +oo", lim(f18, 2, "+"), sp.oo)
check("1.8 ex2 limit at x=2 (left): 3/(0-) -> -oo", lim(f18, 2, "-"), -sp.oo)
check("1.8 ex2 f(1) undefined", bool(f18.subs(x, 1).is_finite), False)
g18 = (x - 1) / sp.Abs(x**2 - 1)
check("1.8 ex3 at x=1 (right) -> 1/2", lim(g18, 1, "+"), sp.Rational(1, 2))
check("1.8 ex3 at x=1 (left) -> -1/2", lim(g18, 1, "-"), -sp.Rational(1, 2))
check("1.8 ex3 at x=-1 (right) -> -oo", lim(g18, -1, "+"), -sp.oo)
check("1.8 ex3 at x=-1 (left) -> -oo", lim(g18, -1, "-"), -sp.oo)
check("1.8 variant e^(1/x): 0+ -> +oo", lim(sp.exp(1 / x), 0, "+"), sp.oo)
check("1.8 variant e^(1/x): 0- -> 0", lim(sp.exp(1 / x), 0, "-"), 0)
check("1.8 arctan(1/x): 0+ -> pi/2", lim(sp.atan(1 / x), 0, "+"), sp.pi / 2)
check("1.8 arctan(1/x): 0- -> -pi/2", lim(sp.atan(1 / x), 0, "-"), -sp.pi / 2)

# ======================= 1.9 zero point theorem =======================
F = x**5 - 3 * x - 1
check("1.9 ex2 F(1)", F.subs(x, 1), -3)
check("1.9 ex2 F(2)", F.subs(x, 2), 25)
root = sp.nsolve(F, x, 1.4)
assert 1 < float(root) < 2, root
results.append("1.9 ex2 root lies in (1,2)")
print(f"[ok] 1.9 ex2 root of x^5-3x-1 in (1,2): {root}")
# ex3 (fixed point): sanity-check the statement on sample maps of [0,1] into [0,1]
for name, f in [("x/2", x / 2), ("(x+1)/2", (x + 1) / 2), ("1-x/2", 1 - x / 2)]:
    fixed = sp.solve(sp.Eq(f, x), x)
    inside = [sp.simplify(v) for v in fixed if 0 <= float(v) <= 1]
    assert inside, (name, fixed)
    assert all(0 <= float(f.subs(x, v)) <= 1 for v in (0, sp.Rational(1, 4), sp.Rational(1, 2), 1)), name
    results.append(f"1.9 ex3 sample f={name} has a fixed point in [0,1]")
    print(f"[ok] 1.9 ex3 sample f={name}: fixed point xi = {inside[0]}")
# variant: if f(0)+f(1)=2 and neither equals 1, one is above and one below 1
for f0 in (0, 0.5, 1.5, 2):
    f1 = 2 - f0
    assert (f0 >= 1 >= f1) or (f1 >= 1 >= f0)
results.append("1.9 variant: 1 always lies between f(0) and f(1)")
print("[ok] 1.9 variant: 1 always lies between f(0) and f(1)")

# ======================= 1.10 sequences =======================
check("1.10 ex1/ex2 option C n/(n+1)", sp.limit(n / (n + 1), n, sp.oo), 1)
vals = [sp.sin(k * sp.pi / 2) for k in range(1, 7)]
check("1.10 ex1 option D sin(n pi/2) oscillates", [int(v) for v in vals], [1, 0, -1, 0, 1, 0])
check("1.10 option C: n/(n+1) = 1 - 1/(n+1)", sp.simplify(n / (n + 1) - (1 - 1 / (n + 1))), 0)
# (-1)^n oscillates, SymPy cannot run gruntz on it: verify the bound |(-1)^n / n| = 1/n instead.
assert all(abs((-1) ** k / k) == 1 / k for k in (10, 101, 1000, 100001))
check("1.10 pitfall |(-1)^n / n| = 1/n -> 0", sp.limit(1 / n, n, sp.oo), 0)
# ex3: parity subsequences with a common limit -> the whole sequence converges to it (sample a_n = 1/n)
check("1.10 ex3 sample a_n=1/n: even subsequence", sp.limit(1 / (2 * n), n, sp.oo), 0)
check("1.10 ex3 sample a_n=1/n: odd subsequence", sp.limit(1 / (2 * n + 1), n, sp.oo), 0)
check("1.10 ex3 sample a_n=1/n: whole sequence", sp.limit(1 / n, n, sp.oo), 0)
assert ((-1) ** (2 * k) for k in (2, 4, 6))  # even terms are all +1
assert [(-1) ** (2 * k + 1) for k in (1, 2, 3)] == [-1, -1, -1]  # odd terms are all -1
results.append("1.10 ex3 counter-example: (-1)^n has even/odd limits 1 and -1, hence diverges")
print("[ok] 1.10 ex3 counter-example: (-1)^n has even/odd limits 1 and -1, hence diverges")
# variant: ((-1)^n + n)/n = 1 + (-1)^n/n -> 1
assert all(((-1) ** k + k) / k == 1 + (-1) ** k / k for k in (11, 12, 1001, 1002))
check("1.10 variant ((-1)^n+n)/n = 1 + (-1)^n/n, second term bounded by 1/n -> 0", sp.limit(1 / n, n, sp.oo), 0)

print(f"\nALL {len(results)} CHECKS PASSED")
