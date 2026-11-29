# -*- coding: utf-8 -*-
"""Chapter 5 (infinite series) answer verification with SymPy + mpmath.

Run:  python tools/verify/ch05.py
Every check corresponds to an example / variant / pitfall claim in docs/ch05/*.md.
Layout of each page: 3 examples (difficulty low / medium / high) + 1 collapsible variant.

How series claims are verified:
  * limit of a general term, of a ratio u_{n+1}/u_n, or of a comparison quotient u_n/(1/n^p): sp.limit
  * sum of a convergent series: sp.Sum(...).doit() when SymPy evaluates it exactly,
    otherwise partial sums (math.fsum) plus two independent numerical estimates (mpmath.nsum and
    Euler's transform)
  * divergence: exact partial sums when available (geometric / harmonic), otherwise a rigorous
    term-by-term lower bound S_N >= N*c with c > 0, or partial sums that keep two different
    accumulation points
  * Leibniz test: u_n -> 0 (sp.limit), u_n decreasing (sign of f'(x) for the function f behind u_n,
    plus a numeric spot check), then the sum numerically
  * power series: ratio of consecutive coefficients (absolute value) -> rho, R = 1/rho;
    for series with missing terms the ratio of consecutive TERMS; endpoints judged one by one
Only ASCII is printed (Windows console).

Pitfall avoided on purpose: sp.limit(harmonic(n, 1/2), n, oo) returns zeta(1/2) < 0 (analytic
continuation), which is wrong for an increasing positive sequence, so divergence of p-series with
p < 1 is never asserted through that limit.
"""
import math

import mpmath as mp
import sympy as sp

n, k, N = sp.symbols("n k N", integer=True, positive=True)  # N: upper limit of a partial sum
x = sp.symbols("x", positive=True)  # stands for |x| > 0, and for the variable of f(x) in Leibniz
a, b, p = sp.symbols("a b p", positive=True)
results = []


def same(got, want):
    """SymPy expressions: equal, or difference simplifies to 0.  Lists / tuples: element-wise.  Otherwise ==."""
    if isinstance(got, sp.Basic) and isinstance(want, sp.Basic):
        return bool(got == want or sp.simplify(got - want) == 0)
    if isinstance(got, (list, tuple)) and isinstance(want, (list, tuple)):
        return len(got) == len(want) and all(same(g, w) for g, w in zip(got, want))
    return got == want


def check(label, got, want):
    """got/want: SymPy expressions (equal, or difference simplifies to 0), lists/tuples of them, or plain values."""
    assert same(got, want), f"{label}: got {got}, want {want}"
    results.append(label)
    print(f"[ok] {label} = {got}")


def lim(expr):
    return sp.limit(expr, n, sp.oo)


def ratio(u):
    """u_{n+1}/u_n, simplified."""
    return sp.simplify(u.subs(n, n + 1) / u)


def sgn(j):
    """(-1)^(j-1) as a Python int."""
    return 1 if j % 2 else -1


def fsum(term, count):
    """Float partial sum term(1) + ... + term(count)."""
    return math.fsum(term(j) for j in range(1, count + 1))


def alt_sum(term, count):
    """Float partial sum of term(1) - term(2) + term(3) - ... (term > 0)."""
    return fsum(lambda j: sgn(j) * term(j), count)


def euler_tail(u, start, depth=45):
    """sum_{j>=start} (-1)^(j-1) u(j) by Euler's transform (u smooth and decreasing):
    sum_{j>=0} (-1)^j a_j = sum_{m>=0} (-1)^m Delta^m a_0 / 2^(m+1) with a_j = u(start + j)."""
    d = [u(start + i) for i in range(depth + 1)]
    total = 0.0
    for m in range(depth + 1):
        total += d[0] / 2 ** (m + 1) * (1 if m % 2 == 0 else -1)
        d = [d[i + 1] - d[i] for i in range(len(d) - 1)]
    return total if start % 2 == 1 else -total


def alt_converges(label, u):
    """Series sum_{j>=1} (-1)^(j-1) u(j), u a Python callable that decreases to 0.
    Reference value = S_1000 + Euler tail.  It must agree with mpmath.nsum, and, u being
    decreasing, every partial sum S_N (N = 10^3, 10^4, 10^5) must lie within u(N+1) of it."""
    ref = alt_sum(u, 1000) + euler_tail(u, 1001)
    nsum_val = float(mp.nsum(lambda j: u(j) if int(j) % 2 else -u(j), [1, mp.inf], method="shanks"))
    assert abs(ref - nsum_val) < 1e-6, f"{label}: nsum {nsum_val} vs Euler {ref}"
    for Nv in (10**3, 10**4, 10**5):
        S = alt_sum(u, Nv)
        assert abs(S - ref) <= u(Nv + 1), f"{label}: S_{Nv} = {S} not within u(N+1) of {ref}"
    results.append(label)
    print(f"[ok] {label} = {ref:.8f}")


def alt_diverges(label, u, odd_limit, even_limit, tol):
    """The partial sums of sum (-1)^(j-1) u(j) with u(j) -> L != 0 split into two branches.
    Asserts |S_odd(N) - odd_limit| < tol and |S_even(N) - even_limit| < tol at N = 10^3 and 10^4."""
    for Nv in (10**3, 10**4):
        S_odd, S_even = alt_sum(u, Nv + 1), alt_sum(u, Nv)
        assert abs(S_odd - odd_limit) < tol and abs(S_even - even_limit) < tol, f"{label}: {S_odd}, {S_even}"
    results.append(label)
    print(f"[ok] {label} = odd {odd_limit:.4f}, even {even_limit:.4f}")


def decreasing_from(label, u, start, count=5000):
    """Numeric spot check: u(j) > u(j+1) for j = start .. start+count-1 (float callable)."""
    assert all(u(j) > u(j + 1) for j in range(start, start + count)), f"{label}: not decreasing"
    results.append(label)
    print(f"[ok] {label} = True")


# ======================= 5.1 concepts / properties / standard series =======================
u, v = sp.Function("u"), sp.Function("v")
c = sp.symbols("c")

check("5.1 section: S_N(u+v) - S_N(u) - S_N(v) = 0 for arbitrary u, v (N = 1..6)",
      [sp.expand(sp.Sum(u(k) + v(k), (k, 1, m)).doit() - sp.Sum(u(k), (k, 1, m)).doit()
                 - sp.Sum(v(k), (k, 1, m)).doit()) for m in range(1, 7)], [0] * 6)
check("5.1 section: S_N(c u) = c S_N(u)",
      sp.simplify(sp.Sum(c * u(k), (k, 1, N)) - c * sp.Sum(u(k), (k, 1, N))), 0)
check("5.1 section: partial sums of 1 - 1 + 1 - 1 + ... are 1, 0, 1, 0, ... (no limit: divergent)",
      [int(fsum(sgn, m)) for m in (1, 2, 3, 4, 1001, 1000)], [1, 0, 1, 0, 1, 0])
check("5.1 section: ... but grouped in pairs, (1-1) + (1-1) + ..., every partial sum is 0 (convergent)",
      [sum(sgn(2 * i - 1) + sgn(2 * i) for i in range(1, m + 1)) for m in (1, 2, 50)], [0, 0, 0])
# property 1 (multiplying by a constant) and property 3 (dropping finitely many terms)
check("5.1 section: property 1, sum 3*(1/2^n) = 3 * sum 1/2^n (same behaviour, sum multiplied by 3)",
      (sp.Sum(3 / 2**k, (k, 1, sp.oo)).doit(), 3 * sp.Sum(1 / 2**k, (k, 1, sp.oo)).doit()), (3, 3))
