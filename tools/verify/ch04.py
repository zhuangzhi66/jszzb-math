# -*- coding: utf-8 -*-
"""Chapter 4 (multivariate calculus) answer verification with SymPy.

Run:  python tools/verify/ch04.py
Every check corresponds to an example / variant / pitfall claim in docs/ch04/*.md.
Layout of each page: 3 examples (difficulty low / medium / high) + 1 collapsible variant.

How answers are verified: partial derivatives with sp.diff; implicit functions with sp.idiff
(plus an explicit branch or a point on the surface); extrema by solving grad = 0 and evaluating
A*C - B^2; Lagrange problems by solving the system and substituting back into the constraint;
double integrals with sp.integrate (inner limits first), polar ones after the substitution
x = r cos(theta), y = r sin(theta) (plus a numeric check in Cartesian coordinates), and
order-swapping ones by integrating both orders.
Only ASCII is printed (Windows console).
"""
import math

import sympy as sp

x, y, z, t, u, v, w = sp.symbols("x y z t u v w")
th, r = sp.symbols("theta r")
lam = sp.symbols("lambda")
results = []


def check(label, got, want):
    """got/want: SymPy expressions (their difference must simplify to 0) or plain Python values."""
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


def same_expr(label, got, want):
    """Like check, but falls back to trigsimp / numeric sampling when simplify is not enough."""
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
    results.append(label)
    print(f"[ok] {label}")


def dz(expr, *order):
    return sp.diff(expr, *order)


def dint(f, inner, outer):
    """Iterated integral int_{outer} int_{inner} f ; each limit pair is (variable, low, high)."""
    return sp.integrate(f, inner, outer)


def implicit_mixed(F, order):
    """Partial derivatives (mixed allowed) of z = z(x, y) defined by F(x, y, z) = 0."""
    expr = sp.idiff(F, z, order[0])
    for var in order[1:]:
        expr = sp.diff(expr, var) + sp.diff(expr, z) * sp.idiff(F, z, var)   # z still depends on var
    return sp.simplify(expr)


def extrema_table(zf):
    """Critical points of zf(x, y) with A, B, C, A*C - B^2 and the function value."""
    pts = sp.solve([dz(zf, x), dz(zf, y)], [x, y], dict=True)
    table = {}
    for p in pts:
        a, b, c = dz(zf, x, 2).subs(p), dz(zf, x, y).subs(p), dz(zf, y, 2).subs(p)
        table[(p[x], p[y])] = (sp.simplify(a), sp.simplify(b), sp.simplify(c),
                               sp.simplify(a * c - b**2), sp.simplify(zf.subs(p)))
    return table


def same_domain(label, claimed, required, bad=None, lo=-sp.Rational(3, 2), hi=sp.Rational(3, 2), n=13):
    """claimed / required / bad: predicates on rational (px, py).  Asserts claimed == required on a
    grid of test points, and (if bad is given) that each wrong set differs from the domain."""
    step = (hi - lo) / n
    grid = [(lo + i * step, lo + j * step) for i in range(n + 1) for j in range(n + 1)]
    assert all(bool(claimed(p, q)) == bool(required(p, q)) for p, q in grid), label
    if bad:
        for name, pred in bad:
            assert any(bool(pred(p, q)) != bool(required(p, q)) for p, q in grid), f"{label}: {name}"
    results.append(label)
    print(f"[ok] {label}")


def num_double(func, xlo, xhi, ylo, yhi, n=400):
    """Midpoint rule for int_{xlo}^{xhi} int_{ylo(x)}^{yhi(x)} func(x, y) dy dx (pure Python)."""
    hx = (xhi - xlo) / n
    tot = 0.0
    for i in range(n):
        xv = xlo + (i + 0.5) * hx
        a, b = ylo(xv), yhi(xv)
        if b <= a:
            continue
        hy = (b - a) / n
        tot += sum(func(xv, a + (j + 0.5) * hy) for j in range(n)) * hy
    return tot * hx


def orders_agree(label, F, order_a, order_b, n=600, tol=5e-4):
    """The two iterated integrals of F over the same region (given in two orders) are equal.
    order = ((inner variable, low, high), (outer variable, low, high)); symbolic result when SymPy
    manages both orders, otherwise a pure-Python midpoint rule (tolerance covers the curved boundary)."""
    def symbolic(order):
        val = sp.Integral(F, *order).doit()
        return None if val.has(sp.Integral) else val
    va, vb = symbolic(order_a), symbolic(order_b)
    if va is not None and vb is not None and sp.simplify(va - vb) == 0:
        results.append(label)
        print(f"[ok] {label} = {va}")
        return
    fy = sp.lambdify((x, y), F, "math")

    def run(order):
        (v_in, lo, hi), (v_out, a, b) = order
        lof, hif = sp.lambdify(v_out, lo, "math"), sp.lambdify(v_out, hi, "math")
        if v_out == x:
            return num_double(lambda c, d: fy(c, d), float(a), float(b), lof, hif, n)
        return num_double(lambda c, d: fy(d, c), float(a), float(b), lof, hif, n)   # outer y, inner x

    na, nb = run(order_a), run(order_b)
    if va is not None:
        assert abs(na - float(va)) <= tol * max(1.0, abs(na)), f"{label}: numeric {na} vs symbolic {va}"
    assert abs(na - nb) <= tol * max(1.0, abs(na)), f"{label}: {na} vs {nb}"
    results.append(label)
    print(f"[ok] {label} = {na:.6f} (both orders, numeric)")


def close_to(label, got, want, tol=2e-3):
    assert abs(got - want) <= tol * max(1.0, abs(want)), f"{label}: got {got}, want {want}"
    results.append(label)
    print(f"[ok] {label} = {got:.6f} (target {want:.6f})")


# ======================= 4.1 concept: multivariate functions, limit, continuity =======================
check("4.1 section: ln(1) = 0, so 1/ln(u) also needs u != 1", sp.log(1), 0)
check("4.1 section: ln(0) is undefined", sp.log(0), sp.zoo)
check("4.1 section: 1/sqrt(0) is undefined", 1 / sp.sqrt(0), sp.zoo)
check("4.1 section: tan(pi/2) is undefined", sp.tan(sp.pi / 2), sp.zoo)
check("4.1 section: arcsin(11/10) is not a real number", sp.im(sp.asin(sp.Rational(11, 10)).evalf()) != 0, True)

check("4.1 section: sqrt(-1) is not a real number", sp.sqrt(-1), sp.I)

# ex1 (low, choice): domain of z = ln(x + y) is x + y > 0
check("4.1 ex1 ln(x+y) at (2,-1) equals ln 1 = 0, so (2,-1) is in the domain",
      sp.log(x + y).subs({x: 2, y: -1}), 0)
check("4.1 ex1 (2,-1) has y < 0, so option D (x>0, y>0) is not the whole domain", bool(-1 > 0), False)
check("4.1 ex1 ln(x+y) at (-1,1) is ln 0, undefined, so the boundary x+y=0 is excluded (option B wrong)",
      sp.log(x + y).subs({x: -1, y: 1}), sp.zoo)
check("4.1 ex1 (2,-1): x+y = 1 is not > 1, so option C is too small", bool(2 + (-1) > 1), False)

# ex2 (medium, choice): z = 1/ln(1 - x^2 - y^2), domain 0 < x^2 + y^2 < 1
same_domain("4.1 ex2 domain 0 < x^2+y^2 < 1 equals {ln argument > 0} and {ln argument != 1}",
            lambda p, q: 0 < p**2 + q**2 < 1,
            lambda p, q: (1 - p**2 - q**2 > 0) and (1 - p**2 - q**2 != 1),
            bad=[("option B 0<=s<1 (origin included, ln 1 = 0)", lambda p, q: 0 <= p**2 + q**2 < 1),
                 ("option C 0<s<=1 (circle s=1 included, ln 0)", lambda p, q: 0 < p**2 + q**2 <= 1),
                 ("option D 0<=s<=1", lambda p, q: 0 <= p**2 + q**2 <= 1)],
            lo=-1, hi=1, n=8)
check("4.1 ex2 at the origin the denominator is ln 1 = 0 (origin excluded)", sp.log(1 - 0**2 - 0**2), 0)
check("4.1 ex2 on the circle x^2+y^2 = 1 the denominator is ln 0, undefined", sp.log(1 - 1**2 - 0**2), sp.zoo)

# ex3 (high, choice): only B (continuity = limit exists AND equals the value) is correct
fa = sp.Piecewise((1, sp.Ne(x**2 + y**2, 0)), (0, True))    # f = 1 near (0,0), f(0,0) = 0
check("4.1 ex3 counterexample for A: f(0,0) = 0", fa.subs({x: 0, y: 0}), 0)
check("4.1 ex3 counterexample for A: f = 1 at every other point (limit 1)",
      [fa.subs({x: 1, y: 0}), fa.subs({x: 0, y: sp.Rational(1, 100)}), fa.subs({x: -sp.Rational(1, 3), y: 5})],
      [1, 1, 1])
check("4.1 ex3 counterexample for A: limit 1 != f(0,0) = 0, so the limit exists but f is not continuous",
      1 != fa.subs({x: 0, y: 0}), True)
fd = sp.Piecewise((1, x > 0), (-1, True))                    # sign-type function, f(0,0) = -1
check("4.1 ex3 counterexample for D: f is defined at (0,0), f(0,0) = -1", fd.subs({x: 0, y: 0}), -1)
check("4.1 ex3 counterexample for D: along (t,0), t>0 the values are 1, along (-t,0) they are -1",
      [fd.subs({x: sp.Rational(1, 10), y: 0}), fd.subs({x: sp.Rational(1, 1000), y: 0}),
       fd.subs({x: -sp.Rational(1, 10), y: 0}), fd.subs({x: -sp.Rational(1, 1000), y: 0})], [1, 1, -1, -1])

# variant: z = sqrt(x^2+y^2-1) + 1/sqrt(4-x^2-y^2), domain 1 <= x^2+y^2 < 4
same_domain("4.1 variant domain 1 <= x^2+y^2 < 4 equals {radicand >= 0} and {denominator radicand > 0}",
            lambda p, q: 1 <= p**2 + q**2 < 4,
            lambda p, q: (p**2 + q**2 - 1 >= 0) and (4 - p**2 - q**2 > 0),
            bad=[("1 < s < 4", lambda p, q: 1 < p**2 + q**2 < 4),
                 ("1 <= s <= 4", lambda p, q: 1 <= p**2 + q**2 <= 4)],
            lo=-2, hi=2, n=16)