check("5.1 section: property 3, partial sums of the series that starts at k = 3 equal S_N - S_2 (arbitrary u, N = 3..7)",
      [sp.expand(sp.Sum(u(k), (k, 3, Nv)).doit() - sp.Sum(u(k), (k, 1, Nv)).doit() + sp.Sum(u(k), (k, 1, 2)).doit())
       for Nv in range(3, 8)], [0] * 5)
check("5.1 section: property 3, dropping the first two terms: sum_{n>=3} 1/2^n still converges ((1/8)/(1 - 1/2) = 1/4), sum_{n>=3} 1/n still diverges",
      (sp.Sum(1 / 2**n, (n, 3, sp.oo)).doit(), sp.Sum(1 / n, (n, 3, sp.oo)).doit()), (sp.Rational(1, 4), sp.oo))

# geometric series: sum_{k=0}^{N} q^k = (1 - q^{N+1})/(1 - q);  sum = a/(1-q) when |q| < 1
for qv in (sp.Rational(2, 3), -sp.Rational(1, 2), sp.Rational(3, 2), 3):
    check(f"5.1 section: geometric series q = {qv}: partial sum (k = 0..N) equals (1 - q^(N+1))/(1 - q)",
          sp.simplify(sp.Sum(qv**k, (k, 0, N)).doit() - (1 - qv**(N + 1)) / (1 - qv)), 0)
check("5.1 section: |q| < 1 (q = 2/3): partial sums -> 1/(1 - q) = 3",
      sp.limit(sp.Sum(sp.Rational(2, 3)**k, (k, 0, N)).doit(), N, sp.oo), 3)
check("5.1 section: |q| < 1 (q = -1/2): |S_N - 1/(1-q)| = |q|^N/3 -> 0 although S_N oscillates",
      sp.limit(sp.Rational(1, 2)**N / 3, N, sp.oo), 0)
check("5.1 section: q = -1/2: sum_{k>=0} q^k = 1/(1 - q) = 2/3",
      sp.Sum((-sp.Rational(1, 2))**k, (k, 0, sp.oo)).doit(), sp.Rational(2, 3))
check("5.1 section: |q| > 1 (q = 3/2): partial sums -> +oo (divergent)",
      sp.limit(sp.Sum(sp.Rational(3, 2)**k, (k, 0, N)).doit(), N, sp.oo), sp.oo)
check("5.1 section: |q| > 1 (q = -2): |terms| = 2^k -> +oo (divergent)", sp.limit(2**k, k, sp.oo), sp.oo)

# p-series: p > 1 converges, p <= 1 diverges
check("5.1 section: p-series p = 1 (harmonic series) diverges", sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)
for pv in (sp.Rational(1, 2), sp.Rational(1, 3)):
    check(f"5.1 section: p-series p = {pv} diverges: k^-p >= N^-p for k <= N, so S_N >= N^(1-p) -> +oo",
          sp.limit(N**(1 - pv), N, sp.oo), sp.oo)
    check(f"5.1 section: p-series p = {pv}: numeric confirmation S_10^4 >= (10^4)^(1-p)",
          bool(fsum(lambda j: j**-float(pv), 10**4) >= 10**4 * (10**4)**-float(pv)), True)
check("5.1 section: p-series p = 3/2 converges (sum = zeta(3/2) = 2.612...)",
      round(float(sp.Sum(1 / n**sp.Rational(3, 2), (n, 1, sp.oo)).doit()), 3), 2.612)
check("5.1 section: p-series p = 2 converges (sum = pi^2/6)", sp.Sum(1 / n**2, (n, 1, sp.oo)).doit(), sp.pi**2 / 6)
check("5.1 section: p-series p = 3 converges (sum = zeta(3) = 1.202...)",
      round(float(sp.Sum(1 / n**3, (n, 1, sp.oo)).doit()), 3), 1.202)

# ex1 (low, choice): which series converges
uA = sp.Rational(3, 2)**n
check("5.1 ex1 A: partial sum of (3/2)^k, k = 1..N, is 3*(3/2)^N - 3",
      sp.expand(sp.Sum(uA, (n, 1, N)).doit()), 3 * sp.Rational(3, 2)**N - 3)
check("5.1 ex1 A: |q| = 3/2 > 1, partial sums -> +oo, divergent",
      sp.limit(3 * sp.Rational(3, 2)**N - 3, N, sp.oo), sp.oo)
check("5.1 ex1 B: lim n/(n+1) = 1, the general term does not tend to 0", lim(n / (n + 1)), 1)
check("5.1 ex1 B: partial sum sum_{k=1}^{N} k/(k+1) = N + 1 - H_{N+1} (checked at N = 1..6)",
      [sp.simplify(sp.Sum(k / (k + 1), (k, 1, m)).doit() - (m + 1 - sp.harmonic(m + 1))) for m in range(1, 7)],
      [0] * 6)
check("5.1 ex1 B: N + 1 - H_{N+1} -> +oo, divergent", sp.limit(N + 1 - sp.harmonic(N + 1), N, sp.oo), sp.oo)
check("5.1 ex1 C: |q| = 2/3 < 1, geometric series converges with sum a/(1-q) = (2/3)/(1/3) = 2",
      sp.Sum(sp.Rational(2, 3)**n, (n, 1, sp.oo)).doit(), 2)
check("5.1 ex1 C: a/(1 - q) with a = q = 2/3 is 2", sp.Rational(2, 3) / (1 - sp.Rational(2, 3)), 2)
check("5.1 ex1 D: lim 1/n = 0", lim(1 / n), 0)
check("5.1 ex1 D: ... but the harmonic series diverges", sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)

# ex2 (medium, fill-in): sum of 1/(n(n+1))
check("5.1 ex2 step 1: 1/(n(n+1)) = 1/n - 1/(n+1)", sp.apart(1 / (n * (n + 1)), n), 1 / n - 1 / (n + 1))
check("5.1 ex2 step 2: S_N = 1 - 1/(N+1)",
      sp.simplify(sp.Sum(1 / (k * (k + 1)), (k, 1, N)).doit() - (1 - 1 / (N + 1))), 0)
check("5.1 ex2 step 3: lim S_N = 1", sp.limit(1 - 1 / (N + 1), N, sp.oo), 1)
check("5.1 ex2 answer: sum 1/(n(n+1)) = 1", sp.Sum(1 / (n * (n + 1)), (n, 1, sp.oo)).doit(), 1)
check("5.1 ex2 pitfall 2: lim u_n = 0 although the sum is 1 (the sum is NOT the limit of u_n)",
      lim(1 / (n * (n + 1))), 0)

# ex3 (high, choice): sum u_n convergent, sum v_n divergent, which series must converge
U, V = sp.symbols("U V")
check("5.1 ex3 A/B: identity used in the proof by contradiction, (u_n + v_n) - u_n = v_n",
      sp.simplify((U + V) - U - V), 0)
uv = sp.Sum(2**(-k) + 1 / k, (k, 1, N)).doit()
check("5.1 ex3 A/B: instance u_n = 2^-n (convergent), v_n = 1/n (divergent): S_N(u+v) = 1 - 2^-N + H_N",
      sp.simplify(uv - (1 - 2**(-N) + sp.harmonic(N))), 0)
check("5.1 ex3 A: ... -> +oo, so sum (u_n + v_n) diverges",
      sp.limit(1 - 2**(-N) + sp.harmonic(N), N, sp.oo), sp.oo)
check("5.1 ex3 B: instance u_n = 2^-n, v_n = 1/n: S_N(u-v) = 1 - 2^-N - H_N -> -oo, so sum (u_n - v_n) diverges",
      sp.limit(1 - 2**(-N) - sp.harmonic(N), N, sp.oo), -sp.oo)