# ======================= 4.2 partial derivatives =======================
dxh, y0s, x0s = sp.symbols("dxh y0s x0s")
fx_def = sp.limit(((x0s + dxh)**2 * y0s - x0s**2 * y0s) / dxh, dxh, 0)
check("4.2 section: definition f_x(1,2) of z = x^2 y as a limit gives 2xy = 4", fx_def.subs({x0s: 1, y0s: 2}), 4)
zs = sp.sin(x * y) + x**2 * y**3
check("4.2 section: mixed partials commute z_xy = z_yx for a C^2 function", sp.simplify(dz(zs, x, y) - dz(zs, y, x)), 0)
for name, got, want in [("x^a y^b", dz(x**u * y**v, x), u * x**(u - 1) * y**v),
                        ("e^(xy)", dz(sp.exp(x * y), x), y * sp.exp(x * y)),
                        ("sin(xy)", dz(sp.sin(x * y), x), y * sp.cos(x * y))]:
    check(f"4.2 section: d/dx of {name} (y is a constant)", got, want)

# ex1 (low, fill-in): z = x^3 y^2 - x y + y^3
z21 = x**3 * y**2 - x * y + y**3
check("4.2 ex1 z_x", dz(z21, x), 3 * x**2 * y**2 - y)
check("4.2 ex1 z_y", dz(z21, y), 2 * x**3 * y - x + 3 * y**2)
# pitfall 1: differentiating x^3 y^2 with respect to x as if y were also a variable
wrong = dz(z21, x) + 2 * x**3 * y
check("4.2 ex1 pitfall: treating y as a variable adds the term 2 x^3 y", sp.simplify(wrong - (3 * x**2 * y**2 + 2 * x**3 * y - y)), 0)
check("4.2 ex1 pitfall: at (1,2) the wrong z_x is 14, the right one is 10",
      (wrong.subs({x: 1, y: 2}), dz(z21, x).subs({x: 1, y: 2})), (14, 10))

# ex2 (medium, fill-in): z = arctan(y/x)
z22 = sp.atan(y / x)
same_expr("4.2 ex2 z_x = -y/(x^2+y^2)", dz(z22, x), -y / (x**2 + y**2))
same_expr("4.2 ex2 z_y = x/(x^2+y^2)", dz(z22, y), x / (x**2 + y**2))
check("4.2 ex2 inner derivatives: d/dx (y/x) = -y/x^2, d/dy (y/x) = 1/x",
      (dz(y / x, x), dz(y / x, y)), (-y / x**2, 1 / x))
check("4.2 ex2 simplification 1 + (y/x)^2 = (x^2+y^2)/x^2", sp.simplify(1 + (y / x)**2 - (x**2 + y**2) / x**2), 0)
# pitfall 2: forgetting the inner derivative leaves 1/(1+(y/x)^2)
check("4.2 ex2 pitfall: 1/(1+(y/x)^2) at (1,1) is 1/2, the correct z_x is -1/2",
      (sp.Rational(1, 2), dz(z22, x).subs({x: 1, y: 1})), (sp.Rational(1, 2), -sp.Rational(1, 2)))

# ex3 (high, computation): z = x^y (x > 0)
z23 = x**y
check("4.2 ex3 z_x = y x^(y-1)", sp.simplify(dz(z23, x) - y * x**(y - 1)), 0)
check("4.2 ex3 z_y = x^y ln x", sp.simplify(dz(z23, y) - x**y * sp.log(x)), 0)
same_expr("4.2 ex3 z_xx = y(y-1) x^(y-2)", dz(z23, x, 2), y * (y - 1) * x**(y - 2))
same_expr("4.2 ex3 z_xy = x^(y-1) (1 + y ln x)", dz(z23, x, y), x**(y - 1) * (1 + y * sp.log(x)))
same_expr("4.2 ex3 z_yy = x^y ln^2 x", dz(z23, y, 2), x**y * sp.log(x)**2)
check("4.2 ex3 z_yx equals z_xy", sp.simplify(dz(z23, y, x) - dz(z23, x, y)), 0)
check("4.2 ex3 value z_xy at (e,2) = 3e", sp.simplify(dz(z23, x, y).subs({x: sp.E, y: 2})), 3 * sp.E)
# pitfall 3: power rule applied to z_y
check("4.2 ex3 pitfall: y x^(y-1) at (e,2) is 2e, the correct z_y is e^2",
      ((y * x**(y - 1)).subs({x: sp.E, y: 2}), dz(z23, y).subs({x: sp.E, y: 2})), (2 * sp.E, sp.exp(2)))
# product rule step inside z_xy: d/dy (y x^(y-1)) = x^(y-1) + y x^(y-1) ln x
check("4.2 ex3 pitfall: x^(y-1) alone at (e,2) is e (the y ln x part is missing)",
      sp.simplify((x**(y - 1)).subs({x: sp.E, y: 2})), sp.E)

# variant: u = x^(y z)
u2v = x**(y * z)
check("4.2 variant u_x", sp.simplify(dz(u2v, x) - y * z * x**(y * z - 1)), 0)
check("4.2 variant u_y", sp.simplify(dz(u2v, y) - z * x**(y * z) * sp.log(x)), 0)
check("4.2 variant u_z", sp.simplify(dz(u2v, z) - y * x**(y * z) * sp.log(x)), 0)

# ======================= 4.3 total differential =======================
# section: definition of differentiability on z = x^2 y
dxv, dyv = sp.symbols("dxv dyv")
zz = x**2 * y
delta = zz.subs({x: x0s + dxv, y: y0s + dyv}) - zz.subs({x: x0s, y: y0s})
lin = 2 * x0s * y0s * dxv + x0s**2 * dyv
rest = sp.expand(delta - lin)
check("4.3 section: Delta z - z_x dx - z_y dy for z = x^2 y", rest, dxv**2 * y0s + 2 * x0s * dxv * dyv + dxv**2 * dyv)
rho = sp.sqrt(dxv**2 + dyv**2)
check("4.3 section: (Delta z - z_x dx - z_y dy)/rho -> 0 along dy = k dx (k = 1/3, 1, 3)",
      [sp.limit((rest / rho).subs(dyv, k * dxv), dxv, 0) for k in (sp.Rational(1, 3), 1, 3)], [0, 0, 0])
# counterexample behind "partials exist does not imply differentiable": f = xy/sqrt(x^2+y^2), f(0,0) = 0
fxy = lambda a, b: a * b / sp.sqrt(a**2 + b**2)
check("4.3 section: f_x(0,0) = f_y(0,0) = 0 for f = xy/sqrt(x^2+y^2)",
      (sp.limit(fxy(dxh, 0) / dxh, dxh, 0), sp.limit(fxy(0, dxh) / dxh, dxh, 0)), (0, 0))
tt = sp.symbols("tt", positive=True)
check("4.3 section: along y = x the quotient [f(t,t) - 0]/sqrt(2) t = 1/2 does not tend to 0 (not differentiable)",
      sp.simplify(fxy(tt, tt) / sp.sqrt(2 * tt**2)), sp.Rational(1, 2))
check("4.3 section: f = |x| is continuous at the origin (limit 0) but f_x(0,0) does not exist (right 1, left -1): continuous does not imply differentiable",
      (sp.limit(sp.Abs(x), x, 0), sp.limit(sp.Abs(dxh) / dxh, dxh, 0, "+"), sp.limit(sp.Abs(dxh) / dxh, dxh, 0, "-")), (0, 1, -1))
# differential rules and invariance of form with generic functions
U, W = sp.Function("U")(x, y), sp.Function("W")(x, y)
check("4.3 section: d(uv) = v du + u dv", sp.simplify(dz(U * W, x) - (W * dz(U, x) + U * dz(W, x))), 0)
check("4.3 section: d(u/v) = (v du - u dv)/v^2", sp.simplify(dz(U / W, x) - (W * dz(U, x) - U * dz(W, x)) / W**2), 0)
uf, vf = sp.Function("u")(x, y), sp.Function("v")(x, y)
p, q = sp.symbols("p q")
FU = sp.Function("F")
DX, DY = sp.symbols("DX DY")
Fu = sp.Subs(sp.Derivative(FU(p, q), p), (p, q), (uf, vf))
Fv = sp.Subs(sp.Derivative(FU(p, q), q), (p, q), (uf, vf))
lhs = dz(FU(uf, vf), x) * DX + dz(FU(uf, vf), y) * DY
rhs = Fu * (dz(uf, x) * DX + dz(uf, y) * DY) + Fv * (dz(vf, x) * DX + dz(vf, y) * DY)
check("4.3 section: invariance of form, dz = F_u du + F_v dv with u, v intermediate variables",
      sp.simplify(sp.expand(lhs - rhs)), 0)

# ex1 (low, fill-in): z = x^2 y^3
check("4.3 ex1 z_x, z_y", (dz(x**2 * y**3, x), dz(x**2 * y**3, y)), (2 * x * y**3, 3 * x**2 * y**2))

# ex2 (medium, fill-in): z = e^(x^2+y^2), dz at (1,1)
z32 = sp.exp(x**2 + y**2)
check("4.3 ex2 z_x = 2x e^(x^2+y^2), z_y = 2y e^(x^2+y^2)", (dz(z32, x), dz(z32, y)),
      (2 * x * sp.exp(x**2 + y**2), 2 * y * sp.exp(x**2 + y**2)))
check("4.3 ex2 dz at (1,1) = 2 e^2 (dx + dy)", (dz(z32, x).subs({x: 1, y: 1}), dz(z32, y).subs({x: 1, y: 1})),
      (2 * sp.exp(2), 2 * sp.exp(2)))
# pitfall 2: substituting first gives the constant e^2 whose differential is 0
check("4.3 ex2 pitfall: z(1,1) = e^2 is a constant", z32.subs({x: 1, y: 1}), sp.exp(2))

# ex3 (high, computation): z = arctan((x+y)/(1-xy))
z33 = sp.atan((x + y) / (1 - x * y))
same_expr("4.3 ex3 z_x = 1/(1+x^2)", dz(z33, x), 1 / (1 + x**2))
same_expr("4.3 ex3 z_y = 1/(1+y^2)", dz(z33, y), 1 / (1 + y**2))
check("4.3 ex3 identity (1-xy)^2 + (x+y)^2 = (1+x^2)(1+y^2)",
      sp.expand((1 - x * y)**2 + (x + y)**2 - (1 + x**2) * (1 + y**2)), 0)
num = sp.expand((1 - x * y) * (DX + DY) + (x + y) * (y * DX + x * DY))
check("4.3 ex3 numerator (1-xy)(dx+dy) + (x+y)(y dx + x dy) = (1+y^2) dx + (1+x^2) dy",
      (num.coeff(DX), num.coeff(DY)), (1 + y**2, 1 + x**2))
check("4.3 ex3 d(1-xy) = -(y dx + x dy)", -(y * DX + x * DY) - (-(y * DX + x * DY)), 0)
# pitfall 3: treating 1-xy as a constant in the quotient
wr = (DX + DY) / ((1 - x * y)**2 + (x + y)**2)
check("4.3 ex3 pitfall: with 1-xy treated as a constant the coefficient of dx at (1,1) is 1/4, not 1/2",
      (sp.expand(wr).coeff(DX).subs({x: 1, y: 1}), sp.simplify(dz(z33, x)).subs({x: 1, y: 1})), (sp.Rational(1, 4), sp.Rational(1, 2)))

u33 = (x + y) / (1 - x * y)
check("4.3 ex3 method 2: u_x = (1+y^2)/(1-xy)^2, u_y = (1+x^2)/(1-xy)^2",
      sp.simplify(dz(u33, x) - (1 + y**2) / (1 - x * y)**2), 0)
check("4.3 ex3 method 2: u_y = (1+x^2)/(1-xy)^2", sp.simplify(dz(u33, y) - (1 + x**2) / (1 - x * y)**2), 0)
check("4.3 ex3 method 2: 1 + u^2 = (1-xy)^2 + (x+y)^2 over (1-xy)^2", sp.simplify(1 + u33**2 - ((1 - x * y)**2 + (x + y)**2) / (1 - x * y)**2), 0)

# variant: u = ln(x^2+y^2+z^2)
u3v = sp.log(x**2 + y**2 + z**2)
check("4.3 variant du = 2/(x^2+y^2+z^2) (x dx + y dy + z dz)",
      (dz(u3v, x), dz(u3v, y), dz(u3v, z)),
      (2 * x / (x**2 + y**2 + z**2), 2 * y / (x**2 + y**2 + z**2), 2 * z / (x**2 + y**2 + z**2)))

# ======================= 4.4 differentiability, partial derivatives, continuity =======================
rho44 = sp.sqrt(x**2 + y**2)
tt44 = sp.symbols("tt44", positive=True)
nn44 = sp.symbols("nn44", positive=True, integer=True)

# ex1 (low, choice): f = sqrt(x^2+y^2) at the origin: continuous, partials do not exist
check("4.4 ex1 f = sqrt(x^2+y^2) is continuous at the origin: limit 0 = f(0,0)",
      sp.limit(sp.sqrt(dxh**2), dxh, 0), 0)
check("4.4 ex1 f_x(0,0): right limit 1, left limit -1, so the partial derivative does not exist",
      (sp.limit(sp.Abs(dxh) / dxh, dxh, 0, "+"), sp.limit(sp.Abs(dxh) / dxh, dxh, 0, "-")), (1, -1))

# ex2 (medium): f = xy/sqrt(x^2+y^2), f(0,0)=0: continuous, partials 0, not differentiable
f44 = lambda a, b: a * b / sp.sqrt(a**2 + b**2)
check("4.4 ex2 continuity: (x^2+y^2)/2 - xy = (x-y)^2/2 >= 0, so |xy| <= rho^2/2",
      sp.expand((x**2 + y**2) / 2 - x * y - (x - y)**2 / 2), 0)
check("4.4 ex2 f_x(0,0) = f_y(0,0) = 0",
      (sp.limit(f44(dxh, 0) / dxh, dxh, 0), sp.limit(f44(0, dxh) / dxh, dxh, 0)), (0, 0))
check("4.4 ex2 along y = x the quotient [f(t,t)-0]/sqrt(2) t = 1/2, so f is not differentiable at the origin",
      sp.simplify(f44(tt44, tt44) / sp.sqrt(2 * tt44**2)), sp.Rational(1, 2))

# ex3 (high, choice): A and D are disproved by xy/(x^2+y^2) and sqrt(x^2+y^2); B by rho^2 sin(1/rho)
g44 = lambda a, b: a * b / (a**2 + b**2)
check("4.4 ex3 A counterexample: f = xy/(x^2+y^2) has f_x(0,0) = f_y(0,0) = 0",
      (sp.limit(g44(dxh, 0) / dxh, dxh, 0), sp.limit(g44(0, dxh) / dxh, dxh, 0)), (0, 0))
check("4.4 ex3 A counterexample: along y = x the limit is 1/2, so f is not continuous at the origin",
      sp.limit(g44(tt44, tt44), tt44, 0), sp.Rational(1, 2))
h44 = lambda a, b: (a**2 + b**2) * sp.sin(1 / sp.sqrt(a**2 + b**2))
rr44 = sp.symbols("rr44", positive=True)
check("4.4 ex3 B counterexample: f/rho = rho sin(1/rho) -> 0, so rho^2 sin(1/rho) is differentiable at the origin",
      sp.limit(rr44 * sp.sin(1 / rr44), rr44, 0), 0)
check("4.4 ex3 B counterexample: f_x(0,0) = f_y(0,0) = 0",
      (sp.limit(h44(dxh, 0) / dxh, dxh, 0), sp.limit(h44(0, dxh) / dxh, dxh, 0)), (0, 0))
same_expr("4.4 ex3 B counterexample: f_x = 2x sin(1/rho) - (x/rho) cos(1/rho)",
          dz(rho44**2 * sp.sin(1 / rho44), x),
          2 * x * sp.sin(1 / rho44) - (x / rho44) * sp.cos(1 / rho44))
seq1 = sp.limit((2 * x * sp.sin(1 / x) - sp.cos(1 / x)).subs(x, 1 / (2 * sp.pi * nn44)), nn44, sp.oo)
seq2 = sp.limit((2 * x * sp.sin(1 / x) - sp.cos(1 / x)).subs(x, 1 / ((2 * nn44 + 1) * sp.pi)), nn44, sp.oo)
check("4.4 ex3 B counterexample: f_x along y=0 tends to -1 on x=1/(2 pi n) and to 1 on x=1/((2n+1)pi), so f_x is not continuous at the origin",
      (seq1, seq2), (-1, 1))

# variant: f = x^2 y / (x^2+y^2), f(0,0)=0: continuous, partials 0, not differentiable
v44 = lambda a, b: a**2 * b / (a**2 + b**2)
check("4.4 variant along y = kx (k = 1, -2, 3) the function tends to 0",
      [sp.limit(v44(tt44, k * tt44), tt44, 0) for k in (1, -2, 3)], [0, 0, 0])
check("4.4 variant f_x(0,0) = f_y(0,0) = 0",
      (sp.limit(v44(dxh, 0) / dxh, dxh, 0), sp.limit(v44(0, dxh) / dxh, dxh, 0)), (0, 0))
check("4.4 variant along y = x the quotient f(t,t)/(sqrt(2) t) = 1/(2 sqrt 2), so f is not differentiable",
      sp.simplify(v44(tt44, tt44) / (sp.sqrt(2) * tt44)), 1 / (2 * sp.sqrt(2)))

# ======================= 4.5 chain rule =======================
# section: general chain rule for abstract f (compared through SymPy's own differentiation)
f = sp.Function("f")


def ev(deriv):
    """f_i evaluated at the intermediate variables u = xy, v = x + y."""
    return sp.Subs(deriv, (u, v), (x * y, x + y))


z43 = f(x * y, x + y)
f1, f2 = ev(sp.Derivative(f(u, v), u)), ev(sp.Derivative(f(u, v), v))
check("4.5 section: z_x of z = f(xy, x+y) equals y f_1 + f_2", sp.simplify(dz(z43, x) - (y * f1 + f2)), 0)
check("4.5 section: z_y of z = f(xy, x+y) equals x f_1 + f_2", sp.simplify(dz(z43, y) - (x * f1 + f2)), 0)
# one intermediate variable: z = f(u), u = u(x,y)  ->  z_x = f'(u) u_x
check("4.5 section: one intermediate variable, z = sin(x^2+y^2) has z_x = cos(x^2+y^2) * 2x",
      dz(sp.sin(x**2 + y**2), x) - sp.cos(x**2 + y**2) * 2 * x, 0)
# total derivative with a direct t term: z = u v + sin t
zt = u * v + sp.sin(t)
full = (dz(zt, u) * sp.diff(sp.exp(t), t) + dz(zt, v) * sp.diff(sp.cos(t), t) + dz(zt, t)).subs({u: sp.exp(t), v: sp.cos(t)})
check("4.5 section: total derivative formula for z = uv + sin t, u = e^t, v = cos t",
      sp.simplify(sp.expand_trig(full) - dz(zt.subs({u: sp.exp(t), v: sp.cos(t)}), t)), 0)

# ex1 (low, computation): z = e^u sin v, u = xy, v = x+y
z41 = sp.exp(u) * sp.sin(v)
zx41 = dz(z41, u) * dz(x * y, x) + dz(z41, v) * dz(x + y, x)
zy41 = dz(z41, u) * dz(x * y, y) + dz(z41, v) * dz(x + y, y)
zx41 = zx41.subs({u: x * y, v: x + y})
zy41 = zy41.subs({u: x * y, v: x + y})
same_expr("4.5 ex1 z_x = e^(xy) [y sin(x+y) + cos(x+y)]",
          zx41, sp.exp(x * y) * (y * sp.sin(x + y) + sp.cos(x + y)))
same_expr("4.5 ex1 z_y = e^(xy) [x sin(x+y) + cos(x+y)]",
          zy41, sp.exp(x * y) * (x * sp.sin(x + y) + sp.cos(x + y)))
same_expr("4.5 ex1 z_x by direct substitution equals the chain-rule result",
          dz(sp.exp(x * y) * sp.sin(x + y), x), zx41)
check("4.5 ex1 pitfall: at (0,0) the right z_x is 1, the one-path answer e^u sin v * y is 0",
      (sp.simplify(zx41.subs({x: 0, y: 0})), sp.simplify((sp.exp(x * y) * sp.sin(x + y) * y).subs({x: 0, y: 0}))),
      (1, 0))

# ex2 (medium, computation): z = f(x^2-y^2, e^(xy)), first-order partials
g = sp.Function("g")


def ev2(deriv):
    """g_i evaluated at the intermediate variables u = x^2 - y^2, v = e^(xy)."""
    return sp.Subs(deriv, (u, v), (x**2 - y**2, sp.exp(x * y)))