check("5.1 ex3 C: instance u_n = 2^-n, v_n = n: sum n/2^n converges (sum = 2)",
      sp.Sum(k / 2**k, (k, 1, sp.oo)).doit(), 2)
check("5.1 ex3 C: ... (its ratio-test limit is 1/2)",
      sp.limit(((k + 1) / 2**(k + 1)) / (k / 2**k), k, sp.oo), sp.Rational(1, 2))
check("5.1 ex3 C: instance u_n = 2^-n, v_n = 2^n: every term is 1, the series diverges",
      sp.Sum(2**(-k) * 2**k, (k, 1, sp.oo)).doit(), sp.oo)
check("5.1 ex3 D: sum 2^-n = 1 (geometric series)", sp.Sum(2**(-k), (k, 1, sp.oo)).doit(), 1)
check("5.1 ex3 D: sum (u_n + 2^-n) = sum u_n + 1; instance u_n = 3/2^n: 3 + 1 = 4",
      (sp.Sum(3 / 2**k, (k, 1, sp.oo)).doit(), sp.Sum(3 / 2**k + 1 / 2**k, (k, 1, sp.oo)).doit()), (3, 4))

# variant: sum of 1/((2n-1)(2n+1))
check("5.1 variant: 1/((2n-1)(2n+1)) = (1/2)(1/(2n-1) - 1/(2n+1))",
      sp.apart(1 / ((2 * n - 1) * (2 * n + 1)), n), sp.Rational(1, 2) * (1 / (2 * n - 1) - 1 / (2 * n + 1)))
check("5.1 variant: S_N = (1/2)(1 - 1/(2N+1))",
      sp.simplify(sp.Sum(1 / ((2 * k - 1) * (2 * k + 1)), (k, 1, N)).doit()
                  - sp.Rational(1, 2) * (1 - 1 / (2 * N + 1))), 0)
check("5.1 variant: lim S_N = 1/2",
      sp.limit(sp.Rational(1, 2) * (1 - 1 / (2 * N + 1)), N, sp.oo), sp.Rational(1, 2))
check("5.1 variant answer: sum 1/((2n-1)(2n+1)) = 1/2",
      sp.Sum(1 / ((2 * n - 1) * (2 * n + 1)), (n, 1, sp.oo)).doit(), sp.Rational(1, 2))

# ======================= 5.2 positive series: comparison / ratio test =======================
# section 2 table: each u_n is compared with the stated expression of the same order (limit 1),
# and with 1/n^p through lim u_n/(1/n^p) (finite, non-zero => same behaviour as the p-series)
compare_tab = [
    ("sin(1/n)", sp.sin(1 / n), 1 / n, 1, 1),
    ("tan(1/n)", sp.tan(1 / n), 1 / n, 1, 1),
    ("ln(1+1/n)", sp.log(1 + 1 / n), 1 / n, 1, 1),
    ("1/sqrt(n(n+1))", 1 / sp.sqrt(n * (n + 1)), 1 / n, 1, 1),
    ("sqrt(n+1)-sqrt(n)", sp.sqrt(n + 1) - sp.sqrt(n), 1 / (2 * sp.sqrt(n)), sp.Rational(1, 2), sp.Rational(1, 2)),
    ("1-cos(1/n)", 1 - sp.cos(1 / n), 1 / (2 * n**2), 2, sp.Rational(1, 2)),
    ("1/(n sqrt(n+1))", 1 / (n * sp.sqrt(n + 1)), 1 / n**sp.Rational(3, 2), sp.Rational(3, 2), 1),
]
for name, un, cmp, pv, const in compare_tab:
    check(f"5.2 section table: [{name}] is of the same order as [{cmp}]: limit of the quotient = 1", lim(un / cmp), 1)
    check(f"5.2 section table: [{name}] compared with the p-series 1/n^{pv}: lim u_n/(1/n^p) = {const} (finite, non-zero)",
          lim(un / (1 / n**pv)), const)
check("5.2 section table: sqrt(n+1) - sqrt(n) = 1/(sqrt(n+1)+sqrt(n)) (rationalised form)",
      sp.simplify(sp.sqrt(n + 1) - sp.sqrt(n) - 1 / (sp.sqrt(n + 1) + sp.sqrt(n))), 0)
check("5.2 section table: rows with p = 1, 1/2 are divergent (harmonic, p = 1/2); rows with p = 2, 3/2 are convergent",
      (sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.limit(N**sp.Rational(1, 2), N, sp.oo),
       sp.Sum(1 / n**2, (n, 1, sp.oo)).doit(), float(sp.Sum(1 / n**sp.Rational(3, 2), (n, 1, sp.oo)).doit()) < 3),
      (sp.oo, sp.oo, sp.pi**2 / 6, True))

# section 3: degree rule
al, be, cc = sp.symbols("alpha beta c", positive=True)
check("5.2 section: degree rule, n^alpha/(n^beta + c) compared with 1/n^(beta-alpha): limit 1",
      sp.limit((n**al / (n**be + cc)) / (1 / n**(be - al)), n, sp.oo), 1)
check("5.2 section: degree rule, sqrt(n(n+1)) compared with n: limit 1", lim(sp.sqrt(n * (n + 1)) / n), 1)
check("5.2 section: degree rule, sqrt(n^2 + 1) compared with n: limit 1", lim(sp.sqrt(n**2 + 1) / n), 1)
check("5.2 section: degree rule, sqrt(n^3 + 1) compared with n^(3/2): limit 1",
      lim(sp.sqrt(n**3 + 1) / n**sp.Rational(3, 2)), 1)
check("5.2 section: degree rule, n/(n^3 + 1) compared with 1/n^2 (degree difference 2 > 1, convergent): limit 1",
      lim((n / (n**3 + 1)) / (1 / n**2)), 1)

# section 4: the ratio of pure powers tends to 1 (ratio test useless there)
check("5.2 section: ratio of 1/n^p is ((n+1)/n)^p -> 1 for p > 0", lim(((n + 1) / n)**p), 1)
check("5.2 section: ratio of 1/(n^2+1) is (n^2+1)/((n+1)^2+1) -> 1", lim((n**2 + 1) / ((n + 1)**2 + 1)), 1)

# ex1 (low, choice): ratio test
u51, u52, u53, u54 = 2**n / sp.factorial(n), 3**n / n**2, sp.factorial(n) / 2**n, (n + 1) / n**2
check("5.2 ex1 A: u_{n+1}/u_n = 2/(n+1)", ratio(u51), 2 / (n + 1))
check("5.2 ex1 A: rho = lim 2/(n+1) = 0 < 1, convergent", lim(2 / (n + 1)), 0)
check("5.2 ex1 A: the series really converges: sum 2^n/n! = e^2 - 1",
      sp.Sum(u51, (n, 1, sp.oo)).doit(), sp.exp(2) - 1)