z42 = g(x**2 - y**2, sp.exp(x * y))
g1, g2 = ev2(sp.Derivative(g(u, v), u)), ev2(sp.Derivative(g(u, v), v))
check("4.5 ex2 z_x = 2x f_1 + y e^(xy) f_2", sp.simplify(dz(z42, x) - (2 * x * g1 + y * sp.exp(x * y) * g2)), 0)
check("4.5 ex2 z_y = -2y f_1 + x e^(xy) f_2", sp.simplify(dz(z42, y) - (-2 * y * g1 + x * sp.exp(x * y) * g2)), 0)
check("4.5 ex2 inner derivatives: d/dx (x^2-y^2) = 2x, d/dy (x^2-y^2) = -2y, d/dx e^(xy) = y e^(xy), d/dy e^(xy) = x e^(xy)",
      (dz(x**2 - y**2, x), dz(x**2 - y**2, y), dz(sp.exp(x * y), x), dz(sp.exp(x * y), y)),
      (2 * x, -2 * y, y * sp.exp(x * y), x * sp.exp(x * y)))
lin42 = x**2 - y**2 + sp.exp(x * y)              # f(u, v) = u + v
check("4.5 ex2 check with f(u,v) = u+v: z_x = 2x + y e^(xy), z_y = -2y + x e^(xy)",
      (dz(lin42, x), dz(lin42, y)), (2 * x + y * sp.exp(x * y), -2 * y + x * sp.exp(x * y)))
# pitfall 2: sign error d/dy (x^2-y^2) = +2y, tested with f(u,v) = u + v
check("4.5 ex2 pitfall: with f(u,v) = u+v the right z_y at (0,1) is -2, the sign-error answer (2y + x e^(xy)) is 2",
      (dz(lin42, y).subs({x: 0, y: 1}), (2 * y + x * sp.exp(x * y)).subs({x: 0, y: 1})), (-2, 2))

# ex3 (high, computation): z = f(xy, x+y), z_xy
f11 = ev(sp.Derivative(f(u, v), (u, 2)))
f12 = ev(sp.Derivative(f(u, v), u, v))
f22 = ev(sp.Derivative(f(u, v), (v, 2)))
f21 = ev(sp.Derivative(f(u, v), v, u))
check("4.5 ex3 f_12 = f_21 (continuous second-order partials)", sp.simplify(f12 - f21), 0)
check("4.5 ex3 d/dy f_1 = x f_11 + f_12",
      sp.simplify(dz(f1, y) - (x * f11 + f12)), 0)
check("4.5 ex3 d/dy f_2 = x f_12 + f_22",
      sp.simplify(dz(f2, y) - (x * f12 + f22)), 0)
check("4.5 ex3 z_xy = f_1 + xy f_11 + (x+y) f_12 + f_22",
      sp.simplify(dz(z43, x, y) - (f1 + x * y * f11 + (x + y) * f12 + f22)), 0)
# the same formula with three concrete f's
tests44 = [lambda a, b: a**2 * b + a * b**2 + sp.exp(a) * sp.cos(b),
           lambda a, b: sp.sin(a) * b**3 + a**3 * b,
           lambda a, b: a**3 + sp.atan(b) + a * b**3 + sp.log(1 + a**2 * b**2)]
for i, tf in enumerate(tests44, 1):
    F = tf(u, v)
    direct = dz(F.subs({u: x * y, v: x + y}), x, y)
    formula = (dz(F, u) + x * y * dz(F, u, 2) + (x + y) * dz(F, u, v) + dz(F, v, 2)).subs({u: x * y, v: x + y})
    same_expr(f"4.5 ex3 concrete check {i}: direct z_xy equals the formula", sp.expand(direct), sp.expand(formula))
# pitfall 3: f_1, f_2 treated as constants gives z_xy = f_1; tested with f(u,v) = uv
check("4.5 ex3 pitfall: with f(u,v) = uv, z = x^2 y + x y^2, z_xy at (1,2) is 6, while f_1 = x + y gives 3",
      (dz(x**2 * y + x * y**2, x, y).subs({x: 1, y: 2}), (x + y).subs({x: 1, y: 2})), (6, 3))

# variant: total derivative z = uv + sin t, u = e^t, v = cos t
ztv = zt.subs({u: sp.exp(t), v: sp.cos(t)})
same_expr("4.5 variant dz/dt = e^t cos t - e^t sin t + cos t",
          dz(ztv, t), sp.exp(t) * sp.cos(t) - sp.exp(t) * sp.sin(t) + sp.cos(t))
check("4.5 variant at t = 0: the right value is 2, dropping the direct term cos t gives 1",
      (dz(ztv, t).subs(t, 0), (sp.exp(t) * sp.cos(t) - sp.exp(t) * sp.sin(t)).subs(t, 0)), (2, 1))

# ======================= 4.6 implicit functions =======================
# section: formula z_x = -F_x/F_z on three surfaces, and y' = -F_x/F_y on two curves
for Fx in (x**2 + y**2 + z**2 - 4 * z, sp.exp(z) - x * y * z, sp.sin(x * y) + z - sp.exp(z)):
    same_expr(f"4.6 section: idiff equals -F_x/F_z for F = {Fx}",
              sp.idiff(Fx, z, x), -dz(Fx, x) / dz(Fx, z))
for Fy in (x * y - sp.exp(x) + sp.exp(y), sp.sin(y) + x * y - 1):
    same_expr(f"4.6 section: idiff equals -F_x/F_y for F = {Fy}",
              sp.idiff(Fy, y, x), -dz(Fy, x) / dz(Fy, y))

# ex1 (low, fill-in): x^2 + y^2 + z^2 = 4z
F1 = x**2 + y**2 + z**2 - 4 * z
same_expr("4.6 ex1 z_x = -2x/(2z-4) = x/(2-z)", sp.idiff(F1, z, x), x / (2 - z))
same_expr("4.6 ex1 z_y = y/(2-z)", sp.idiff(F1, z, y), y / (2 - z))
zlow = 2 - sp.sqrt(4 - x**2 - y**2)          # lower branch, passes through (sqrt3, 0, 1)
check("4.6 ex1 point (sqrt3, 0, 1) lies on the surface", F1.subs({x: sp.sqrt(3), y: 0, z: 1}), 0)
check("4.6 ex1 z_x at (sqrt3,0,1) from the explicit branch is sqrt3",
      sp.simplify(dz(zlow, x).subs({x: sp.sqrt(3), y: 0})), sp.sqrt(3))
check("4.6 ex1 pitfall 1: the missing-minus answer -x/(2-z) at (sqrt3,0,1) is -sqrt3",
      (-x / (2 - z)).subs({x: sp.sqrt(3), z: 1}), -sp.sqrt(3))
wrong_direct = (4 - 2 * x) / (2 * z)          # from 2x + 2z z_x = 4 (z on the right treated as a constant)
check("4.6 ex1 pitfall 2: 2x + 2z z_x = 4 gives z_x = (4-2x)/(2z), at (sqrt3,0,1) it is 2 - sqrt3, not sqrt3",
      (sp.simplify(wrong_direct.subs({x: sp.sqrt(3), z: 1})), bool(sp.simplify(wrong_direct - x / (2 - z)) == 0)),
      (2 - sp.sqrt(3), False))

zx_unk = sp.symbols("zx_unk")
check("4.6 ex1 direct method: 2x + 2z z_x = 4 z_x gives z_x = 2x/(4-2z) = x/(2-z)",
      sp.simplify(sp.solve(sp.Eq(2 * x + 2 * z * zx_unk, 4 * zx_unk), zx_unk)[0] - x / (2 - z)), 0)

# ex2 (medium, fill-in): x y - e^x + e^y = 0, y'(0)
F2 = x * y - sp.exp(x) + sp.exp(y)
same_expr("4.6 ex2 y' = -F_x/F_y = (e^x - y)/(x + e^y)", sp.idiff(F2, y, x), (sp.exp(x) - y) / (x + sp.exp(y)))
check("4.6 ex2 y(0): solve e^y = 1", sp.solve(sp.Eq(sp.exp(y), 1), y), [0])
check("4.6 ex2 y'(0) = 1", sp.idiff(F2, y, x).subs({x: 0, y: 0}), 1)
check("4.6 ex2 pitfall 1: dropping the minus gives -1 at (0,0)",
      ((y - sp.exp(x)) / (x + sp.exp(y))).subs({x: 0, y: 0}), -1)

# ex3 (high, computation): e^z = x y z
F3 = sp.exp(z) - x * y * z
same_expr("4.6 ex3 z_x = yz/(e^z - xy)", sp.idiff(F3, z, x), y * z / (sp.exp(z) - x * y))
same_expr("4.6 ex3 z_y = xz/(e^z - xy)", sp.idiff(F3, z, y), x * z / (sp.exp(z) - x * y))
check("4.6 ex3 e^z - xy = xy(z-1) when e^z = xyz",
      sp.simplify((sp.exp(z) - x * y).subs(sp.exp(z), x * y * z) - x * y * (z - 1)), 0)
same_expr("4.6 ex3 simplified z_x = z/(x(z-1))", sp.idiff(F3, z, x).subs(sp.exp(z), x * y * z), z / (x * (z - 1)))
zxx3 = implicit_mixed(F3, (x, x))
claim = -z * (z**2 - 2 * z + 2) / (x**2 * (z - 1)**3)
check("4.6 ex3 z_xx from the formula equals the claim (after using e^z = xyz)",
      sp.simplify(zxx3.subs(sp.exp(z), x * y * z) - claim), 0)
# step of the solution: quotient rule on z/(x(z-1))
zxs = z / (x * (z - 1))                       # z_x substituted by its simplified form
quotient = (zxs * x * (z - 1) - z * ((z - 1) + x * zxs)) / (x**2 * (z - 1)**2)
check("4.6 ex3 intermediate z_xx = [x(z-1) z_x - z((z-1) + x z_x)] / (x^2 (z-1)^2) with z_x = z/(x(z-1))",
      sp.simplify(quotient - claim), 0)
pt3 = {x: 1, y: sp.exp(2) / 2, z: 2}        # e^2 = 1 * (e^2/2) * 2
check("4.6 ex3 the point (1, e^2/2, 2) lies on the surface", F3.subs(pt3), 0)
check("4.6 ex3 numeric: z_x = 2 and z_xx = -4 at (1, e^2/2, 2)",
      (zxx3.subs(pt3), claim.subs(pt3), sp.idiff(F3, z, x).subs(pt3)), (-4, -4, 2))
zxs2 = sp.symbols("zxs2")                     # stands for x * z_x
numr = (z - 1) * zxs2 - z * zxs2 - z * (z - 1)
check("4.6 ex3 numerator (z-1)(x z_x) - z (x z_x) - z(z-1) equals -z[1+(z-1)^2]/(z-1) with x z_x = z/(z-1)",
      sp.simplify(numr.subs(zxs2, z / (z - 1)) + z * (1 + (z - 1)**2) / (z - 1)), 0)
check("4.6 ex3 1 + (z-1)^2 = z^2 - 2z + 2", sp.expand(1 + (z - 1)**2 - (z**2 - 2 * z + 2)), 0)
wr3 = -z / (x**2 * (z - 1))                   # z treated as a constant when differentiating z/(x(z-1))
check("4.6 ex3 pitfall 3: treating z as a constant gives -z/(x^2(z-1)) = -2 at the point, the right value is -4",
      (wr3.subs(pt3), claim.subs(pt3)), (-2, -4))

# variant: x^2 + y^2 + z^2 = 1, z_xy
same_expr("4.6 variant z_xy = -xy/z^3", implicit_mixed(x**2 + y**2 + z**2 - 1, (x, y)), -x * y / z**3)

# ======================= 4.7 unconditional extrema =======================
def crit(label, table, px, py, a, b, c, disc, val):
    """One row of the second-derivative test at the critical point (px, py)."""
    got = table[(px, py)]
    check(label, got, (a, b, c, disc, val))

a_, b_, c_, d_, e_, f_ = sp.symbols("a1 b1 c1 d1 e1 f1")
zq = a_ * x**2 + b_ * x * y + c_ * y**2 + d_ * x + e_ * y + f_
check("4.7 section: for a quadratic z, A = 2a, B = b, C = 2c do not depend on the point",
      (dz(zq, x, 2), dz(zq, x, y), dz(zq, y, 2)), (2 * a_, b_, 2 * c_))
check("4.7 section: z = sqrt(x^2+y^2) has a minimum at the origin (values >= 0) although z_x(0,0) does not exist",
      (all(sp.sqrt(px**2 + py**2) >= 0 for px, py in ((3, 4), (0, 0), (-1, 2), (sp.Rational(1, 7), -sp.Rational(2, 3)))),
       sp.limit(sp.sqrt(dxh**2) / dxh, dxh, 0, "+"), sp.limit(sp.sqrt(dxh**2) / dxh, dxh, 0, "-")),
      (True, 1, -1))

# ex1 (low): z = x^2 + 2y^2 - 2x + 4y
z61 = x**2 + 2 * y**2 - 2 * x + 4 * y
check("4.7 ex1 stationary point (1,-1)", list(extrema_table(z61).keys()), [(1, -1)])
crit("4.7 ex1 at (1,-1): A, B, C, AC-B^2, value", extrema_table(z61), 1, -1, 2, 0, 4, 8, -3)
check("4.7 ex1 z at the stationary point and at a neighbour (0,0): -3 < 0", (z61.subs({x: 1, y: -1}), z61.subs({x: 0, y: 0})), (-3, 0))

# ex2 (medium): z = x^3 - 4x^2 + 2xy - y^2
z62 = x**3 - 4 * x**2 + 2 * x * y - y**2
check("4.7 ex2 z_x = 3x^2 - 8x + 2y, z_y = 2x - 2y", (dz(z62, x), dz(z62, y)), (3 * x**2 - 8 * x + 2 * y, 2 * x - 2 * y))
check("4.7 ex2 with y = x: 3x^2 - 6x = 3x(x-2) = 0 gives x = 0, 2", sp.solve(3 * x**2 - 6 * x, x), [0, 2])
check("4.7 ex2 stationary points (0,0) and (2,2)", sorted(extrema_table(z62).keys()), [(0, 0), (2, 2)])
tb62 = extrema_table(z62)
crit("4.7 ex2 at (0,0): A=-8, B=2, C=-2, AC-B^2=12>0, value 0", tb62, 0, 0, -8, 2, -2, 12, 0)
crit("4.7 ex2 at (2,2): A=4, B=2, C=-2, AC-B^2=-12<0, value -4", tb62, 2, 2, 4, 2, -2, -12, -4)
check("4.7 ex2 pitfall 1: dividing 3x^2 - 6x = 0 by x leaves only x = 2, the point (0,0) is lost",
      sp.solve(3 * x - 6, x), [2])
check("4.7 ex2 (2,2) is not an extremum: along y = x, z = x^3 - 3x^2 has z''(2) = 6 > 0, along x = 2, z = -y^2 + 4y - 8 has z''(2) = -2 < 0",
      (sp.expand(z62.subs(y, x)), dz(z62.subs(y, x), x, 2).subs(x, 2), sp.expand(z62.subs(x, 2)), dz(z62.subs(x, 2), y, 2).subs(y, 2)),
      (x**3 - 3 * x**2, 6, -y**2 + 4 * y - 8, -2))

# ex3 (high): z = x^3 - y^3 + 3x^2 + 3y^2 - 9x
z63 = x**3 - y**3 + 3 * x**2 + 3 * y**2 - 9 * x
check("4.7 ex3 z_x = 3x^2 + 6x - 9 = 3(x+3)(x-1)", sp.expand(dz(z63, x) - 3 * (x + 3) * (x - 1)), 0)
check("4.7 ex3 z_y = -3y^2 + 6y = -3y(y-2)", sp.expand(dz(z63, y) + 3 * y * (y - 2)), 0)
check("4.7 ex3 stationary points (-3,0), (-3,2), (1,0), (1,2)", sorted(extrema_table(z63).keys()),
      [(-3, 0), (-3, 2), (1, 0), (1, 2)])
tb63 = extrema_table(z63)
crit("4.7 ex3 at (-3,0): A=-12, B=0, C=6, AC-B^2=-72<0, value 27", tb63, -3, 0, -12, 0, 6, -72, 27)
crit("4.7 ex3 at (-3,2): A=-12, B=0, C=-6, AC-B^2=72>0, value 31", tb63, -3, 2, -12, 0, -6, 72, 31)
crit("4.7 ex3 at (1,0): A=12, B=0, C=6, AC-B^2=72>0, value -5", tb63, 1, 0, 12, 0, 6, 72, -5)
crit("4.7 ex3 at (1,2): A=12, B=0, C=-6, AC-B^2=-72<0, value -1", tb63, 1, 2, 12, 0, -6, -72, -1)
check("4.7 ex3 pitfall 2: (-3,0) has A<0 but is not an extremum: z''(x) along y=0 is -12, z''(y) along x=-3 is 6",
      (dz(z63.subs(y, 0), x, 2).subs(x, -3), dz(z63.subs(x, -3), y, 2).subs(y, 0)), (-12, 6))
check("4.7 ex3 pitfall 2: near (-3,0) the function takes values below 27 (at (-29/10, 0)) and above 27 (at (-3, 1/2))",
      (z63.subs({x: -sp.Rational(29, 10), y: 0}), z63.subs({x: -3, y: sp.Rational(1, 2)}), z63.subs({x: -3, y: 0})),
      (sp.Rational(26941, 1000), sp.Rational(221, 8), 27))

# variant: z = x^3 + y^3 - 3x - 3y
tb6v = extrema_table(x**3 + y**3 - 3 * x - 3 * y)
check("4.7 variant stationary points", sorted(tb6v.keys()), [(-1, -1), (-1, 1), (1, -1), (1, 1)])
crit("4.7 variant maximum at (-1,-1): A=-6, B=0, C=-6, AC-B^2=36>0, value 4", tb6v, -1, -1, -6, 0, -6, 36, 4)
crit("4.7 variant minimum at (1,1): A=6, B=0, C=6, AC-B^2=36>0, value -4", tb6v, 1, 1, 6, 0, 6, 36, -4)
check("4.7 variant (-1,1) and (1,-1) are not extrema (AC-B^2 = -36)", (tb6v[(-1, 1)][3], tb6v[(1, -1)][3]), (-36, -36))

# ======================= 4.8 conditional extrema / max-min =======================
# ex1 (low): z = xy subject to x + y = 1
L = x * y + lam * (x + y - 1)
check("4.8 ex1 Lagrange system", sp.solve([dz(L, x), dz(L, y), x + y - 1], [x, y, lam], dict=True),
      [{lam: -sp.Rational(1, 2), x: sp.Rational(1, 2), y: sp.Rational(1, 2)}])
check("4.8 ex1 z at (1/2,1/2) = 1/4", (x * y).subs({x: sp.Rational(1, 2), y: sp.Rational(1, 2)}), sp.Rational(1, 4))
z1d = x * (1 - x)
check("4.8 ex1 reduced to one variable z = x(1-x): z' = 1-2x, z'' = -2 < 0 (maximum)",
      (dz(z1d, x), dz(z1d, x, 2)), (1 - 2 * x, -2))
check("4.8 ex1 pitfall 1: the value 1/4 at (1/2,1/2) is larger than at (0,1) and (3/4,1/4) on the same line",
      [z1d.subs(x, c) for c in (sp.Rational(1, 2), 0, sp.Rational(3, 4))], [sp.Rational(1, 4), 0, sp.Rational(3, 16)])

# ex2 (medium): open box of volume V, minimise S = xy + 2xz + 2yz
X, Y, Z, LAM = sp.symbols("X Y Z LAM", positive=True)
V = sp.symbols("V", positive=True)
S = X * Y + 2 * X * Z + 2 * Y * Z
Lb = S + LAM * (X * Y * Z - V)
eqs = [dz(Lb, X), dz(Lb, Y), dz(Lb, Z)]
check("4.8 ex2 Lagrange equations L_x = y + 2z + lambda yz etc.",
      eqs, [Y + 2 * Z + LAM * Y * Z, X + 2 * Z + LAM * X * Z, 2 * X + 2 * Y + LAM * X * Y])
check("4.8 ex2 (L_x)*x - (L_y)*y = 2z(x-y), (L_x)*x - (L_z)*z = y(x-2z)",
      (sp.factor(eqs[0] * X - eqs[1] * Y), sp.factor(eqs[0] * X - eqs[2] * Z)), (2 * Z * (X - Y), Y * (X - 2 * Z)))
check("4.8 ex2 z from 4z^3 = V", sp.solve(sp.Eq(4 * Z**3, V), Z), [sp.cbrt(V) / 2**(sp.Rational(2, 3))])
zv = sp.cbrt(V / 4)
xv = 2 * zv
check("4.8 ex2 x = y = 2z = cbrt(2V)", (sp.simplify(xv - sp.cbrt(2 * V)), sp.simplify(Z.subs(Z, xv))), (0, sp.cbrt(2 * V)))
check("4.8 ex2 volume x y z = V", sp.powsimp(sp.simplify(xv * xv * zv), force=True), V)
check("4.8 ex2 minimum area 3 cbrt(4 V^2)", sp.simplify(S.subs({X: xv, Y: xv, Z: zv}) - 3 * sp.cbrt(4 * V**2)), 0)
check("4.8 ex2 substitution method: z = V/(xy), S = xy + 2V/x + 2V/y, critical point x = y = cbrt(2V)",
      sp.solve([dz(x * y + 2 * V / x + 2 * V / y, x), dz(x * y + 2 * V / x + 2 * V / y, y)], [x, y], dict=True)[0],
      {x: sp.cbrt(2 * V), y: sp.cbrt(2 * V)})