check("5.2 ex1 B: u_{n+1}/u_n = 3 n^2/(n+1)^2", ratio(u52), 3 * n**2 / (n + 1)**2)
check("5.2 ex1 B: rho = 3 > 1, divergent", lim(3 * n**2 / (n + 1)**2), 3)
check("5.2 ex1 B: the terms 3^n/n^2 -> +oo", lim(3**n / n**2), sp.oo)
check("5.2 ex1 C: u_{n+1}/u_n = (n+1)/2", sp.expand(ratio(u53)), (n + 1) / 2)
check("5.2 ex1 C: rho = +oo, divergent", lim((n + 1) / 2), sp.oo)
check("5.2 ex1 D: u_{n+1}/u_n = n^2 (n+2)/(n+1)^3", ratio(u54), n**2 * (n + 2) / (n + 1)**3)
check("5.2 ex1 D: rho = 1, the ratio test fails", lim(n**2 * (n + 2) / (n + 1)**3), 1)
check("5.2 ex1 D: (n+1)/n^2 - 1/n = 1/n^2 > 0, so the terms are larger than 1/n", sp.simplify(u54 - 1 / n), 1 / n**2)
check("5.2 ex1 D: the smaller series sum 1/n already diverges, so D diverges", sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)
check("5.2 ex1 pitfall 1: the inverted ratio u_n/u_{n+1} = (n+1)/2 tends to +oo (misread as rho > 1 => wrong verdict)",
      sp.limit(u51 / u51.subs(n, n + 1), n, sp.oo), sp.oo)

# ex2 (medium, choice): comparison with p-series
w51, w52, w53, w54 = sp.sin(1 / n), 1 / sp.sqrt(n * (n + 1)), (n + 1) / (n**3 + n), sp.log(1 + 1 / n)
check("5.2 ex2 A: lim sin(1/n) / (1/n) = 1, same behaviour as the harmonic series (divergent)",
      lim(w51 / (1 / n)), 1)
check("5.2 ex2 B: (1/sqrt(n(n+1))) / (1/n) = sqrt(n/(n+1))",
      sp.simplify(w52 / (1 / n) - sp.sqrt(n / (n + 1))), 0)
check("5.2 ex2 B: lim sqrt(n/(n+1)) = 1, same behaviour as the harmonic series (divergent)",
      lim(sp.sqrt(n / (n + 1))), 1)
check("5.2 ex2 C: ((n+1)/(n^3+n)) / (1/n^2) = (n^3+n^2)/(n^3+n)",
      sp.simplify(w53 / (1 / n**2) - (n**3 + n**2) / (n**3 + n)), 0)
check("5.2 ex2 C: lim (n^3+n^2)/(n^3+n) = 1, same behaviour as sum 1/n^2 (convergent)",
      lim((n**3 + n**2) / (n**3 + n)), 1)
check("5.2 ex2 C: sum 1/n^2 = pi^2/6 (p = 2 > 1)", sp.Sum(1 / n**2, (n, 1, sp.oo)).doit(), sp.pi**2 / 6)
check("5.2 ex2 D: lim ln(1+1/n) / (1/n) = 1, same behaviour as the harmonic series (divergent)",
      lim(w54 / (1 / n)), 1)
check("5.2 ex2: A, B, D are all compared with the harmonic series, which diverges",
      sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)
# basic (inequality) form of the comparison for C: n + 1 <= 2n and n^3 + n > n^3 give u_n < 2/n^2
check("5.2 ex2 C: inequality form, 2/n^2 - (n+1)/(n^3+n) = (n^2-n+2)/(n^4+n^2)",
      sp.factor(2 / n**2 - w53), (n**2 - n + 2) / (n**4 + n**2))
check("5.2 ex2 C: n^2 - n + 2 = (n - 1/2)^2 + 7/4 > 0",
      sp.expand((n - sp.Rational(1, 2))**2 + sp.Rational(7, 4)) - (n**2 - n + 2), 0)
check("5.2 ex2 C: inequality form, sum 2/n^2 = pi^2/3 converges, hence C converges",
      sp.Sum(2 / n**2, (n, 1, sp.oo)).doit(), sp.pi**2 / 3)
# pitfall 2: sin(1/n) < 1/n together with "sum 1/n diverges" proves nothing (wrong direction)
check("5.2 ex2 pitfall 2: x - sin x has derivative 1 - cos x >= 0 and equals 0 at x = 0, hence sin(1/n) < 1/n",
      (sp.simplify(sp.diff(x - sp.sin(x), x) - (1 - sp.cos(x))), (x - sp.sin(x)).subs(x, 0) == 0,
       all(math.sin(1 / j) < 1 / j for j in range(1, 2001))),
      (0, True, True))
check("5.2 ex2 pitfall 2: the harmonic series diverges, but 'a larger series diverges' says nothing about the smaller one",
      sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)

# ex3 (high, fill-in): for which a > 0 does sum a^n/n^2 converge
u55 = a**n / n**2
check("5.2 ex3 step 1: u_{n+1}/u_n = a n^2/(n+1)^2", sp.simplify(u55.subs(n, n + 1) / u55), a * n**2 / (n + 1)**2)
check("5.2 ex3 step 1: rho = lim u_{n+1}/u_n = a", sp.limit(a * n**2 / (n + 1)**2, n, sp.oo), a)
check("5.2 ex3 step 2: a = 1/2 < 1: converges (numeric sum 0.5822405)",
      abs(float(mp.nsum(lambda j: (mp.mpf(1) / 2)**j / j**2, [1, mp.inf])) - 0.5822405) < 1e-6, True)
check("5.2 ex3 step 2: a = 2 > 1: rho = 2 and the terms 2^n/n^2 -> +oo (divergent)",
      (sp.limit(2 * n**2 / (n + 1)**2, n, sp.oo), lim(2**n / n**2)), (2, sp.oo))
check("5.2 ex3 step 3: a = 1: rho = 1, the ratio test fails",
      sp.limit(a * n**2 / (n + 1)**2, n, sp.oo).subs(a, 1), 1)
check("5.2 ex3 step 3: a = 1: the series is sum 1/n^2 = pi^2/6, convergent",
      sp.Sum(1 / n**2, (n, 1, sp.oo)).doit(), sp.pi**2 / 6)
check("5.2 ex3 pitfall 3: rho = 1 does not mean divergence: at a = 1 the ratio is 1 and the series converges",
      (sp.limit(a * n**2 / (n + 1)**2, n, sp.oo).subs(a, 1), sp.Sum(1 / n**2, (n, 1, sp.oo)).doit() == sp.pi**2 / 6),
      (1, True))
verdicts = []  # True = convergent, decided by the rule used on the page
for av in (sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4), 1, sp.Rational(3, 2), 2):
    rho_av = sp.limit(av * n**2 / (n + 1)**2, n, sp.oo)
    if rho_av < 1:
        verdicts.append(True)  # ratio test
    elif rho_av > 1:
        verdicts.append(not lim(av**n / n**2) == sp.oo)  # terms -> +oo: divergent
    else:
        verdicts.append(bool(sp.Sum(av**n / n**2, (n, 1, sp.oo)).doit() == sp.pi**2 / 6))  # a = 1: p-series
check("5.2 ex3 answer: a = 1/4, 1/2, 3/4 (rho < 1) and a = 1 (p-series) converge, a = 3/2, 2 (terms -> +oo) diverge: 0 < a <= 1",
      verdicts, [True, True, True, True, False, False])

# variant: for which b > 0 does sum b^n/n converge
check("5.2 variant: u_{n+1}/u_n = b n/(n+1)", sp.simplify((b**(n + 1) / (n + 1)) / (b**n / n)), b * n / (n + 1))
check("5.2 variant: rho = b", sp.limit(b * n / (n + 1), n, sp.oo), b)
check("5.2 variant: b = 1: rho = 1, the ratio test fails, and the series is the harmonic series (divergent)",
      (sp.limit(b * n / (n + 1), n, sp.oo).subs(b, 1), sp.Sum(1 / n, (n, 1, sp.oo)).doit()), (1, sp.oo))
check("5.2 variant: 0 < b < 1, e.g. b = 1/2: converges (sum = ln 2)",
      sp.Sum(sp.Rational(1, 2)**n / n, (n, 1, sp.oo)).doit(), sp.log(2))