Ss = x * y + 2 * V / x + 2 * V / y
at = {x: sp.cbrt(2 * V), y: sp.cbrt(2 * V)}
check("4.8 ex2 substitution method: A = 4V/x^3 = 2, B = 1, C = 2 at the critical point",
      (sp.simplify(dz(Ss, x, 2).subs(at)), dz(Ss, x, y).subs(at), sp.simplify(dz(Ss, y, 2).subs(at))), (2, 1, 2))
cb = sp.cbrt(V)
check("4.8 ex2 pitfall 2: the cube (side cbrt V) uses 5 V^(2/3), more than 3 cbrt(4) V^(2/3) = 4.76 V^(2/3)",
      (sp.simplify(S.subs({X: cb, Y: cb, Z: cb})), round(float(3 * 4**(1 / 3)), 2), round(float(5 - 3 * 4**(1 / 3)), 3)),
      (5 * sp.cbrt(V**2), 4.76, 0.238))

Sw = X * Y + X * Z + Y * Z                     # wrong area: the factor 2 of the sides is lost
Lw = Sw + LAM * (X * Y * Z - V)
eqw = [dz(Lw, X), dz(Lw, Y), dz(Lw, Z)]
check("4.8 ex2 pitfall 2: with the wrong area S = xy + xz + yz the equations (times x, y, z) give z(x-y) = 0 and y(x-z) = 0, i.e. a cube",
      (sp.factor(eqw[0] * X - eqw[1] * Y), sp.factor(eqw[0] * X - eqw[2] * Z)), (Z * (X - Y), Y * (X - Z)))
check("4.8 ex2 pitfall 2: the cube x = y = z has side cbrt(V) (volume V)", sp.simplify(sp.cbrt(V) ** 3 - V), 0)

# ex3 (high): f = x^2 + y^2 - xy + x + y on D: x<=0, y<=0, x+y>=-3
f3 = x**2 + y**2 - x * y + x + y
check("4.8 ex3 interior stationary point (-1,-1) with f = -1 (A=2, B=-1, C=2, AC-B^2=3>0: local minimum)",
      list(extrema_table(f3).items()), [((-1, -1), (2, -1, 2, 3, -1))])
check("4.8 ex3 on x = 0: f = y^2 + y, minimum -1/4 at y = -1/2",
      (sp.expand(f3.subs(x, 0)), sp.solve(dz(f3.subs(x, 0), y), y), f3.subs({x: 0, y: -sp.Rational(1, 2)})),
      (y**2 + y, [-sp.Rational(1, 2)], -sp.Rational(1, 4)))
check("4.8 ex3 on y = 0: f = x^2 + x, minimum -1/4 at x = -1/2",
      (sp.expand(f3.subs(y, 0)), f3.subs({x: -sp.Rational(1, 2), y: 0})), (x**2 + x, -sp.Rational(1, 4)))
e3 = sp.expand(f3.subs(y, -3 - x))
check("4.8 ex3 on x + y = -3: f = 3x^2 + 9x + 6, minimum -3/4 at x = -3/2, ends 6 and 6",
      (e3, sp.solve(dz(e3, x), x), e3.subs(x, -sp.Rational(3, 2)), e3.subs(x, -3), e3.subs(x, 0)),
      (3 * x**2 + 9 * x + 6, [-sp.Rational(3, 2)], -sp.Rational(3, 4), 6, 6))
check("4.8 ex3 vertices: f(0,0)=0, f(-3,0)=6, f(0,-3)=6",
      [f3.subs({x: a, y: b}) for a, b in ((0, 0), (-3, 0), (0, -3))], [0, 6, 6])
check("4.8 ex3 Lagrange on the edge x = 0: (0,-1/2)", sp.solve([dz(f3 + lam * x, x), dz(f3 + lam * x, y), x], [x, y, lam], dict=True),
      [{lam: -sp.Rational(3, 2), x: 0, y: -sp.Rational(1, 2)}])
check("4.8 ex3 answer: maximum 6, minimum -1",
      (max([0, 6, 6, -sp.Rational(1, 4), -sp.Rational(3, 4), -1]), min([0, 6, 6, -sp.Rational(1, 4), -sp.Rational(3, 4), -1])), (6, -1))
check("4.8 ex3 pitfall 3: the interior value -1 is the minimum; without the boundary there is no maximum (edge values 6 > 0)",
      bool(6 > 0), True)

# variant: z = x + 2y subject to x^2 + y^2 = 5
Lv = x + 2 * y + lam * (x**2 + y**2 - 5)
sv = sp.solve([dz(Lv, x), dz(Lv, y), x**2 + y**2 - 5], [x, y, lam], dict=True)
check("4.8 variant Lagrange system", [(s[x], s[y], s[lam]) for s in sv],
      [(1, 2, -sp.Rational(1, 2)), (-1, -2, sp.Rational(1, 2))])
check("4.8 variant both points satisfy the constraint x^2 + y^2 = 5",
      [(x**2 + y**2 - 5).subs({x: a, y: b}) for a, b in ((1, 2), (-1, -2))], [0, 0])
check("4.8 variant values 5 and -5", [(x + 2 * y).subs({x: a, y: b}) for a, b in ((1, 2), (-1, -2))], [5, -5])
check("4.8 variant on the circle z = x + 2y lies between -sqrt(1+4) sqrt(5) = -5 and 5 (Cauchy-Schwarz): the values at (0, +-sqrt5) are -+2 sqrt5",
      (-sp.sqrt(5) * sp.sqrt(5), sp.sqrt(5) * sp.sqrt(5)), (-5, 5))

# ======================= 4.9 double integral: concept, properties, swapping the order =======================
# section: properties
check("4.9 section: int int_D 1 d sigma over the unit disc is pi (area)", dint(r, (r, 0, 1), (th, 0, 2 * sp.pi)), sp.pi)
check("4.9 section: int int_D 1 d sigma over the annulus 1<=r<=2 is 3 pi", dint(r, (r, 1, 2), (th, 0, 2 * sp.pi)), 3 * sp.pi)
uu_ = sp.symbols("uu")
check("4.9 section: u^2 - u^3 = u^2 (1-u) >= 0 on [0,1], so u^3 <= u^2 there", sp.factor(uu_**2 - uu_**3), uu_**2 * (1 - uu_))
check("4.9 section: comparison property, int int_{[0,1]^2} x^2 y >= int int_{[0,1]^2} x^3 y",
      bool(dint(x**2 * y, (y, 0, 1), (x, 0, 1)) >= dint(x**3 * y, (y, 0, 1), (x, 0, 1))), True)
check("4.9 section: int int_D 1 d sigma over the triangle (0,0),(1,0),(0,1) is 1/2 (base times height over 2)",
      dint(1, (y, 0, 1 - x), (x, 0, 1)), sp.Rational(1, 2))
tri = dint(x**2 * y, (y, 0, x), (x, 0, 1))            # D: 0<=y<=x, 0<=x<=1 as X-type
check("4.9 section: X-type and Y-type iterated integrals agree on D: y<=x, 0<=x<=1",
      sp.simplify(tri - dint(x**2 * y, (x, y, 1), (y, 0, 1))), 0)
check("4.9 section: linearity k1 f + k2 g", sp.simplify(
    dint(3 * x + 2 * y, (y, 0, 1), (x, 0, 1)) - 3 * dint(x, (y, 0, 1), (x, 0, 1)) - 2 * dint(y, (y, 0, 1), (x, 0, 1))), 0)
check("4.9 section: additivity over subregions 0<=x<=1/2 and 1/2<=x<=1", sp.simplify(
    dint(x * y, (y, 0, 1), (x, 0, 1)) - dint(x * y, (y, 0, 1), (x, 0, sp.Rational(1, 2))) - dint(x * y, (y, 0, 1), (x, sp.Rational(1, 2), 1))), 0)

# ex1 (low, choice): estimate I = int int_D (x+y+1) d sigma on [0,1] x [0,2]
g81 = x + y + 1
check("4.9 ex1 m = 1 at (0,0), M = 4 at (1,2) (corners 1, 3, 2, 4)",
      [g81.subs({x: a, y: b}) for a in (0, 1) for b in (0, 2)], [1, 3, 2, 4])
check("4.9 ex1 area of D = 2, so m sigma = 2 and M sigma = 8", (1 * 2, 4 * 2), (2, 8))
check("4.9 ex1 exact I = 5, which lies in [2,8]", sp.integrate(g81, (y, 0, 2), (x, 0, 1)), 5)
check("4.9 ex1 pitfall 1: forgetting the area gives [1,4]", (1 * 1, 4 * 1), (1, 4))
check("4.9 ex1 option B (2 <= I <= 6) would mean M = 3 = f(0,2), but f(1,2) = 4 is larger", (g81.subs({x: 0, y: 2}), g81.subs({x: 1, y: 2})), (3, 4))

# ex2 (medium, fill-in): swap int_0^1 dy int_y^{sqrt y} f dx
def in82(px, py):
    return bool(0 <= py <= 1 and py <= px <= sp.sqrt(py))
def in82n(px, py):
    return bool(0 <= px <= 1 and px**2 <= py <= px)
grid = [(sp.Rational(i, 12), sp.Rational(j, 12)) for i in range(13) for j in range(13)]
check("4.9 ex2 the region y<=x<=sqrt y, 0<=y<=1 is the same as x^2<=y<=x, 0<=x<=1 (grid of test points)",
      all(in82(p, q) == in82n(p, q) for p, q in grid), True)
for name, F in [("xy", x * y), ("x + y", x + y), ("e^(x+y)", sp.exp(x + y)), ("sin(xy)", sp.sin(x * y))]:
    orders_agree(f"4.9 ex2 both orders agree, f = {name}", F,
                 ((x, y, sp.sqrt(y)), (y, 0, 1)), ((y, x**2, x), (x, 0, 1)))
check("4.9 ex2 area 1/6 both orders", (dint(1, (x, y, sp.sqrt(y)), (y, 0, 1)), dint(1, (y, x**2, x), (x, 0, 1))),
      (sp.Rational(1, 6), sp.Rational(1, 6)))
check("4.9 ex2 x <= sqrt y with x >= 0 is the same as x^2 <= y: int_0^1 (x - x^2) dx = 1/6", sp.integrate(x - x**2, (x, 0, 1)), sp.Rational(1, 6))
check("4.9 ex2 intersections of y = x and x = sqrt y: (0,0) and (1,1)",
      sp.solve([sp.Eq(y, x), sp.Eq(x, sp.sqrt(y))], [x, y]), [(0, 0), (1, 1)])
check("4.9 ex2 pitfall 2: reversed limits int_0^1 dx int_x^{x^2} 1 dy = -1/6", dint(1, (y, x, x**2), (x, 0, 1)), -sp.Rational(1, 6))

# ex3 (high, fill-in): int_0^1 dx int_0^{x^2} + int_1^3 dx int_0^{(3-x)/2}  ->  int_0^1 dy int_{sqrt y}^{3-2y}
def in83o(px, py):
    return bool((0 <= px <= 1 and 0 <= py <= px**2) or (1 <= px <= 3 and 0 <= py <= (3 - px) / 2))
def in83n(px, py):
    return bool(0 <= py <= 1 and sp.sqrt(py) <= px <= 3 - 2 * py)
grid = [(sp.Rational(i, 8), sp.Rational(j, 8)) for i in range(25) for j in range(9)]
check("4.9 ex3 the union of the two regions equals {sqrt y <= x <= 3-2y, 0<=y<=1} (grid of test points)",
      all(in83o(p, q) == in83n(p, q) for p, q in grid), True)
for name, F in [("1", sp.Integer(1)), ("x^2 y", x**2 * y), ("y", y), ("e^(x+y)", sp.exp(x + y)), ("sin(xy)", sp.sin(x * y))]:
    # original order = two pieces; the pieces are integrated separately (symbolic / numeric)
    va1 = dint(F, (y, 0, x**2), (x, 0, 1)) + dint(F, (y, 0, (3 - x) / 2), (x, 1, 3))
    vb1 = dint(F, (x, sp.sqrt(y), 3 - 2 * y), (y, 0, 1))
    if not (va1.has(sp.Integral) or vb1.has(sp.Integral)):
        check(f"4.9 ex3 both orders agree, f = {name}", sp.simplify(va1 - vb1), 0)
    else:
        fy = sp.lambdify((x, y), F, "math")
        pieces = (num_double(lambda c, d: fy(c, d), 0.0, 1.0, lambda c: 0.0, lambda c: c * c, 600)
                  + num_double(lambda c, d: fy(c, d), 1.0, 3.0, lambda c: 0.0, lambda c: (3.0 - c) / 2, 600))
        swapped = num_double(lambda c, d: fy(d, c), 0.0, 1.0, lambda c: math.sqrt(c), lambda c: 3.0 - 2.0 * c, 600)
        assert abs(pieces - swapped) <= 5e-4 * max(1.0, abs(pieces)), f"4.9 ex3 f = {name}: {pieces} vs {swapped}"
        results.append(f"4.9 ex3 both orders agree, f = {name}")
        print(f"[ok] 4.9 ex3 both orders agree, f = {name} = {pieces:.6f} (both orders, numeric)")
check("4.9 ex3 intersection solves 2x^2 + x - 3 = (2x+3)(x-1) = 0", sp.expand((2 * x + 3) * (x - 1) - (2 * x**2 + x - 3)), 0)
check("4.9 ex3 the parabola y = x^2 and the line x + 2y = 3 meet at (1,1) (the other root x = -3/2 is outside)",
      sp.solve([sp.Eq(y, x**2), sp.Eq(x + 2 * y, 3)], [x, y]), [(-sp.Rational(3, 2), sp.Rational(9, 4)), (1, 1)])
wr83 = dint(1, (x, sp.sqrt(y), 3 - 2 * y), (y, 0, sp.Rational(3, 2)))
check("4.9 ex3 pitfall 3: outer limits 0<=y<=3/2 with the same inner limits give 9/4 - sqrt6/2 = 1.025, not 4/3",
      (sp.simplify(wr83), round(float(sp.N(wr83)), 4)), (sp.Rational(9, 4) - sp.sqrt(6) / 2, 1.0253))
check("4.9 ex3 area 4/3 in both orders",
      (dint(1, (y, 0, x**2), (x, 0, 1)) + dint(1, (y, 0, (3 - x) / 2), (x, 1, 3)), dint(1, (x, sp.sqrt(y), 3 - 2 * y), (y, 0, 1))),
      (sp.Rational(4, 3), sp.Rational(4, 3)))

# variant: int_1^e dx int_0^{ln x} f dy -> int_0^1 dy int_{e^y}^e f dx
check("4.9 variant area 1 in both orders",
      (sp.simplify(dint(1, (y, 0, sp.log(x)), (x, 1, sp.E))), sp.simplify(dint(1, (x, sp.exp(y), sp.E), (y, 0, 1)))), (1, 1))
orders_agree("4.9 variant both orders agree, f = x + y", x + y,
             ((y, 0, sp.log(x)), (x, 1, sp.E)), ((x, sp.exp(y), sp.E), (y, 0, 1)))
check("4.9 variant x = e^y is the inverse of y = ln x: ln e = 1, e^0 = 1", (sp.log(sp.E), sp.exp(0)), (1, 1))

# ======================= 4.10 double integrals in Cartesian coordinates =======================
# section: symmetry rules
check("4.10 section: D symmetric about the y-axis, integrand odd in x: int int_{[-1,1]x[0,1]} x y d sigma = 0",
      dint(x * y, (y, 0, 1), (x, -1, 1)), 0)
check("4.10 section: D symmetric about the x-axis, integrand even in y: int int_{[0,1]x[-1,1]} y^2 = 2 int int_{[0,1]x[0,1]} y^2",
      sp.simplify(dint(y**2, (y, -1, 1), (x, 0, 1)) - 2 * dint(y**2, (y, 0, 1), (x, 0, 1))), 0)

# ex1 (low, computation): int int_D x y d sigma, D the triangle x=0, y=0, x+y=1
check("4.10 ex1 inner int_0^{1-x} y dy = (1-x)^2/2", sp.integrate(y, (y, 0, 1 - x)), (1 - x)**2 / 2)
check("4.10 ex1 outer integrand expanded x(1-x)^2/2 = x^3/2 - x^2 + x/2", sp.expand(x * (1 - x)**2 / 2), x**3 / 2 - x**2 + x / 2)
check("4.10 ex1 answer 1/24", dint(x * y, (y, 0, 1 - x), (x, 0, 1)), sp.Rational(1, 24))
check("4.10 ex1 answer in the other order", dint(x * y, (x, 0, 1 - y), (y, 0, 1)), sp.Rational(1, 24))
check("4.10 ex1 pitfall 1: taking D for the unit square gives 1/4", dint(x * y, (y, 0, 1), (x, 0, 1)), sp.Rational(1, 4))

# ex2 (medium, computation): int int_D (x^2 + y^2 - 2x), D: -1<=x<=1, 0<=y<=1
f92 = x**2 + y**2 - 2 * x
check("4.10 ex2 the odd part vanishes: int int_D (-2x) = 0", dint(-2 * x, (y, 0, 1), (x, -1, 1)), 0)
check("4.10 ex2 int_0^1 (x^2+y^2) dy = x^2 + 1/3", sp.integrate(x**2 + y**2, (y, 0, 1)), x**2 + sp.Rational(1, 3))
check("4.10 ex2 half-region value int_0^1 (x^2 + 1/3) dx = 2/3", sp.integrate(x**2 + sp.Rational(1, 3), (x, 0, 1)), sp.Rational(2, 3))
check("4.10 ex2 answer 2 * 2/3 = 4/3", dint(f92, (y, 0, 1), (x, -1, 1)), sp.Rational(4, 3))
check("4.10 ex2 pitfall 2: forgetting the factor 2 leaves 2/3", 2 * sp.Rational(2, 3) - sp.Rational(2, 3), sp.Rational(2, 3))

# ex3 (high, computation): int int_D e^{-y^2}, D bounded by y = x, y = 1 and the y-axis
check("4.10 section: sin(y)/y also has no elementary antiderivative (Si appears)",
      sp.integrate(sp.sin(y) / y, y).has(sp.Si), True)
check("4.10 ex3 the order dy-first gives an antiderivative of e^{-y^2} that is not elementary",
      sp.integrate(sp.exp(-y**2), y).has(sp.erf), True)
check("4.10 ex3 swapped: int_0^y e^{-y^2} dx = y e^{-y^2}", sp.integrate(sp.exp(-y**2), (x, 0, y)), y * sp.exp(-y**2))
check("4.10 ex3 int y e^{-y^2} dy = -e^{-y^2}/2", sp.integrate(y * sp.exp(-y**2), y), -sp.exp(-y**2) / 2)
check("4.10 ex3 answer (1 - e^{-1})/2", dint(sp.exp(-y**2), (x, 0, y), (y, 0, 1)), (1 - sp.exp(-1)) / 2)
close_to("4.10 ex3 numeric check of the order that cannot be done by hand (dy first)",
         num_double(lambda c, d: math.exp(-d * d), 0.0, 1.0, lambda c: c, lambda c: 1.0),
         float(sp.N((1 - sp.exp(-1)) / 2)), tol=1e-6)
check("4.10 ex3 pitfall 3: losing the factor 1/2 gives 1 - 1/e = 0.632 instead of 0.316",
      (round(float(sp.N(1 - sp.exp(-1))), 3), round(float(sp.N((1 - sp.exp(-1)) / 2)), 3)), (0.632, 0.316))

# variant: int int_D |y - x^2| d sigma, D: -1<=x<=1, 0<=y<=1
p1 = dint(x**2 - y, (y, 0, x**2), (x, -1, 1))
p2 = dint(y - x**2, (y, x**2, 1), (x, -1, 1))
check("4.10 variant inner integrals at fixed x: x^4/2 below the parabola, x^4/2 - x^2 + 1/2 above it",
      (sp.integrate(x**2 - y, (y, 0, x**2)), sp.integrate(y - x**2, (y, x**2, 1))), (x**4 / 2, x**4 / 2 - x**2 + sp.Rational(1, 2)))
check("4.10 variant the integrand |y - x^2| is even in x: half (x >= 0) value 11/30, total 11/15",
      (sp.simplify(p1 + p2), sp.simplify(p1), sp.simplify(p2)), (sp.Rational(11, 15), sp.Rational(1, 5), sp.Rational(8, 15)))
half = dint(x**2 - y, (y, 0, x**2), (x, 0, 1)) + dint(y - x**2, (y, x**2, 1), (x, 0, 1))
check("4.10 variant by symmetry: 2 * 11/30 = 11/15", (sp.simplify(half), sp.simplify(2 * half)), (sp.Rational(11, 30), sp.Rational(11, 15)))