check("5.2 variant: b > 1, e.g. b = 2: the terms 2^n/n -> +oo (divergent)", lim(2**n / n), sp.oo)

# ======================= 5.3 alternating series / Leibniz test =======================
check("5.3 section: the alternating harmonic series converges (sum ln 2)",
      sp.Sum((-1)**(n - 1) / n, (n, 1, sp.oo)).doit(), sp.log(2))
check("5.3 section: ... while its absolute series, the harmonic series, diverges", sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)
check("5.3 section: for p > 0, d/dx x^(-p) = -p x^(-p-1) < 0 (x > 0)",
      (sp.simplify(sp.diff(x**(-p), x) + p * x**(-p - 1)), bool((-p * x**(-p - 1)).is_negative)), (0, True))
check("5.3 section: for p > 0, lim n^(-p) = 0", sp.limit(n**(-p), n, sp.oo), 0)

# ex1 (low, choice): which alternating series diverges
check("5.3 ex1 A: u_n = 1/sqrt(n), lim u_n = 0", lim(1 / sp.sqrt(n)), 0)
check("5.3 ex1 A: f(x) = x^(-1/2), f'(x) = -1/(2 x^(3/2)) < 0, u_n decreasing",
      sp.simplify(sp.diff(x**(-sp.Rational(1, 2)), x)), -1 / (2 * x**sp.Rational(3, 2)))
alt_converges("5.3 ex1 A: sum (-1)^(n-1)/sqrt(n) converges numerically to", lambda j: 1 / math.sqrt(j))
check("5.3 ex1 B: f(x) = 1/x, f'(x) = -1/x^2 < 0", sp.diff(1 / x, x), -1 / x**2)
check("5.3 ex1 B: lim 1/n = 0 and sum (-1)^(n-1)/n converges (ln 2)",
      (lim(1 / n), sp.Sum((-1)**(n - 1) / n, (n, 1, sp.oo)).doit()), (0, sp.log(2)))
check("5.3 ex1 C: f(x) = 1/(x+1), f'(x) = -1/(x+1)^2 < 0", sp.diff(1 / (x + 1), x), -1 / (x + 1)**2)
check("5.3 ex1 C: lim 1/(n+1) = 0 and sum (-1)^n/(n+1) converges (sum = ln 2 - 1)",
      (lim(1 / (n + 1)), sp.Sum((-1)**n / (n + 1), (n, 1, sp.oo)).doit()), (0, sp.log(2) - 1))
check("5.3 ex1 D: u_n = n/(n+1), lim u_n = 1, the general term does not tend to 0", lim(n / (n + 1)), 1)
alt_diverges("5.3 ex1 D: partial sums split into odd ones -> ln 2 and even ones -> ln 2 - 1 (divergent)",
             lambda j: j / (j + 1), math.log(2), math.log(2) - 1, 1e-3)
check("5.3 ex1 pitfall 1: the Leibniz condition lim u_n = 0 fails for D (limit 1)", lim(n / (n + 1)), 1)

# ex2 (medium, fill-in): sum (-1)^(n-1)/ln(n+1)
check("5.3 ex2 step 1: u_n = 1/ln(n+1), lim u_n = 0", lim(1 / sp.log(n + 1)), 0)
check("5.3 ex2 step 2: f(x) = 1/ln(x+1), f'(x) = -1/((x+1) ln^2(x+1)) < 0 for x > 0, u_n decreasing",
      sp.simplify(sp.diff(1 / sp.log(x + 1), x) + 1 / ((x + 1) * sp.log(x + 1)**2)), 0)
decreasing_from("5.3 ex2 step 2: numeric spot check, u_j > u_(j+1) for j = 1..5000",
                lambda j: 1 / math.log(j + 1), 1)
alt_converges("5.3 ex2 answer: the series converges numerically to", lambda j: 1 / math.log(j + 1))
# remark: it is not absolutely convergent
check("5.3 ex2 remark: x - ln x is increasing on [1, +oo) (derivative (x-1)/x) and equals 1 at x = 1, so ln x < x",
      (sp.simplify(sp.diff(x - sp.log(x), x) - (x - 1) / x), (x - sp.log(x)).subs(x, 1)), (0, 1))
check("5.3 ex2 remark: hence 1/ln(n+1) > 1/(n+1) for n >= 1",
      all(1 / math.log(j + 1) > 1 / (j + 1) for j in range(1, 5001)), True)
check("5.3 ex2 remark: S_N of 1/(k+1) is H_{N+1} - 1 (checked at N = 1..6)",
      [sp.simplify(sp.Sum(1 / (k + 1), (k, 1, m)).doit() - (sp.harmonic(m + 1) - 1)) for m in range(1, 7)],
      [0] * 6)
check("5.3 ex2 remark: sum 1/(n+1) = H_{N+1} - 1 -> +oo, so the absolute series diverges (not absolutely convergent)",
      sp.limit(sp.harmonic(N + 1) - 1, N, sp.oo), sp.oo)

# ex3 (high, fill-in): sum (-1)^(n-1) ln(n)/n
check("5.3 ex3 step 1: u_n = ln(n)/n, lim u_n = 0", lim(sp.log(n) / n), 0)
check("5.3 ex3 step 2: f(x) = ln(x)/x, f'(x) = (1 - ln x)/x^2",
      sp.simplify(sp.diff(sp.log(x) / x, x) - (1 - sp.log(x)) / x**2), 0)
check("5.3 ex3 step 2: e < 3, so x >= 3 implies x > e and f'(x) = (1 - ln x)/x^2 < 0",
      (bool(sp.E < 3), bool(((1 - sp.log(x)) / x**2).subs(x, 3).is_negative),
       bool(((1 - sp.log(x)) / x**2).subs(x, 100).is_negative)), (True, True, True))
vals53 = [sp.log(j) / j for j in (1, 2, 3, 4)]
check("5.3 ex3 step 2: u_1, u_2, u_3, u_4 = 0, ln2/2, ln3/3, ln4/4",
      vals53, [0, sp.log(2) / 2, sp.log(3) / 3, sp.log(4) / 4])
check("5.3 ex3 step 2: 0 < 0.3466 < 0.3662 > 0.3466, i.e. u_1 < u_2 < u_3 > u_4: not decreasing at the start",
      [bool(vals53[i] < vals53[i + 1]) for i in (0, 1)] + [bool(vals53[2] > vals53[3])], [True, True, True])
decreasing_from("5.3 ex3 step 2: numeric spot check, u_j > u_(j+1) for j = 3..5002",
                lambda j: math.log(j) / j, 3)
alt_converges("5.3 ex3 answer: the series converges numerically to", lambda j: math.log(j) / j)
check("5.3 ex3 pitfall 3: ln(x) alone is increasing (derivative 1/x > 0), yet ln(x)/x decreases for x >= 3",
      sp.diff(sp.log(x), x), 1 / x)
# the Leibniz test applied to the tail that starts at n = 3 (first two terms dropped)
tail53 = fsum(lambda j: sgn(j) * math.log(j) / j if j >= 3 else 0.0, 1000) + euler_tail(lambda j: math.log(j) / j, 1001)
total53 = alt_sum(lambda j: math.log(j) / j, 1000) + euler_tail(lambda j: math.log(j) / j, 1001)
check("5.3 ex3 pitfall 3: the series starting at n = 3 converges as well; its sum differs from the whole series by exactly -(u_1 - u_2)",
      abs(tail53 - (total53 - (0.0 - math.log(2) / 2))) < 1e-12, True)

# variant: sum (-1)^(n-1) n/(n^2+1)
check("5.3 variant: u_n = n/(n^2+1), lim u_n = 0", lim(n / (n**2 + 1)), 0)
check("5.3 variant: f(x) = x/(x^2+1), f'(x) = (1 - x^2)/(x^2+1)^2",
      sp.simplify(sp.diff(x / (x**2 + 1), x) - (1 - x**2) / (x**2 + 1)**2), 0)
check("5.3 variant: f'(x) < 0 for x > 1 and u_1 = 1/2 > u_2 = 2/5, so u_n is decreasing",
      (bool(((1 - x**2) / (x**2 + 1)**2).subs(x, sp.Rational(3, 2)).is_negative),
       bool(sp.Rational(1, 2) > sp.Rational(2, 5))), (True, True))
alt_converges("5.3 variant answer: the series converges numerically to", lambda j: j / (j * j + 1))

# ======================= 5.4 absolute / conditional convergence =======================
Ur = sp.symbols("Ur", real=True)
check("5.4 section: proof idea, with v_n = (u_n + |u_n|)/2 we have 2 v_n - |u_n| = u_n",
      sp.simplify(2 * (Ur + sp.Abs(Ur)) / 2 - sp.Abs(Ur) - Ur), 0)
check("5.4 section: proof idea, 0 <= v_n <= |u_n| (instance u_n = -3, -1, 0, 2)",
      [0 <= (val + abs(val)) / 2 <= abs(val) for val in (-3, -1, 0, 2)], [True] * 4)
check("5.4 section: the alternating harmonic series converges but its absolute series diverges (convergent, NOT absolutely)",
      (sp.Sum((-1)**(n - 1) / n, (n, 1, sp.oo)).doit(), sp.Sum(1 / n, (n, 1, sp.oo)).doit()), (sp.log(2), sp.oo))
check("5.4 section: ratio test on |terms| with rho > 1: sum (-1)^(n-1) 2^n/n has ratio -> 2 and |term| -> +oo, divergent",
      (sp.limit(sp.Abs(((-1)**n * 2**(n + 1) / (n + 1)) / ((-1)**(n - 1) * 2**n / n)), n, sp.oo),
       lim(2**n / n)), (2, sp.oo))
# section 6: the benchmark family sum (-1)^(n-1)/n^p
check("5.4 section: p > 1: sum 1/n^p converges for p = 3/2, 2, 3",
      [round(float(sp.Sum(1 / n**pv, (n, 1, sp.oo)).doit()), 3) for pv in (sp.Rational(3, 2), 2, 3)],
      [2.612, 1.645, 1.202])
check("5.4 section: 0 < p <= 1: sum 1/n^p diverges (p = 1/2: S_N >= sqrt(N); p = 1: harmonic)",
      (sp.limit(N**sp.Rational(1, 2), N, sp.oo), sp.Sum(1 / n, (n, 1, sp.oo)).doit()), (sp.oo, sp.oo))
check("5.4 section: 0 < p <= 1: sum (-1)^(n-1)/n^p converges for p = 1 (ln 2)",
      sp.Sum((-1)**(n - 1) / n, (n, 1, sp.oo)).doit(), sp.log(2))
alt_converges("5.4 section: 0 < p <= 1: sum (-1)^(n-1)/n^(1/2) converges numerically to", lambda j: j**-0.5)
check("5.4 section: p <= 0: |term| = n^(-p) >= 1, lim n^(-p) = 1 for p = 0 and +oo for p < 0 (p = -1, -2)",
      [sp.limit(n**(-pv), n, sp.oo) for pv in (0, -1, -2)], [1, sp.oo, sp.oo])
check("5.4 section: p = 0: partial sums 1, 0, 1, 0, ... (no limit, divergent)",
      [int(fsum(sgn, m)) for m in (1, 2, 3, 4)], [1, 0, 1, 0])
check("5.4 section: p = -1: partial sums 1, -1, 2, -2, ..., 501, -500 (unbounded, divergent)",
      [int(fsum(lambda j: (-1)**(j - 1) * j, m)) for m in (1, 2, 3, 4, 1001, 1000)], [1, -1, 2, -2, 501, -500])

# ex1 (low, choice): which series is absolutely convergent
check("5.4 ex1 A: |terms| = 1/sqrt(n): p = 1/2 <= 1, the absolute series diverges (S_N >= sqrt(N) -> oo)",
      sp.limit(N**sp.Rational(1, 2), N, sp.oo), sp.oo)
alt_converges("5.4 ex1 A: ... but the series itself converges numerically to", lambda j: 1 / math.sqrt(j))
check("5.4 ex1 B: |terms| = 1/n^2: p = 2 > 1, the absolute series converges (pi^2/6), so B is absolutely convergent",
      sp.Sum(1 / n**2, (n, 1, sp.oo)).doit(), sp.pi**2 / 6)
check("5.4 ex1 B: the series itself has sum pi^2/12", sp.Sum((-1)**(n - 1) / n**2, (n, 1, sp.oo)).doit(), sp.pi**2 / 12)
check("5.4 ex1 C: |terms| = 1/n: harmonic, not absolutely convergent; the series itself converges (ln 2), so conditional",
      (sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.Sum((-1)**(n - 1) / n, (n, 1, sp.oo)).doit()), (sp.oo, sp.log(2)))
check("5.4 ex1 D: |term| = n^2/(n^2+1) -> 1, the general term does not tend to 0, the series diverges",
      lim(n**2 / (n**2 + 1)), 1)
g54 = lambda j: (-1)**(j - 1) * j * j / (j * j + 1)
odd54 = [fsum(g54, Nv + 1) for Nv in (10**3, 10**4)]
even54 = [fsum(g54, Nv) for Nv in (10**3, 10**4)]
check("5.4 ex1 D: partial sums keep two different accumulation points (odd -> 0.6360, even -> -0.3640, difference 1): divergent",
      (round(odd54[1], 4), round(even54[1], 4), abs(odd54[0] - odd54[1]) < 1e-5,
       abs(even54[0] - even54[1]) < 1e-5, abs(odd54[1] - even54[1]) > 0.99),
      (0.636, -0.364, True, True, True))

# ex2 (medium, fill-in): sum (-1)^(n-1)/sqrt(n^2+1)
check("5.4 ex2 step 1: (1/sqrt(n^2+1)) / (1/n) = n/sqrt(n^2+1)",
      sp.simplify((1 / sp.sqrt(n**2 + 1)) / (1 / n) - n / sp.sqrt(n**2 + 1)), 0)
check("5.4 ex2 step 1: lim n/sqrt(n^2+1) = 1: the absolute series behaves like the harmonic series, divergent",
      lim(n / sp.sqrt(n**2 + 1)), 1)
check("5.4 ex2 step 2: u_n = 1/sqrt(n^2+1), lim u_n = 0", lim(1 / sp.sqrt(n**2 + 1)), 0)
check("5.4 ex2 step 2: f(x) = 1/sqrt(x^2+1), f'(x) = -x/(x^2+1)^(3/2) < 0 for x > 0, u_n decreasing",
      sp.simplify(sp.diff(1 / sp.sqrt(x**2 + 1), x) + x / (x**2 + 1)**sp.Rational(3, 2)), 0)
alt_converges("5.4 ex2: the series itself converges numerically to", lambda j: 1 / math.sqrt(j * j + 1))
check("5.4 ex2 pitfall 2: the absolute series diverges although the series itself converges (conditional convergence)",
      sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)