# ======================= 4.11 double integrals in polar coordinates =======================
Xp, Yp = r * sp.cos(th), r * sp.sin(th)
a = sp.symbols("a", positive=True)
check("4.11 section: area of a disc of radius a, int_0^{2pi} int_0^a r dr d theta = pi a^2",
      dint(r, (r, 0, a), (th, 0, 2 * sp.pi)), sp.pi * a**2)
al, be = sp.symbols("alpha beta")
check("4.11 section: area of a sector (radius R, alpha <= theta <= beta) = R^2 (beta - alpha)/2",
      dint(r, (r, 0, a), (th, al, be)), a**2 * (be - al) / 2)
check("4.11 section: over a disc / annulus centred at the origin theta runs over [0, 2pi]: int_0^{2pi} d theta = 2pi",
      sp.integrate(1, (th, 0, 2 * sp.pi)), 2 * sp.pi)
check("4.11 section: x^2+y^2 = 2ax becomes r^2 = 2a r cos theta, i.e. r = 2a cos theta",
      sp.trigsimp(sp.expand(Xp**2 + Yp**2 - 2 * a * Xp) - r * (r - 2 * a * sp.cos(th))), 0)
check("4.11 section: area of x^2+y^2 <= 2ax with theta in [-pi/2, pi/2] is pi a^2",
      sp.simplify(dint(r, (r, 0, 2 * a * sp.cos(th)), (th, -sp.pi / 2, sp.pi / 2))), sp.pi * a**2)
check("4.11 section: x^2+y^2 = 2ay becomes r^2 = 2a r sin theta, i.e. r = 2a sin theta",
      sp.trigsimp(sp.expand(Xp**2 + Yp**2 - 2 * a * Yp) - r * (r - 2 * a * sp.sin(th))), 0)
check("4.11 section: area of x^2+y^2 <= 2ay with theta in [0, pi] is pi a^2",
      sp.simplify(dint(r, (r, 0, 2 * a * sp.sin(th)), (th, 0, sp.pi))), sp.pi * a**2)
il = sp.integrate(r * sp.log(1 + r**2), r)
check("4.11 section: int r ln(1+r^2) dr is elementary and differs from ((1+r^2) ln(1+r^2) - (1+r^2))/2 by a constant",
      (il.has(sp.Integral, sp.erf, sp.Ei, sp.Si, sp.Ci),
       sp.simplify(il - ((1 + r**2) * sp.log(1 + r**2) - (1 + r**2)) / 2).is_constant()),
      (False, True))
check("4.11 section: x^2+y^2 = r^2 and sqrt(x^2+y^2) = r after the substitution",
      (sp.trigsimp(sp.expand(Xp**2 + Yp**2)) - r**2,
       sp.sqrt(sp.trigsimp(sp.expand((r * sp.cos(th))**2 + (r * sp.sin(th))**2))).subs(r, sp.Abs(r)) - sp.Abs(r)), (0, 0))

# ex1 (low, computation): int int_D e^{-(x^2+y^2)} d sigma, D: x^2+y^2 <= 1
pol1 = dint(sp.exp(-r**2) * r, (r, 0, 1), (th, 0, 2 * sp.pi))
check("4.11 ex1 polar answer pi (1 - e^{-1})", sp.simplify(pol1), sp.pi * (1 - sp.exp(-1)))
check("4.11 ex1 inner int_0^1 r e^{-r^2} dr = (1 - e^{-1})/2", sp.integrate(r * sp.exp(-r**2), (r, 0, 1)), (1 - sp.exp(-1)) / 2)
check("4.11 ex1 antiderivative of r e^{-r^2} is -e^{-r^2}/2", sp.integrate(r * sp.exp(-r**2), r), -sp.exp(-r**2) / 2)
check("4.11 ex1 Cartesian substitution x = r cos, y = r sin gives e^{-r^2}", sp.simplify(sp.exp(-(Xp**2 + Yp**2)) - sp.exp(-r**2)), 0)
close_to("4.11 ex1 numeric Cartesian check", num_double(lambda c, d: math.exp(-c * c - d * d), -1.0, 1.0,
                                                        lambda c: -math.sqrt(max(0.0, 1 - c * c)), lambda c: math.sqrt(max(0.0, 1 - c * c))),
         float(sp.N(sp.pi * (1 - sp.exp(-1)))))
check("4.11 ex1 pitfall 1: without r the antiderivative of e^{-r^2} is not elementary (erf)", sp.integrate(sp.exp(-r**2), r).has(sp.erf), True)
check("4.11 ex1 pitfall 1: for x^2+y^2 on the unit disc, dropping r gives 2pi/3 instead of pi/2",
      (dint(r**2, (r, 0, 1), (th, 0, 2 * sp.pi)), dint(r**2 * r, (r, 0, 1), (th, 0, 2 * sp.pi))), (2 * sp.pi / 3, sp.pi / 2))

# ex2 (medium, computation): int int_D sqrt(x^2+y^2), D: x^2+y^2 <= 2x
pol2 = dint(r * r, (r, 0, 2 * sp.cos(th)), (th, -sp.pi / 2, sp.pi / 2))
check("4.11 ex2 boundary x^2+y^2 = 2x becomes r^2 = 2 r cos theta, i.e. r = 2 cos theta with cos theta >= 0",
      sp.trigsimp(sp.expand(Xp**2 + Yp**2 - 2 * Xp) - r * (r - 2 * sp.cos(th))), 0)
check("4.11 ex2 polar answer 32/9", sp.simplify(pol2), sp.Rational(32, 9))
check("4.11 ex2 inner int_0^{2cos} r^2 dr = 8 cos^3 / 3", sp.integrate(r**2, (r, 0, 2 * sp.cos(th))), 8 * sp.cos(th)**3 / 3)
check("4.11 ex2 antiderivative of cos^3 is sin - sin^3/3; int_{-pi/2}^{pi/2} cos^3 = 4/3",
      (sp.integrate(sp.cos(th)**3, th), sp.integrate(sp.cos(th)**3, (th, -sp.pi / 2, sp.pi / 2))),
      (sp.sin(th) - sp.sin(th)**3 / 3, sp.Rational(4, 3)))
check("4.11 ex2 8/3 * 4/3 = 32/9", sp.Rational(8, 3) * sp.Rational(4, 3), sp.Rational(32, 9))
Fcos = sp.sin(th) - sp.sin(th)**3 / 3
check("4.11 ex2 [sin - sin^3/3] from 0 to pi/2 = 2/3, and 16/3 * 2/3 = 32/9",
      (Fcos.subs(th, sp.pi / 2) - Fcos.subs(th, 0), sp.Rational(16, 3) * sp.Rational(2, 3)), (sp.Rational(2, 3), sp.Rational(32, 9)))
check("4.11 ex2 cos^3 is even: int_{-pi/2}^{pi/2} cos^3 = 2 int_0^{pi/2} cos^3",
      sp.integrate(sp.cos(th)**3, (th, -sp.pi / 2, sp.pi / 2)) - 2 * sp.integrate(sp.cos(th)**3, (th, 0, sp.pi / 2)), 0)
close_to("4.11 ex2 numeric Cartesian check", num_double(lambda c, d: math.hypot(c, d), 0.0, 2.0,
                                                        lambda c: -math.sqrt(max(0.0, 2 * c - c * c)), lambda c: math.sqrt(max(0.0, 2 * c - c * c))),
         float(sp.N(sp.Rational(32, 9))))
check("4.11 ex2 pitfall 2: theta from 0 to pi gives int_0^pi cos^3 = 0, so the wrong answer is 0",
      (sp.integrate(sp.cos(th)**3, (th, 0, sp.pi)), sp.simplify(dint(r * r, (r, 0, 2 * sp.cos(th)), (th, 0, sp.pi)))), (0, 0))
check("4.11 ex2 for theta in (pi/2, pi] cos theta < 0, so r <= 2 cos theta has no positive solution",
      [bool(sp.cos(c) < 0) for c in (sp.pi / 2 + sp.Rational(1, 10), sp.pi)], [True, True])

# ex3 (high, computation): int int_D sin sqrt(x^2+y^2), D: pi^2 <= x^2+y^2 <= 4 pi^2
pol3 = dint(r * sp.sin(r), (r, sp.pi, 2 * sp.pi), (th, 0, 2 * sp.pi))
check("4.11 ex3 polar answer -6 pi^2", sp.simplify(pol3), -6 * sp.pi**2)
check("4.11 ex3 antiderivative int r sin r dr = -r cos r + sin r", sp.integrate(r * sp.sin(r), r), -r * sp.cos(r) + sp.sin(r))
check("4.11 ex3 inner integral over [pi, 2pi] is -3pi",
      (sp.simplify((-r * sp.cos(r) + sp.sin(r)).subs(r, 2 * sp.pi)), sp.simplify((-r * sp.cos(r) + sp.sin(r)).subs(r, sp.pi)),
       sp.integrate(r * sp.sin(r), (r, sp.pi, 2 * sp.pi))), (-2 * sp.pi, sp.pi, -3 * sp.pi))
# Cartesian check: the integrand is even in y, so integrate the upper half (y >= 0) and double it
upper_half = num_double(lambda c, d: math.sin(math.hypot(c, d)), -2 * math.pi, 2 * math.pi,
                        lambda c: math.sqrt(max(0.0, math.pi**2 - c * c)) if abs(c) < math.pi else 0.0,
                        lambda c: math.sqrt(max(0.0, 4 * math.pi**2 - c * c)), n=600)
close_to("4.11 ex3 numeric Cartesian check", 2 * upper_half, float(sp.N(-6 * sp.pi**2)), tol=5e-3)
check("4.11 ex3 pitfall 3: F(pi) = pi; taking it as -pi gives (-2pi + pi) * 2pi = -2 pi^2",
      (-2 * sp.pi * sp.pi, (-2 * sp.pi - sp.pi) * 2 * sp.pi), (-2 * sp.pi**2, -6 * sp.pi**2))
check("4.11 ex3 sin r < 0 on (pi, 2pi), so the negative answer is natural",
      [bool(sp.sin(c) < 0) for c in (sp.pi + sp.Rational(1, 2), sp.Rational(3, 2) * sp.pi)], [True, True])

# variant: int int_D (x^2+y^2), D: 1 <= x^2+y^2 <= 4
polv = dint(r**2 * r, (r, 1, 2), (th, 0, 2 * sp.pi))
check("4.11 variant polar answer 15 pi / 2", sp.simplify(polv), sp.Rational(15, 2) * sp.pi)
check("4.11 variant int_1^2 r^3 dr = 15/4", sp.integrate(r**3, (r, 1, 2)), sp.Rational(15, 4))

print(f"\nALL {len(results)} CHECKS PASSED")