# ex3 (high, fill-in): for which p is sum (-1)^(n-1)/n^p conditionally convergent
check("5.4 ex3 step 1: the absolute series is the p-series sum 1/n^p, divergent exactly when p <= 1",
      (sp.limit(N**sp.Rational(1, 2), N, sp.oo), sp.Sum(1 / n, (n, 1, sp.oo)).doit(),
       sp.Sum(1 / n**sp.Rational(3, 2), (n, 1, sp.oo)).doit() == sp.zeta(sp.Rational(3, 2)),
       sp.Sum(1 / n**2, (n, 1, sp.oo)).doit() == sp.pi**2 / 6), (sp.oo, sp.oo, True, True))
check("5.4 ex3 step 2: p > 0: u_n = n^(-p) decreasing (f'(x) = -p x^(-p-1)) and lim u_n = 0, so the series converges",
      (sp.simplify(sp.diff(x**(-p), x) + p * x**(-p - 1)), sp.limit(n**(-p), n, sp.oo)), (0, 0))
check("5.4 ex3 step 2: p <= 0: n^(-p) >= 1, the general term does not tend to 0, the series diverges",
      [sp.limit(n**(-pv), n, sp.oo) for pv in (0, -1)], [1, sp.oo])
check("5.4 ex3 pitfall 3: p = 0 satisfies 'p <= 1' but the series diverges there (partial sums 1, 0, 1, 0)",
      [int(fsum(sgn, m)) for m in (1, 2, 3, 4)], [1, 0, 1, 0])
check("5.4 ex3 pitfall 3: p = -1: partial sums 1, -1, 2, -2, ... (divergent)",
      [int(fsum(lambda j: (-1)**(j - 1) * j, m)) for m in (1, 2, 3, 4)], [1, -1, 2, -2])
check("5.4 ex3 answer: p = 1 is included (conditional: series ln 2, absolute series divergent); p = 2 is excluded (absolute: pi^2/6)",
      (sp.Sum((-1)**(n - 1) / n, (n, 1, sp.oo)).doit(), sp.Sum(1 / n, (n, 1, sp.oo)).doit(),
       sp.Sum(1 / n**2, (n, 1, sp.oo)).doit()), (sp.log(2), sp.oo, sp.pi**2 / 6))

# variant: sum (-1)^(n-1) n^2/2^n
check("5.4 variant: |u_{n+1}/u_n| = (n+1)^2/(2 n^2)",
      sp.simplify(sp.Abs(((-1)**n * (n + 1)**2 / 2**(n + 1)) / ((-1)**(n - 1) * n**2 / 2**n))),
      (n + 1)**2 / (2 * n**2))
check("5.4 variant: rho = 1/2 < 1: the absolute series converges (sum n^2/2^n = 6)",
      (sp.limit((n + 1)**2 / (2 * n**2), n, sp.oo), sp.Sum(n**2 / 2**n, (n, 1, sp.oo)).doit()),
      (sp.Rational(1, 2), 6))
check("5.4 variant answer: the series is absolutely convergent (its own sum is 2/27)",
      sp.Sum((-1)**(n - 1) * n**2 / 2**n, (n, 1, sp.oo)).doit(), sp.Rational(2, 27))

# ======================= 5.5 power series =======================
an, an1, X = sp.symbols("a_n a_np1 X", positive=True)
check("5.5 section: |a_{n+1} x^(n+1) / (a_n x^n)| = |a_{n+1}/a_n| |x| for a_n, a_{n+1} > 0",
      sp.simplify(sp.Abs(an1 * X**(n + 1) / (an * X**n)) - (an1 / an) * X), 0)
check("5.5 section: rho |x| < 1 <=> |x| < 1/rho (rho = 1/3: |x| < 3)", sp.solve(sp.Eq(X / 3, 1), X), [3])
check("5.5 section: a_n = 1/n^k (k = 1, 2, 3), a_n = n (k = -1), a_n = (-1)^n/n^2: rho = 1, R = 1",
      [lim(((n + 1)**(-kv)) / (n**(-kv))) for kv in (1, 2, 3, -1)]
      + [lim(sp.Abs(((-1)**(n + 1) / (n + 1)**2) / ((-1)**n / n**2)))], [1, 1, 1, 1, 1])
check("5.5 section: a_n = (-1)^n/(2^n n), i.e. with the factor 1/2^n: rho = 1/2, R = a = 2",
      lim(sp.Abs(((-1)**(n + 1) / (2**(n + 1) * (n + 1))) / ((-1)**n / (2**n * n)))), sp.Rational(1, 2))
check("5.5 section: a_n = 3/n!, n^2/n!, 3^n/n!: rho = 0, R = +oo",
      [lim((av.subs(n, n + 1)) / av) for av in (3 / sp.factorial(n), n**2 / sp.factorial(n), 3**n / sp.factorial(n))],
      [0, 0, 0])
check("5.5 section: a_n = n!: rho = lim (n+1) = +oo, R = 0", lim(sp.factorial(n + 1) / sp.factorial(n)), sp.oo)
check("5.5 section: R = 1/rho = lim |a_n/a_{n+1}| (instance a_n = 1/(n 2^n): limit 2)",
      (sp.limit(n / (2 * (n + 1)), n, sp.oo), sp.limit(sp.Abs((1 / (n * 2**n)) / (1 / ((n + 1) * 2**(n + 1)))), n, sp.oo)),
      (sp.Rational(1, 2), 2))
check("5.5 section: series with missing even powers, sum x^(2n+1)/(2n+1): |u_{n+1}(x)/u_n(x)| -> |x|^2, so R = 1",
      sp.limit(sp.Abs(X**(2 * (n + 1) + 1) / (2 * (n + 1) + 1) * (2 * n + 1) / X**(2 * n + 1)), n, sp.oo), X**2)
check("5.5 section: series with missing odd powers, sum x^(2n)/2^n: rho in t = x^2 is 1/2, R_t = 2, R = sqrt(R_t) = sqrt(2)",
      (lim((sp.Rational(1, 2)**(n + 1)) / (sp.Rational(1, 2)**n)), 1 / sp.Rational(1, 2), sp.sqrt(2)),
      (sp.Rational(1, 2), 2, sp.sqrt(2)))

# ex1 (low, fill-in): radius of sum x^n/n!
xs = sp.symbols("xs", real=True, nonzero=True)
check("5.5 ex1: a_{n+1}/a_n = (1/(n+1)!)/(1/n!) = 1/(n+1)",
      sp.simplify((1 / sp.factorial(n + 1)) / (1 / sp.factorial(n))), 1 / (n + 1))
check("5.5 ex1: rho = lim 1/(n+1) = 0", lim(1 / (n + 1)), 0)
check("5.5 ex1: rho = 0 means R = +oo (R = lim |a_n/a_{n+1}| = lim (n+1) = +oo)",
      sp.limit(sp.factorial(n + 1) / sp.factorial(n), n, sp.oo), sp.oo)
check("5.5 ex1: for any fixed x != 0, |u_{n+1}(x)/u_n(x)| = |x|/(n+1) -> 0 < 1",
      sp.limit(sp.Abs(xs / (n + 1)), n, sp.oo), 0)


def xnf_sum(xv):
    """Sum of x^j/j! over j = 0, 1, ... until the terms are negligible (compared with e^x)."""
    term, total, j = 1.0, 1.0, 0
    while term > abs(total) * 1e-18 or j < 5:
        j += 1
        term *= xv / j
        total += term
    return total


check("5.5 ex1 answer: R = +oo: the series converges for every x (relative error against e^x < 1e-12 at x = 5, 50, 200, 700)",
      [abs(xnf_sum(xv) / math.exp(xv) - 1) < 1e-12 for xv in (5, 50, 200, 700)], [True] * 4)
check("5.5 ex1 pitfall 1: the other special case: a_n = n! gives rho = lim (n+1) = +oo, R = 0 (n! (1/2)^n -> +oo)",
      (sp.limit(sp.factorial(n + 1) / sp.factorial(n), n, sp.oo), sp.limit(sp.factorial(n) * sp.Rational(1, 2)**n, n, sp.oo)),
      (sp.oo, sp.oo))

# ex2 (medium, fill-in): convergence domain of sum (x-1)^n/n
check("5.5 ex2 step 1: a_{n+1}/a_n = n/(n+1), rho = 1, R = 1/rho = 1",
      (sp.simplify((1 / (n + 1)) / (1 / n)), lim(n / (n + 1))), (n / (n + 1), 1))
check("5.5 ex2 step 1: convergence interval (x_0 - R, x_0 + R) with x_0 = 1, R = 1 is (0, 2)", (1 - 1, 1 + 1), (0, 2))
check("5.5 ex2 step 2: x = 0: the series is sum (-1)^n/n, convergent (its sum is -ln 2)",
      sp.Sum((-1)**n / n, (n, 1, sp.oo)).doit(), -sp.log(2))
check("5.5 ex2 step 2: x = 2: the series is the harmonic series, divergent", sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)
check("5.5 ex2: inside the interval, x = 1/2: sum (-1/2)^n/n converges (sum = -ln(3/2))",
      sp.Sum((-sp.Rational(1, 2))**n / n, (n, 1, sp.oo)).doit(), -sp.log(sp.Rational(3, 2)))
check("5.5 ex2: outside the interval, x = 3: the terms are 2^n/n -> +oo (divergent)", lim(2**n / n), sp.oo)
check("5.5 ex2: outside the interval, x = -1: |terms| = 2^n/n -> +oo (divergent)", lim(2**n / n), sp.oo)
check("5.5 ex2 answer / pitfall 2: the convergence DOMAIN is (0, 2) plus the endpoint x = 0 only, i.e. [0, 2)",
      (sp.Sum((-1)**n / n, (n, 1, sp.oo)).doit().is_finite, sp.Sum(1 / n, (n, 1, sp.oo)).doit() == sp.oo),
      (True, True))

# ex3 (high, computation): sum (-1)^(n-1) x^(2n)/(n 4^n)
c53 = (-1)**(n - 1) / (n * 4**n)
u53x = c53 * x**(2 * n)
check("5.5 ex3 step 1: |u_{n+1}(x)/u_n(x)| = n |x|^2 / (4 (n+1))",
      sp.simplify(sp.Abs(u53x.subs(n, n + 1) / u53x) - n * x**2 / (4 * (n + 1))), 0)
check("5.5 ex3 step 1: lim |u_{n+1}(x)/u_n(x)| = |x|^2/4", sp.limit(n * x**2 / (4 * (n + 1)), n, sp.oo), x**2 / 4)
check("5.5 ex3 step 1: |x|^2/4 < 1 <=> |x| < 2 and |x|^2/4 = 1 <=> |x| = 2, hence R = 2, interval (-2, 2)",
      sp.solve(sp.Eq(X**2 / 4, 1), X), [2])
check("5.5 ex3 step 1: inside, x = 1: the series converges, even absolutely (sum 1/(n 4^n) = ln(4/3))",
      sp.Sum(1 / (n * 4**n), (n, 1, sp.oo)).doit(), sp.log(sp.Rational(4, 3)))
check("5.5 ex3 step 1: inside, x = 3/2: the absolute series sum (9/16)^n/n converges (sum = ln(16/7))",
      sp.Sum(sp.Rational(9, 16)**n / n, (n, 1, sp.oo)).doit(), sp.log(sp.Rational(16, 7)))
check("5.5 ex3 step 1: outside, x = 3: |terms| = 9^n/(n 4^n) = (9/4)^n/n -> +oo (divergent)",
      sp.limit(sp.Rational(9, 4)**n / n, n, sp.oo), sp.oo)
check("5.5 ex3 step 2: x = 2: 2^(2n) = 4^n, the terms become (-1)^(n-1)/n, the series converges (sum ln 2)",
      (sp.simplify(c53 * 4**n * n / (-1)**(n - 1)), sp.Sum((-1)**(n - 1) / n, (n, 1, sp.oo)).doit()), (1, sp.log(2)))
check("5.5 ex3 step 2: x = -2: (-2)^(2n) = 2^(2n) = 4^n (even powers), so the series is the same sum (-1)^(n-1)/n",
      (sp.expand((-2)**(2 * n)), sp.simplify(sp.powsimp((-2)**(2 * n) / 4**n, force=True)),
       [(-2)**(2 * j) / 4**j for j in range(1, 6)]), (2**(2 * n), 1, [1, 1, 1, 1, 1]))
check("5.5 ex3 step 2: numeric, at x = 2 and x = -2 the partial sums S_1000 = 0.6926474 lie within 1/1001 of ln 2",
      [round(alt_sum(lambda j: (xv * xv / 4)**j / j, 1000), 7) for xv in (2, -2)]
      + [abs(alt_sum(lambda j: (xv * xv / 4)**j / j, 1000) - math.log(2)) <= 1 / 1001 for xv in (2, -2)],
      [0.6926474, 0.6926474, True, True])
check("5.5 ex3 pitfall 2: at x = +-2 the ABSOLUTE series is the harmonic series (divergent): judging |terms| would wrongly drop both endpoints",
      sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)
check("5.5 ex3 pitfall 3: a_{2n} = (-1)^(n-1)/(n 4^n): |a_{2n+2}/a_{2n}| = n/(4(n+1)) -> 1/4",
      (sp.simplify(sp.Abs(c53.subs(n, n + 1) / c53)), sp.limit(n / (4 * (n + 1)), n, sp.oo)),
      (n / (4 * (n + 1)), sp.Rational(1, 4)))
check("5.5 ex3 pitfall 3: 1/4 is rho of the series in t = x^2, whose radius is R_t = 4; the radius in x is sqrt(R_t) = 2, NOT 4",
      (1 / sp.Rational(1, 4), sp.sqrt(4)), (4, 2))
check("5.5 ex3 answer: R = 2, convergence interval (-2, 2), convergence domain [-2, 2] (both endpoints: series (-1)^(n-1)/n converges)",
      (sp.solve(sp.Eq(X**2 / 4, 1), X), sp.Sum((-1)**(n - 1) / n, (n, 1, sp.oo)).doit().is_finite,
       sp.Sum(1 / n, (n, 1, sp.oo)).doit()), ([2], True, sp.oo))

# variant: convergence domain of sum x^n/(n 2^n)
check("5.5 variant: a_n = 1/(n 2^n): |a_{n+1}/a_n| = n/(2(n+1)) -> 1/2, so R = 2",
      (sp.simplify((1 / ((n + 1) * 2**(n + 1))) / (1 / (n * 2**n))), sp.limit(n / (2 * (n + 1)), n, sp.oo)),
      (n / (2 * (n + 1)), sp.Rational(1, 2)))
check("5.5 variant: x = 2: the series is the harmonic series, divergent", sp.Sum(1 / n, (n, 1, sp.oo)).doit(), sp.oo)
check("5.5 variant: x = -2: the series is sum (-1)^n/n, convergent (sum = -ln 2)",
      sp.Sum((-1)**n / n, (n, 1, sp.oo)).doit(), -sp.log(2))
check("5.5 variant answer: convergence domain [-2, 2)",
      (sp.Sum((-1)**n / n, (n, 1, sp.oo)).doit().is_finite, sp.Sum(1 / n, (n, 1, sp.oo)).doit() == sp.oo),
      (True, True))

print(f"\nALL {len(results)} CHECKS PASSED")
