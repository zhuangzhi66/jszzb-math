# -*- coding: utf-8 -*-
"""Chapter 7 (determinants and matrices) answer verification with SymPy.

Run:  python tools/verify/ch07.py
Every check corresponds to an example / variant / pitfall claim in docs/ch07/*.md.
Layout of each page: 3 examples (difficulty low / medium / high) + 1 collapsible variant.

How matrices are verified: determinants with det(), inverses with inv() and adjugate(),
row reductions with tracked elementary row operations (every step of an augmented matrix
is also asserted to be a left product with elementary matrices), powers with **, ranks with
rank(). Symbolic checks (letters as entries) prove the general claims made on the pages.
Only ASCII is printed (Windows console).
"""
import sympy as sp

results = []


def same(got, want):
    """got/want: SymPy matrices, SymPy expressions, or (nested) lists/tuples of them."""
    if isinstance(got, sp.MatrixBase) or isinstance(want, sp.MatrixBase):
        if not (isinstance(got, sp.MatrixBase) and isinstance(want, sp.MatrixBase)):
            return False
        return got.shape == want.shape and sp.simplify(got - want) == sp.zeros(*got.shape)
    if isinstance(got, (list, tuple)) and isinstance(want, (list, tuple)):
        return len(got) == len(want) and all(same(g, w) for g, w in zip(got, want))
    if isinstance(got, sp.Basic) and isinstance(want, sp.Basic):
        return sp.simplify(got - want) == 0
    return got == want


def check(label, got, want):
    assert same(got, want), f"{label}: got {got}, want {want}"
    results.append(label)
    print(f"[ok] {label} = {got}")


def M(*rows):
    return sp.Matrix([list(r) for r in rows])


def offdiag(X):
    """Non-zero off-diagonal entries of a square matrix."""
    n = X.shape[0]
    return [X[i, j] for i in range(n) for j in range(n) if i != j and X[i, j] != 0]


# ---- elementary row / column operations (0-based indices, each returns a new matrix) ----
def rswap(X, i, j):
    N = X.copy()
    N.row_swap(i, j)
    return N


def rscale(X, i, k):
    N = X.copy()
    N.row_op(i, lambda v, c: k * v)
    return N


def radd(X, i, j, k):
    """row i := row i + k * row j"""
    N = X.copy()
    N.row_op(i, lambda v, c: v + k * X[j, c])
    return N


def cswap(X, i, j):
    N = X.copy()
    N.col_swap(i, j)
    return N


def cscale(X, i, k):
    N = X.copy()
    N.col_op(i, lambda v, r: k * v)
    return N


def cadd(X, i, j, k):
    """col i := col i + k * col j"""
    N = X.copy()
    N.col_op(i, lambda v, r: v + k * X[r, j])
    return N


# ---- elementary matrices: eye(n) after ONE elementary row operation ----
def E_swap(n, i, j):
    return rswap(sp.eye(n), i, j)


def E_scale(n, i, k):
    return rscale(sp.eye(n), i, k)


def E_add(n, i, j, k):
    """eye(n) with row i := row i + k * row j  (so the entry p_ij equals k)"""
    return radd(sp.eye(n), i, j, k)


def to_canonical(A):
    """Reduce A to its equivalent canonical form (top-left r x r identity, zeros elsewhere)
    using elementary operations only. Returns (P, Q, C) with P A Q = C, P and Q being
    products of elementary matrices."""
    X = sp.Matrix(A)
    m, n = X.shape
    P, Q = sp.eye(m), sp.eye(n)
    r = c = 0
    while r < m and c < n:
        pos = [(i, j) for i in range(r, m) for j in range(c, n) if X[i, j] != 0]
        if not pos:
            break
        i, j = pos[0]
        if i != r:
            P, X = E_swap(m, i, r) * P, rswap(X, i, r)
        if j != c:
            Q, X = Q * E_swap(n, j, c), cswap(X, j, c)
        piv = X[r, c]
        if piv != 1:
            P, X = E_scale(m, r, sp.Rational(1, piv)) * P, rscale(X, r, sp.Rational(1, piv))
        for i in range(m):
            if i != r and X[i, c] != 0:
                P, X = E_add(m, i, r, -X[i, c]) * P, radd(X, i, r, -X[i, c])
        for j in range(n):
            if j != c and X[r, j] != 0:
                Q, X = Q * E_add(n, c, j, -X[r, j]), cadd(X, j, c, -X[r, j])
        r, c = r + 1, c + 1
    return P, Q, X


def canonical_of_rank(shape, r):
    m, n = shape
    return sp.diag(sp.eye(r), sp.zeros(m - r, n - r))


E2, E3 = sp.eye(2), sp.eye(3)
x, n = sp.symbols("x"), sp.symbols("n", integer=True, positive=True)

# ======================= 7.1 determinant properties =======================
M0 = M([1, 2, 3], [0, 1, 4], [5, 6, 0])
d0 = M0.det()
check("7.1 section: det of the sample matrix M0", d0, 1)
check("7.1 section property 1: det(M0^T) = det(M0)", M0.T.det(), d0)
check("7.1 section property 2: swapping rows 1,2 changes the sign", rswap(M0, 0, 1).det(), -d0)
check("7.1 section property 2: swapping columns 2,3 changes the sign", cswap(M0, 1, 2).det(), -d0)
check("7.1 section property 2 corollary: two equal rows give 0",
      M([1, 2, 3], [1, 2, 3], [5, 6, 0]).det(), 0)
check("7.1 section property 3: multiplying row 3 by 5 multiplies det by 5", rscale(M0, 2, 5).det(), 5 * d0)
check("7.1 section property 3 corollary: proportional rows give 0",
      M([1, 2, 3], [3, 6, 9], [5, 6, 0]).det(), 0)
check("7.1 section property 4: a row that is a sum splits the determinant",
      M([1, 2, 3], [1, 2, 0], [5, 6, 0]).det() + M([1, 2, 3], [-1, -1, 4], [5, 6, 0]).det(), d0)
check("7.1 section property 5: r3 + 7 r1 leaves det unchanged", radd(M0, 2, 0, 7).det(), d0)
check("7.1 section property 5: c2 - 4 c3 leaves det unchanged", cadd(M0, 1, 2, -4).det(), d0)
check("7.1 section: |A + B| != |A| + |B| in general (A = B = E2), left side", (E2 + E2).det(), 4)
check("7.1 section: |A + B| != |A| + |B| in general (A = B = E2), right side", E2.det() + E2.det(), 2)
P1 = M([1, 2, 0, 1], [0, 1, 1, 2], [2, 0, 1, 1], [1, 1, 0, 1])
Q1 = M([1, 0, 2, 1], [3, 1, 0, 2], [0, 2, 1, 1], [1, 1, 1, 0])
check("7.1 section: sample matrices P, Q are invertible",
      (bool(P1.det() != 0), bool(Q1.det() != 0)), (True, True))
check("7.1 section: |PQ| = |P| |Q| (4th order)", (P1 * Q1).det(), P1.det() * Q1.det())
check("7.1 section: |QP| = |PQ|", (Q1 * P1).det(), (P1 * Q1).det())
check("7.1 section: although PQ != QP", bool(sp.simplify(P1 * Q1 - Q1 * P1) != sp.zeros(4)), True)
check("7.1 section: |P^3| = |P|^3", (P1 ** 3).det(), P1.det() ** 3)
check("7.1 section: |3P| = 3^4 |P| for a 4th order matrix", (3 * P1).det(), 3 ** 4 * P1.det())
check("7.1 section: |P^T| = |P|", P1.T.det(), P1.det())

# ex1 (low, choice): |A| = 2, A of order 3, |3A| = 3^3 * 2 = 54
A1 = sp.diag(1, 1, 2)
A1b = M([1, 1, 0], [0, 1, 1], [0, 0, 2])
check("7.1 ex1 sample matrices with |A| = 2", (A1.det(), A1b.det()), (2, 2))
check("7.1 ex1 |3A| = 3^3 |A| = 54 (diagonal sample)", (3 * A1).det(), 54)
check("7.1 ex1 |3A| = 54 (non-diagonal sample)", (3 * A1b).det(), 54)
check("7.1 ex1 option A (forgetting the power): 3|A| = 6", 3 * A1.det(), 6)
check("7.1 ex1 option B (wrong order): 3^2 |A| = 18", 9 * A1.det(), 18)
check("7.1 ex1 option D (one power too many): 3^4 |A| = 162", 81 * A1.det(), 162)
check("7.1 shortcut: |-A| = (-1)^n |A|: -|A| for order 3, +|A| for order 4 (even n)",
      ((-A1).det(), (-P1).det()), (-A1.det(), P1.det()))
check("7.1 shortcut: |-A| = |A| when n is even", (-E2).det(), 1)

# ex2 (medium, fill-in): |A| = 2, order 3, |(A/2)^2| = 1/16
check("7.1 ex2 intermediate: |A/2| = (1/2)^3 |A| = 1/4", (A1 / 2).det(), sp.Rational(1, 4))
check("7.1 ex2 intermediate: |A^2| = |A|^2 = 4", (A1 ** 2).det(), 4)
check("7.1 ex2 |(A/2)^2| = 1/16 (diagonal sample)", ((A1 / 2) ** 2).det(), sp.Rational(1, 16))
check("7.1 ex2 |(A/2)^2| = 1/16 (non-diagonal sample)", ((A1b / 2) ** 2).det(), sp.Rational(1, 16))
check("7.1 ex2 wrong: (1/2)^2 |A|^2 = 1 (only two factors of 1/2)",
      sp.Rational(1, 4) * A1.det() ** 2, 1)
check("7.1 ex2 wrong: (1/2)^3 |A| = 1/4 (forgetting the square)",
      sp.Rational(1, 8) * A1.det(), sp.Rational(1, 4))

# ex3 (high, choice): D1 = |a; b; c| = 2, D2 = |3c; b + 2a; a| = -6
a1, a2, a3, b1, b2, b3, c1, c2, c3 = sp.symbols("a1 a2 a3 b1 b2 b3 c1 c2 c3")
D1 = M([a1, a2, a3], [b1, b2, b3], [c1, c2, c3])
D2 = M([3 * c1, 3 * c2, 3 * c3], [b1 + 2 * a1, b2 + 2 * a2, b3 + 2 * a3], [a1, a2, a3])
S1x = radd(D1, 1, 0, 2)
S2x = rscale(S1x, 2, 3)
S3x = rswap(S2x, 0, 2)
check("7.1 ex3 step 1: r2 + 2 r1 leaves the determinant unchanged", sp.simplify(S1x.det() - D1.det()), 0)
check("7.1 ex3 step 2: r3 x 3 multiplies the determinant by 3", sp.simplify(S2x.det() - 3 * D1.det()), 0)
check("7.1 ex3 step 3: swapping rows 1 and 3 gives exactly the matrix of D2", S3x, D2)
check("7.1 ex3 so D2 = -3 D1 for every choice of entries", sp.simplify(D2.det() + 3 * D1.det()), 0)
sub = {a1: 1, a2: 0, a3: 1, b1: 0, b2: -2, b3: 0, c1: 1, c2: 0, c3: 0}
check("7.1 ex3 concrete instance: D1 = 2", D1.subs(sub).det(), 2)
check("7.1 ex3 concrete instance: D2 = -6", D2.subs(sub).det(), -6)
check("7.1 ex3 concrete instance: values after step 1 and step 2 (2, 6)",
      (S1x.subs(sub).det(), S2x.subs(sub).det()), (2, 6))
check("7.1 ex3 option A (forgetting the sign change): 6", S2x.subs(sub).det(), 6)
check("7.1 ex3 option C (forgetting the factor 3): -2", -D1.subs(sub).det(), -2)
check("7.1 ex3 option D (nothing changes): 2", D1.subs(sub).det(), 2)

# variant: order 4, |A| = 2, |B| = 1, |(1/2) A^2 B^T| = 1/4
A4 = M([1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, 2])
B4 = M([0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0])
check("7.1 variant sample matrices: |A| = 2, |B| = 1", (A4.det(), B4.det()), (2, 1))
check("7.1 variant |B^T| = |B| for the non-symmetric B", B4.T.det(), B4.det())
check("7.1 variant |(1/2) A^2 B^T| = 1/4 (B non-symmetric)",
      ((A4 ** 2) * B4.T / 2).det(), sp.Rational(1, 4))
check("7.1 variant |(1/2) A^2 B^T| = 1/4 (B = E4)",
      ((A4 ** 2) * sp.eye(4).T / 2).det(), sp.Rational(1, 4))
check("7.1 variant by the rules: (1/2)^4 |A|^2 |B| = 1/4",
      sp.Rational(1, 2) ** 4 * A4.det() ** 2 * B4.det(), sp.Rational(1, 4))

# ======================= 7.2 determinant computation =======================
# section: triangular / diagonal determinants, expansion theorem, rows with a common sum
T4 = M([2, 1, 3, 4], [0, 3, 1, 2], [0, 0, -2, 5], [0, 0, 0, 4])
check("7.2 section: upper-triangular determinant = product of the diagonal", T4.det(), 2 * 3 * -2 * 4)
L3 = M([1, 0, 0], [2, 3, 0], [1, 5, -1])
check("7.2 section: lower-triangular determinant = product of the diagonal", L3.det(), -3)
check("7.2 section: 2nd-order determinant ad - bc", M([3, -2], [5, 1]).det(), 3 * 1 - (-2) * 5)
G = M([1, 2, 3], [4, 5, 6], [7, 8, 10])
check("7.2 section: expansion along row 2 equals the determinant",
      (G[1, 0] * G.cofactor(1, 0) + G[1, 1] * G.cofactor(1, 1) + G[1, 2] * G.cofactor(1, 2), G.det()),
      (-3, -3))
check("7.2 section: expansion along column 1 equals the determinant",
      G[0, 0] * G.cofactor(0, 0) + G[1, 0] * G.cofactor(1, 0) + G[2, 0] * G.cofactor(2, 0), G.det())
check("7.2 section corollary: row-1 entries times the cofactors of row 2 give 0",
      G[0, 0] * G.cofactor(1, 0) + G[0, 1] * G.cofactor(1, 1) + G[0, 2] * G.cofactor(1, 2), 0)
check("7.2 section: A_ij = (-1)^(i+j) M_ij for i = 2, j = 1",
      G.cofactor(1, 0), (-1) ** (2 + 1) * G.minor_submatrix(1, 0).det())
S3 = M([1, 2, 3], [3, 1, 2], [2, 3, 1])
check("7.2 section: every row of the common-sum sample adds up to 6",
      [sum(S3.row(i)) for i in range(3)], [6, 6, 6])
S3c = cadd(cadd(S3, 0, 1, 1), 0, 2, 1)
check("7.2 section: after c1 + c2 + c3 column 1 is (6,6,6)", list(S3c[:, 0]), [6, 6, 6])
check("7.2 section: det = 6 x 3 = 18", (S3.det(), S3c.det() / 6), (18, 3))
S3e = radd(radd(cscale(S3c, 0, sp.Rational(1, 6)), 1, 0, -1), 2, 0, -1)
check("7.2 section: then r2 - r1, r3 - r1 and expand along column 1",
      (S3e, S3e.minor_submatrix(0, 0).det()), (M([1, 2, 3], [0, -1, -1], [0, 1, -2]), 3))

# ex1 (low, fill-in): |2 1 3; 0 2 1; 1 -1 2| = 5
A21 = M([2, 1, 3], [0, 2, 1], [1, -1, 2])
check("7.2 ex1 det = 5", A21.det(), 5)
check("7.2 ex1 by the diagonal rule: 8 + 1 + 0 - 6 - 0 - (-2)",
      2 * 2 * 2 + 1 * 1 * 1 + 3 * 0 * -1 - 3 * 2 * 1 - 1 * 0 * 2 - 2 * 1 * -1, 5)
check("7.2 ex1 expansion along row 1: 2(4+1) - 1(0-1) + 3(0-2)",
      2 * (2 * 2 - 1 * -1) - 1 * (0 * 2 - 1 * 1) + 3 * (0 * -1 - 2 * 1), 5)
check("7.2 ex1 positive products aei, bfg, cdh", [2 * 2 * 2, 1 * 1 * 1, 3 * 0 * -1], [8, 1, 0])
check("7.2 ex1 negative products ceg, bdi, afh", [3 * 2 * 1, 1 * 0 * 2, 2 * 1 * -1], [6, 0, -2])
check("7.2 ex1 pitfall: adding all six products gives 13", 8 + 1 + 0 + 6 + 0 + -2, 13)
check("7.2 ex1 pitfall: dropping only the sign of ceg gives 17", 8 + 1 + 0 + 6 - 0 - (-2), 17)

# ex2 (medium, fill-in): roots of |x 1 1; 1 x 1; 1 1 x| = 0 -> x = 1 (double), x = -2
D22 = M([x, 1, 1], [1, x, 1], [1, 1, x])
check("7.2 ex2 det expanded = x^3 - 3x + 2", sp.expand(D22.det()), x ** 3 - 3 * x + 2)
check("7.2 ex2 det factored = (x-1)^2 (x+2)", sp.factor(D22.det()), (x - 1) ** 2 * (x + 2))
check("7.2 ex2 roots with multiplicities (1 is a double root)", sp.roots(D22.det(), x), {1: 2, -2: 1})
K22 = radd(radd(D22, 1, 0, -1), 2, 0, -1)
check("7.2 ex2 after r2 - r1, r3 - r1", K22, M([x, 1, 1], [1 - x, x - 1, 0], [1 - x, 0, x - 1]))
check("7.2 ex2 row 2 = (x-1)(-1, 1, 0)",
      sp.simplify(K22.row(1) - (x - 1) * sp.Matrix([[-1, 1, 0]])), sp.zeros(1, 3))
check("7.2 ex2 row 3 = (x-1)(-1, 0, 1)",
      sp.simplify(K22.row(2) - (x - 1) * sp.Matrix([[-1, 0, 1]])), sp.zeros(1, 3))
check("7.2 ex2 after taking (x-1)^2 out the rest is x + 2", M([x, 1, 1], [-1, 1, 0], [-1, 0, 1]).det(), x + 2)
check("7.2 ex2 the rest by the diagonal rule: x + 0 + 0 - (-1) - (-1) - 0",
      x * 1 * 1 + 1 * 0 * -1 + 1 * 1 * 0 - 1 * 1 * -1 - 1 * -1 * 1 - x * 0 * 1, x + 2)
check("7.2 ex2 check: det at x = 1 and x = -2", (D22.det().subs(x, 1), D22.det().subs(x, -2)), (0, 0))
check("7.2 ex2 check: det at x = 0 is 2 (not a root)", D22.det().subs(x, 0), 2)
check("7.2 ex2 pitfall: cancelling (x-1)^2 leaves only x = -2", sp.solve(x + 2, x), [-2])
check("7.2 ex2 check: at x = 1 the three rows are identical (all ones)", D22.subs(x, 1), sp.ones(3, 3))

# ex3 (high, computation): 4th-order determinant = -12
D23 = M([0, 2, 1, 3], [1, 1, 1, 1], [1, 3, 2, 1], [1, 1, 3, 2])
check("7.2 ex3 D = -12", D23.det(), -12)
K23 = radd(radd(D23, 2, 1, -1), 3, 1, -1)
check("7.2 ex3 after r3 - r2, r4 - r2", K23, M([0, 2, 1, 3], [1, 1, 1, 1], [0, 2, 1, 0], [0, 0, 2, 1]))
check("7.2 ex3 entries of column 1 after the operations", list(K23[:, 0]), [0, 1, 0, 0])
minor21 = K23.minor_submatrix(1, 0)
check("7.2 ex3 minor M21 (delete row 2 and column 1)", minor21, M([2, 1, 3], [2, 1, 0], [0, 2, 1]))
check("7.2 ex3 M21 = 12", minor21.det(), 12)
check("7.2 ex3 M21 by the diagonal rule: 2 + 0 + 12 - 0 - 2 - 0",
      2 * 1 * 1 + 1 * 0 * 0 + 3 * 2 * 2 - 3 * 1 * 0 - 1 * 2 * 1 - 2 * 0 * 2, 12)
check("7.2 ex3 cofactor A21 = (-1)^(2+1) M21 = -12", (-1) ** (2 + 1) * minor21.det(), -12)
check("7.2 ex3 D = a21 A21 = -12", K23[1, 0] * (-1) ** (2 + 1) * minor21.det(), -12)
check("7.2 ex3 pitfall (no sign): 12", minor21.det(), 12)

# variant: 4th-order determinant = 9
D2v = M([1, 1, 1, 1], [1, 2, 1, 3], [1, 3, 2, 1], [1, 1, 3, 2])
K2v = radd(radd(radd(D2v, 1, 0, -1), 2, 0, -1), 3, 0, -1)
check("7.2 variant after r2 - r1, r3 - r1, r4 - r1", K2v, M([1, 1, 1, 1], [0, 1, 0, 2], [0, 2, 1, 0], [0, 0, 2, 1]))
check("7.2 variant expanding along column 1 gives the 3rd-order minor, det 9", K2v.minor_submatrix(0, 0).det(), 9)
check("7.2 variant D = 9", D2v.det(), 9)
check("7.2 variant the 3rd-order determinant by the diagonal rule: 1 + 0 + 8",
      1 * 1 * 1 + 0 * 0 * 0 + 2 * 2 * 2 - 2 * 1 * 0 - 0 * 2 * 1 - 1 * 0 * 2, 9)

# ======================= 7.3 matrix operations =======================
# section: laws of matrix arithmetic (checked on concrete matrices)
P, Q, R = M([1, 2], [0, 1]), M([3, 1], [2, 4]), M([0, 1], [1, 0])
check("7.3 section: (PQ)R = P(QR)", (P * Q) * R, P * (Q * R))
check("7.3 section: P(Q + R) = PQ + PR", P * (Q + R), P * Q + P * R)
check("7.3 section: (PQ)^T = Q^T P^T", (P * Q).T, Q.T * P.T)
check("7.3 section: (P^T)^T = P", P.T.T, P)
check("7.3 section: (2P)^T = 2 P^T", (2 * P).T, 2 * P.T)
check("7.3 section: (P + Q)^T = P^T + Q^T", (P + Q).T, P.T + Q.T)
check("7.3 section: A E = E A = A", (P * E2, E2 * P), (P, P))
check("7.3 section: 1 A = A and A + O = A", (1 * P, P + sp.zeros(2)), (P, P))
check("7.3 section: P^2 P^3 = P^5 and (P^3)^2 = P^6", (P ** 2 * P ** 3, (P ** 3) ** 2), (P ** 5, P ** 6))
check("7.3 section: (PQ)^2 != P^2 Q^2 in general",
      bool(sp.simplify((P * Q) ** 2 - P ** 2 * Q ** 2) != sp.zeros(2)), True)
check("7.3 section: (P + Q)^2 != P^2 + 2PQ + Q^2 in general",
      bool(sp.simplify((P + Q) ** 2 - (P ** 2 + 2 * P * Q + Q ** 2)) != sp.zeros(2)), True)
check("7.3 section: |P^3| = |P|^3", (P ** 3).det(), P.det() ** 3)
check("7.3 section: |PQ| = |P| |Q|", (P * Q).det(), P.det() * Q.det())
check("7.3 section: (E + B)^2 = E + 2B + B^2 because EB = BE (B = [[0,1],[0,0]])",
      (E2 + M([0, 1], [0, 0])) ** 2, E2 + 2 * M([0, 1], [0, 0]) + M([0, 1], [0, 0]) ** 2)
Z1, Z2 = M([1, 1], [1, 1]), M([1, 1], [-1, -1])
check("7.3 section: AB = 0 although A != 0 and B != 0",
      (Z1 * Z2, bool(Z1 != sp.zeros(2)), bool(Z2 != sp.zeros(2))), (sp.zeros(2), True, True))
check("7.3 section: so AB = A O does not imply B = O (no cancellation)",
      (Z1 * Z2, Z1 * sp.zeros(2), bool(Z2 != sp.zeros(2))), (sp.zeros(2), sp.zeros(2), True))
# column-times-row type
al = sp.Matrix([1, 2, 3])
Mrank1 = al * al.T
check("7.3 section: (1,2,3)^T (1,2,3) = [[1,2,3],[2,4,6],[3,6,9]]", Mrank1, M([1, 2, 3], [2, 4, 6], [3, 6, 9]))
check("7.3 section: (1,2,3) (1,2,3)^T = 14 is a number", (al.T * al)[0], 14)
check("7.3 section: A^2 = 14 A for A = alpha alpha^T", Mrank1 ** 2, 14 * Mrank1)
check("7.3 section: A^n = 14^(n-1) A for n = 1..6",
      [Mrank1 ** k for k in range(1, 7)], [14 ** (k - 1) * Mrank1 for k in range(1, 7)])

# ex1 (low, fill-in): AB for A = [[1,2],[3,4]], B = [[2,0],[1,1]]
A31, B31 = M([1, 2], [3, 4]), M([2, 0], [1, 1])
AB31, BA31 = A31 * B31, B31 * A31
check("7.3 ex1 AB = [[4,2],[10,4]]", AB31, M([4, 2], [10, 4]))
check("7.3 ex1 entry (1,1) = 1*2 + 2*1", A31.row(0).dot(B31.col(0)), 4)
check("7.3 ex1 entry (1,2) = 1*0 + 2*1", A31.row(0).dot(B31.col(1)), 2)
check("7.3 ex1 entry (2,1) = 3*2 + 4*1", A31.row(1).dot(B31.col(0)), 10)
check("7.3 ex1 entry (2,2) = 3*0 + 4*1", A31.row(1).dot(B31.col(1)), 4)
check("7.3 ex1 pitfall: BA (wrong order) = [[2,4],[4,6]]", BA31, M([2, 4], [4, 6]))
check("7.3 ex1 AB != BA", bool(AB31 != BA31), True)
check("7.3 ex1 (AB)^2 != A^2 B^2 for these matrices", bool(AB31 ** 2 != A31 ** 2 * B31 ** 2), True)

# ex2 (medium, computation): AB, BA, A^T B^T for 2x3 and 3x2 matrices
A32 = M([1, 2, 0], [-1, 1, 1])
B32 = M([1, 0], [1, 1], [0, -1])
AB32, BA32 = A32 * B32, B32 * A32
check("7.3 ex2 shapes: A is 2x3, B is 3x2, AB is 2x2, BA is 3x3", (A32.shape, B32.shape, AB32.shape, BA32.shape),
      ((2, 3), (3, 2), (2, 2), (3, 3)))
check("7.3 ex2 AB = [[3,2],[0,0]]", AB32, M([3, 2], [0, 0]))
check("7.3 ex2 BA = [[1,2,0],[0,3,1],[1,-1,-1]]", BA32, M([1, 2, 0], [0, 3, 1], [1, -1, -1]))
check("7.3 ex2 A^T = [[1,-1],[2,1],[0,1]]", A32.T, M([1, -1], [2, 1], [0, 1]))
check("7.3 ex2 B^T = [[1,1,0],[0,1,-1]]", B32.T, M([1, 1, 0], [0, 1, -1]))
check("7.3 ex2 A^T B^T = [[1,0,1],[2,3,-1],[0,1,-1]]", A32.T * B32.T, M([1, 0, 1], [2, 3, -1], [0, 1, -1]))
check("7.3 ex2 A^T B^T = (BA)^T", A32.T * B32.T, BA32.T)
check("7.3 ex2 pitfall: B^T A^T = (AB)^T = [[3,0],[2,0]] is a 2x2 matrix",
      (B32.T * A32.T, (B32.T * A32.T).shape), (M([3, 0], [2, 0]), (2, 2)))
check("7.3 ex2 pitfall: B^T A^T (2x2) and A^T B^T (3x3) do not even have the same shape",
      ((B32.T * A32.T).shape, (A32.T * B32.T).shape), ((2, 2), (3, 3)))
check("7.3 ex2 shapes of the transposes: A^T is 3x2, B^T is 2x3", (A32.T.shape, B32.T.shape), ((3, 2), (2, 3)))

# ex3 (high, computation): A = [[1,1],[0,1]], A^n = [[1,n],[0,1]]
A33 = M([1, 1], [0, 1])
N33 = A33 - E2
check("7.3 ex3 A^2 = [[1,2],[0,1]]", A33 ** 2, M([1, 2], [0, 1]))
check("7.3 ex3 A^3 = [[1,3],[0,1]]", A33 ** 3, M([1, 3], [0, 1]))
check("7.3 ex3 A^4 = [[1,4],[0,1]]", A33 ** 4, M([1, 4], [0, 1]))
check("7.3 ex3 A = E + B with B = [[0,1],[0,0]] and B^2 = 0", (N33, N33 ** 2), (M([0, 1], [0, 0]), sp.zeros(2)))
check("7.3 ex3 induction step: [[1,n],[0,1]] A = [[1,n+1],[0,1]]", M([1, n], [0, 1]) * A33, M([1, n + 1], [0, 1]))
check("7.3 ex3 E + nB = [[1,n],[0,1]]", E2 + n * N33, M([1, n], [0, 1]))
check("7.3 ex3 A^n = [[1,n],[0,1]] for n = 1..10",
      [A33 ** k for k in range(1, 11)], [M([1, k], [0, 1]) for k in range(1, 11)])
check("7.3 ex3 |A^n| = 1 for n = 1..6", [sp.Integer((A33 ** k).det()) for k in range(1, 7)], [1] * 6)
check("7.3 ex3 pitfall: raising every entry to the 7th power gives back A, not A^7",
      (sp.Matrix([[e ** 7 for e in A33.row(i)] for i in range(2)]), bool(A33 ** 7 != A33)), (A33, True))
check("7.3 ex3 pitfall: A^2 != A", bool(sp.simplify(A33 - A33 ** 2) != sp.zeros(2)), True)

# variant: A = [[1,0,2],[0,1,0],[0,0,1]], A^n = [[1,0,2n],[0,1,0],[0,0,1]]
A3v = M([1, 0, 2], [0, 1, 0], [0, 0, 1])
N3v = A3v - E3
check("7.3 variant A = E + B with B^2 = 0", N3v ** 2, sp.zeros(3))
check("7.3 variant A^2 = [[1,0,4],[0,1,0],[0,0,1]]", A3v ** 2, M([1, 0, 4], [0, 1, 0], [0, 0, 1]))
check("7.3 variant A^3 = [[1,0,6],[0,1,0],[0,0,1]]", A3v ** 3, M([1, 0, 6], [0, 1, 0], [0, 0, 1]))
check("7.3 variant induction step", M([1, 0, 2 * n], [0, 1, 0], [0, 0, 1]) * A3v,
      M([1, 0, 2 * (n + 1)], [0, 1, 0], [0, 0, 1]))
check("7.3 variant A^n = [[1,0,2n],[0,1,0],[0,0,1]] for n = 1..8",
      [A3v ** k for k in range(1, 9)], [M([1, 0, 2 * k], [0, 1, 0], [0, 0, 1]) for k in range(1, 9)])

# ======================= 7.4 special matrices =======================
# section: properties of the special matrices
k = sp.symbols("k")
G3 = M([1, 2, 0], [3, 0, 1], [0, 1, 2])
check("7.4 section: E A = A E = A", (E3 * G3, G3 * E3), (G3, G3))
check("7.4 section: E^n = E", E3 ** 5, E3)
check("7.4 section: (kE) A = A (kE) = kA", (k * E3 * G3, G3 * k * E3), (k * G3, k * G3))
check("7.4 section: A + O = A", G3 + sp.zeros(3), G3)
check("7.4 section: product of two diagonal matrices is diagonal",
      sp.diag(1, 2, 3) * sp.diag(4, 5, 6), sp.diag(4, 10, 18))
check("7.4 section: sum of two diagonal matrices is diagonal",
      sp.diag(1, 2, 3) + sp.diag(4, 5, 6), sp.diag(5, 7, 9))
check("7.4 section: power of a diagonal matrix", sp.diag(2, 3) ** 3, sp.diag(8, 27))
check("7.4 section: a diagonal matrix is symmetric", sp.diag(1, 2).T, sp.diag(1, 2))
check("7.4 section: a diagonal matrix is both upper and lower triangular",
      (offdiag(sp.diag(1, 2, 3)) == [], sp.diag(1, 2, 3).T, sp.diag(1, 2, 3)), (True, sp.diag(1, 2, 3), sp.diag(1, 2, 3)))
check("7.4 section: E is a scalar matrix (k = 1) and a scalar matrix is diagonal",
      (sp.eye(3), 2 * E3, offdiag(2 * E3)), (E3, sp.diag(2, 2, 2), []))
U1, U2 = M([1, 2, 1], [0, 3, 1], [0, 0, 2]), M([2, 1, 1], [0, 1, 4], [0, 0, 3])
check("7.4 section: sum of two upper-triangular matrices is upper triangular", U1 + U2, M([3, 3, 2], [0, 4, 5], [0, 0, 5]))
check("7.4 section: product of two upper-triangular matrices is upper triangular", U1 * U2, M([2, 3, 12], [0, 3, 15], [0, 0, 6]))
check("7.4 section: transpose of an upper-triangular matrix is lower triangular", U1.T, M([1, 0, 0], [2, 3, 0], [1, 1, 2]))
K3 = M([0, 1, -2], [-1, 0, 3], [2, -3, 0])
check("7.4 section: skew-symmetric K^T = -K", K3.T, -K3)
check("7.4 section: diagonal entries of a skew-symmetric matrix are 0", list(K3.diagonal()), [0, 0, 0])
check("7.4 section: A + A^T is symmetric", (G3 + G3.T).T, G3 + G3.T)
a, b, c, d = sp.symbols("a b c d")
S, T2 = M([a, b], [b, d]), M([c, -1], [-1, 2])
check("7.4 section: (S + T)^T = S + T for symmetric S, T", (S + T2).T, S + T2)
check("7.4 section: (S^3)^T = S^3 for symmetric S", (S ** 3).T, S ** 3)
check("7.4 section: (kS)^T = kS", sp.simplify((c * S).T - c * S), sp.zeros(2))
check("7.4 section: (ST)^T = T S for symmetric S, T", (S * T2).T, T2 * S)
check("7.4 section: (ST)^T - ST = TS - ST, so ST is symmetric exactly when ST = TS",
      sp.simplify((S * T2).T - S * T2 - (T2 * S - S * T2)), sp.zeros(2))

# ex1 (low, choice): A = [[1,2,3],[0,2,3],[0,0,3]] is upper triangular
A41 = M([1, 2, 3], [0, 2, 3], [0, 0, 3])
check("7.4 ex1 entries below the diagonal", [A41[i, j] for i in range(3) for j in range(3) if i > j], [0, 0, 0])
check("7.4 ex1 entries above the diagonal are not all 0 (so not diagonal)",
      [A41[i, j] for i in range(3) for j in range(3) if i < j], [2, 3, 3])
check("7.4 ex1 diagonal entries are not all equal (so not a scalar matrix)", list(A41.diagonal()), [1, 2, 3])
check("7.4 ex1 A^T = [[1,0,0],[2,2,0],[3,3,3]] is lower triangular (option D is wrong)",
      (A41.T, bool(A41.T != A41)), (M([1, 0, 0], [2, 2, 0], [3, 3, 3]), True))
check("7.4 ex1 option A is wrong: A is not diagonal", bool(A41 != sp.diag(*list(A41.diagonal()))), True)

# ex2 (medium, choice): product of symmetric matrices need not be symmetric
A42 = M([0, 1, 0], [1, 0, 0], [0, 0, 0])
B42 = M([1, 0, 0], [0, 0, 0], [0, 0, 0])
AB42 = A42 * B42
check("7.4 ex2 A and B of the counterexample are symmetric", (A42.T, B42.T), (A42, B42))
check("7.4 ex2 AB = [[0,0,0],[1,0,0],[0,0,0]]", AB42, M([0, 0, 0], [1, 0, 0], [0, 0, 0]))
check("7.4 ex2 BA = [[0,1,0],[0,0,0],[0,0,0]]", B42 * A42, M([0, 1, 0], [0, 0, 0], [0, 0, 0]))
check("7.4 ex2 (AB)^T = BA != AB", (AB42.T, bool(AB42.T != AB42)), (B42 * A42, True))
check("7.4 ex2 AB != BA in the counterexample", bool(AB42 != B42 * A42), True)
check("7.4 ex2 option A: A + B is symmetric", (A42 + B42).T, A42 + B42)
check("7.4 ex2 option B: A^2 is symmetric", (A42 ** 2).T, A42 ** 2)
check("7.4 ex2 option D: 3A is symmetric", (3 * A42).T, 3 * A42)

# ex3 (high, choice): only C (A symmetric => A^3 symmetric) is true
Dg, Ut = sp.diag(1, 2), M([1, 1], [0, 1])
DU = Dg * Ut
check("7.4 ex3 option A: diag(1,2) [[1,1],[0,1]] = [[1,1],[0,2]]", DU, M([1, 1], [0, 2]))
check("7.4 ex3 option A: the product is not diagonal", bool(DU != sp.diag(DU[0, 0], DU[1, 1])), True)
check("7.4 ex3 option B: [[1,1],[0,1]]^T = [[1,0],[1,1]] is lower, not upper triangular",
      (Ut.T, bool(Ut.T != Ut)), (M([1, 0], [1, 1]), True))
check("7.4 ex3 option C: (A^3)^T = A^3 for the symmetric A of ex2", (A42 ** 3).T, A42 ** 3)
check("7.4 ex3 option C: (A^3)^T = A^3 for another symmetric matrix", (((G3 + G3.T) ** 3).T, (G3 + G3.T) ** 3),
      ((G3 + G3.T) ** 3, (G3 + G3.T) ** 3))
Nm = M([0, 1], [0, 0])
check("7.4 ex3 option D: N^2 = 0 is symmetric", Nm ** 2, sp.zeros(2))
check("7.4 ex3 option D: but N^T = [[0,0],[1,0]] != N", (Nm.T, bool(Nm.T != Nm)), (M([0, 0], [1, 0]), True))

# variant: which of AB, AB^2, BAB, A^2 B is always symmetric -> BAB
Av, Bv = M([1, 1], [1, 0]), M([0, 1], [1, 1])
check("7.4 variant A and B of the counterexample are symmetric", (Av.T, Bv.T), (Av, Bv))
check("7.4 variant option A: AB = [[1,2],[0,1]] is not symmetric",
      (Av * Bv, bool((Av * Bv).T != Av * Bv)), (M([1, 2], [0, 1]), True))
check("7.4 variant option B: AB^2 = [[2,3],[1,1]] is not symmetric",
      (Av * Bv ** 2, bool((Av * Bv ** 2).T != Av * Bv ** 2)), (M([2, 3], [1, 1]), True))
check("7.4 variant option D: A^2 B = [[1,3],[1,2]] is not symmetric",
      (Av ** 2 * Bv, bool((Av ** 2 * Bv).T != Av ** 2 * Bv)), (M([1, 3], [1, 2]), True))
check("7.4 variant option C: BAB = [[0,1],[1,3]] is symmetric",
      (Bv * Av * Bv, (Bv * Av * Bv).T), (M([0, 1], [1, 3]), M([0, 1], [1, 3])))
check("7.4 variant (BAB)^T = A^T B^T A^T = BAB in general (symbolic symmetric A, B)",
      (S * T2 * S).T, S * T2 * S)

# ======================= 7.5 inverse matrices and matrix equations =======================
# section: properties of inverses (A52 is the matrix of ex2, N3 is invertible)
A52 = M([1, 1, 1], [0, 1, 1], [1, 0, 1])
N3 = M([1, 0, 2], [0, 1, 0], [0, 0, 1])
check("7.5 section: (AB)^-1 = B^-1 A^-1", (A52 * N3).inv(), N3.inv() * A52.inv())
check("7.5 section: A^-1 B^-1 is NOT (AB)^-1", bool((A52 * N3).inv() != A52.inv() * N3.inv()), True)
check("7.5 section: (A^-1)^-1 = A", A52.inv().inv(), A52)
check("7.5 section: (A^T)^-1 = (A^-1)^T", A52.T.inv(), A52.inv().T)
check("7.5 section: (kA)^-1 = (1/k) A^-1", (5 * A52).inv(), A52.inv() / 5)
check("7.5 section: |A^-1| = 1/|A|", A52.inv().det(), sp.Rational(1, A52.det()))
check("7.5 section: inverse of a diagonal matrix (non-zero diagonal)", sp.diag(2, 5).inv(), sp.diag(sp.Rational(1, 2), sp.Rational(1, 5)))
check("7.5 section: a matrix with |A| = 0 is not invertible (here |A| = 0)", M([1, 2], [2, 4]).det(), 0)
check("7.5 section: for that matrix the left block of (A | E) gets a zero row after r2 - 2 r1",
      radd(M([1, 2], [2, 4]).row_join(E2), 1, 0, -2), M([1, 2, 1, 0], [0, 0, -2, 1]))
check("7.5 section: |A| = 0 does not mean A = O", bool(M([1, 2], [2, 4]) != sp.zeros(2)), True)

# ex1 (low, fill-in): A = [[1,2],[3,5]], A^-1 = [[-5,2],[3,-1]]
A51 = M([1, 2], [3, 5])
A51i = M([-5, 2], [3, -1])
check("7.5 ex1 |A| = 1*5 - 2*3 = -1", A51.det(), -1)
check("7.5 ex1 adjugate: swap the diagonal, change the signs off it = [[5,-2],[-3,1]]",
      A51.adjugate(), M([5, -2], [-3, 1]))
check("7.5 ex1 A^-1 = (1/|A|) A* = [[-5,2],[3,-1]]", A51.adjugate() / A51.det(), A51i)
check("7.5 ex1 A^-1 by inv()", A51.inv(), A51i)
check("7.5 ex1 A A^-1 = E and A^-1 A = E", (A51 * A51i, A51i * A51), (E2, E2))
check("7.5 ex1 pitfall: without dividing by |A| one gets -A^-1", A51 * M([5, -2], [-3, 1]), -E2)
wrong51 = M([1, -3], [-2, 5])
check("7.5 ex1 pitfall: the wrong recipe (negate the diagonal, swap the others) does not give the inverse",
      (A51 * wrong51, bool(A51 * wrong51 != E2)), (M([-3, 7], [-7, 16]), True))

# ex2 (medium, computation): A = [[1,1,1],[0,1,1],[1,0,1]], A^-1 by row operations and by the adjugate
A52i = M([1, -1, 0], [1, 0, -1], [-1, 1, 1])
check("7.5 ex2 |A| = 1", A52.det(), 1)
check("7.5 ex2 |A| by expanding along column 1: 1(1-0) + 1 (+1)(1-1) = 1 + 0",
      1 * (1 * 1 - 1 * 0) + 0 * (-1) ** (2 + 1) * (1 * 1 - 1 * 1) + 1 * (-1) ** (3 + 1) * (1 * 1 - 1 * 1), 1)
check("7.5 ex2 the two 2nd-order minors of that expansion", (M([1, 1], [0, 1]).det(), M([1, 1], [1, 1]).det()), (1, 0))
check("7.5 ex2 A^-1 A = E as well", A52i * A52, E3)
S0 = A52.row_join(E3)
S1 = radd(S0, 2, 0, -1)
S2 = radd(S1, 2, 1, 1)
S3 = radd(radd(S2, 1, 2, -1), 0, 2, -1)
S4 = radd(S3, 0, 1, -1)
check("7.5 ex2 step 0: (A | E)", S0, M([1, 1, 1, 1, 0, 0], [0, 1, 1, 0, 1, 0], [1, 0, 1, 0, 0, 1]))
check("7.5 ex2 step 1: r3 - r1", S1, M([1, 1, 1, 1, 0, 0], [0, 1, 1, 0, 1, 0], [0, -1, 0, -1, 0, 1]))
check("7.5 ex2 step 2: r3 + r2", S2, M([1, 1, 1, 1, 0, 0], [0, 1, 1, 0, 1, 0], [0, 0, 1, -1, 1, 1]))
check("7.5 ex2 step 3: r2 - r3, r1 - r3", S3, M([1, 1, 0, 2, -1, -1], [0, 1, 0, 1, 0, -1], [0, 0, 1, -1, 1, 1]))
check("7.5 ex2 step 4: r1 - r2 gives (E | A^-1)", S4, M([1, 0, 0, 1, -1, 0], [0, 1, 0, 1, 0, -1], [0, 0, 1, -1, 1, 1]))
check("7.5 ex2 the five row steps are left products with elementary matrices",
      E_add(3, 0, 1, -1) * E_add(3, 0, 2, -1) * E_add(3, 1, 2, -1) * E_add(3, 2, 1, 1) * E_add(3, 2, 0, -1) * S0, S4)
check("7.5 ex2 A^-1 = [[1,-1,0],[1,0,-1],[-1,1,1]]", A52.inv(), A52i)
check("7.5 ex2 A A^-1 = E", A52 * A52i, E3)
check("7.5 ex2 adjugate A* = [[1,-1,0],[1,0,-1],[-1,1,1]]", A52.adjugate(), A52i)
check("7.5 ex2 A A* = |A| E", A52 * A52.adjugate(), A52.det() * E3)
cof = sp.Matrix(3, 3, lambda i, j: A52.cofactor(i, j))
check("7.5 ex2 matrix of cofactors (rows i, columns j) = [[1,1,-1],[-1,0,1],[0,-1,1]]", cof, M([1, 1, -1], [-1, 0, 1], [0, -1, 1]))
check("7.5 ex2 A* is the transpose of the matrix of cofactors", A52.adjugate(), cof.T)
check("7.5 ex2 pitfall: the non-transposed matrix of cofactors is not A^-1", bool(A52 * cof != E3), True)
check("7.5 ex2 pitfall: A times that matrix, entry (1,1) is 0 instead of 1", (A52 * cof)[0, 0], 0)
check("7.5 ex2 minors and signs: M11 = 1, A12 = 1, A13 = -1", (A52.minor_submatrix(0, 0).det(), A52.cofactor(0, 1), A52.cofactor(0, 2)), (1, 1, -1))

# ex3 (high, computation): solve A X B = C
A53 = M([1, 1, 0], [0, 1, 1], [1, 1, 1])
B53 = M([2, 1], [1, 1])
C53 = M([5, 4], [3, 2], [7, 5])
A53i = M([0, -1, 1], [1, 1, -1], [-1, 0, 1])
B53i = M([1, -1], [-1, 2])
X53 = M([1, 2], [0, 1], [1, 0])
check("7.5 ex3 |A| = 1 and |B| = 1", (A53.det(), B53.det()), (1, 1))
check("7.5 ex3 |A| by expanding along column 1: 1(1-1) + 0 + 1 (+1)(1-0) = 1",
      1 * (1 * 1 - 1 * 1) + 0 * (-1) ** (2 + 1) * (1 * 1 - 1 * 1) + 1 * (-1) ** (3 + 1) * (1 * 1 - 0 * 1), 1)
check("7.5 ex3 |B| = 2*1 - 1*1", 2 * 1 - 1 * 1, 1)
check("7.5 ex3 the two 2nd-order minors of that expansion", (M([1, 1], [1, 1]).det(), M([1, 0], [1, 1]).det()), (0, 1))
T0 = A53.row_join(E3)
T1 = radd(T0, 2, 0, -1)
T2 = radd(T1, 1, 2, -1)
T3 = radd(T2, 0, 1, -1)
check("7.5 ex3 step 1 (A | E) -> r3 - r1", T1, M([1, 1, 0, 1, 0, 0], [0, 1, 1, 0, 1, 0], [0, 0, 1, -1, 0, 1]))
check("7.5 ex3 step 2: r2 - r3", T2, M([1, 1, 0, 1, 0, 0], [0, 1, 0, 1, 1, -1], [0, 0, 1, -1, 0, 1]))
check("7.5 ex3 step 3: r1 - r2 gives (E | A^-1)", T3, M([1, 0, 0, 0, -1, 1], [0, 1, 0, 1, 1, -1], [0, 0, 1, -1, 0, 1]))
check("7.5 ex3 the three row steps are left products with elementary matrices",
      E_add(3, 0, 1, -1) * E_add(3, 1, 2, -1) * E_add(3, 2, 0, -1) * T0, T3)
check("7.5 ex3 A^-1 = [[0,-1,1],[1,1,-1],[-1,0,1]]", A53.inv(), A53i)
check("7.5 ex3 B^-1 = (1/|B|) [[1,-1],[-1,2]]", (B53.inv(), B53.adjugate() / B53.det()), (B53i, B53i))
check("7.5 ex3 A^-1 C = [[4,3],[1,1],[2,1]]", A53i * C53, M([4, 3], [1, 1], [2, 1]))
check("7.5 ex3 X = A^-1 C B^-1 = [[1,2],[0,1],[1,0]]", A53i * C53 * B53i, X53)
check("7.5 ex3 check: A X B = C", A53 * X53 * B53, C53)
check("7.5 ex3 X is 3x2 (same shape as C)", (X53.shape, C53.shape), ((3, 2), (3, 2)))
check("7.5 ex3 left-multiplying by A^-1: A^-1 (A X) = X", A53i * (A53 * X53), X53)
check("7.5 ex3 right-multiplying by B^-1: (X B) B^-1 = X", (X53 * B53) * B53i, X53)
check("7.5 ex3 pitfall: B^-1 (2x2) times C (3x2) is not conformable", B53i.cols == C53.rows, False)
check("7.5 ex3 pitfall: A^-1 (3x3) times B^-1 (2x2) is not conformable", A53i.cols == B53i.rows, False)
check("7.5 ex3 pitfall: the wrong equation 'X B = C A^-1' cannot even be formed: X B is 3x2, C (3x2) times A^-1 (3x3) is not conformable",
      ((X53 * B53).shape, C53.cols == A53i.rows), ((3, 2), False))

# variant: solve X A = B -> X = B A^-1
A5v = M([2, 1, 0], [1, 1, 1], [0, 1, 1])
B5v = M([1, 1, 1], [0, 1, 2], [1, 0, 1])
A5vi = M([0, 1, -1], [1, -2, 2], [-1, 2, -1])
X5v = M([0, 1, 0], [-1, 2, 0], [-1, 3, -2])
check("7.5 variant |A| = -1", A5v.det(), -1)
check("7.5 variant adjugate A* = [[0,-1,1],[-1,2,-2],[1,-2,1]]", A5v.adjugate(), M([0, -1, 1], [-1, 2, -2], [1, -2, 1]))
check("7.5 variant A^-1 = A* / |A| = [[0,1,-1],[1,-2,2],[-1,2,-1]]", (A5v.inv(), A5v.adjugate() / A5v.det()), (A5vi, A5vi))
check("7.5 variant X = B A^-1 = [[0,1,0],[-1,2,0],[-1,3,-2]]", B5v * A5vi, X5v)
check("7.5 variant check: X A = B", X5v * A5v, B5v)
check("7.5 variant wrong order: A^-1 B is not the solution", bool(A5vi * B5v != X5v), True)

# ======================= 7.6 elementary operations and elementary matrices =======================
# section: the three families, their inverses and transposes, left = rows / right = columns
Es, Ec, Ea = E_swap(3, 0, 2), E_scale(3, 1, 5), E_add(3, 0, 2, 4)
check("7.6 section: swap type E(1,3)", Es, M([0, 0, 1], [0, 1, 0], [1, 0, 0]))
check("7.6 section: scale type E(2(5))", Ec, sp.diag(1, 5, 1))
check("7.6 section: add type E(13(4)): row 1 := row 1 + 4 row 3", Ea, M([1, 0, 4], [0, 1, 0], [0, 0, 1]))
check("7.6 section: E(i,j)^-1 = E(i,j)", Es.inv(), Es)
check("7.6 section: E(i(k))^-1 = E(i(1/k))", Ec.inv(), E_scale(3, 1, sp.Rational(1, 5)))
check("7.6 section: E(ij(k))^-1 = E(ij(-k))", Ea.inv(), E_add(3, 0, 2, -4))
check("7.6 section: transposes are elementary matrices again", (Es.T, Ec.T, Ea.T), (Es, Ec, E_add(3, 2, 0, 4)))
check("7.6 section: determinants (-1, 5, 1)", (Es.det(), Ec.det(), Ea.det()), (-1, 5, 1))
H = M([1, 2, 3], [4, 5, 6], [7, 8, 10])
check("7.6 section: E A = the same ROW operation on A (swap)", Es * H, rswap(H, 0, 2))
check("7.6 section: E A = the same ROW operation on A (scale)", Ec * H, rscale(H, 1, 5))
check("7.6 section: E A = the same ROW operation on A (add)", Ea * H, radd(H, 0, 2, 4))
check("7.6 section: A E = a COLUMN operation (swap)", H * Es, cswap(H, 0, 2))
check("7.6 section: A E = a COLUMN operation (scale)", H * Ec, cscale(H, 1, 5))
check("7.6 section: A E for p_ij = k: column j := column j + k (column i)", H * Ea, cadd(H, 2, 0, 4))
P63 = M([1, 0, 0], [0, 0, 1], [0, 1, 0])
check("7.6 section: P A swaps rows 2, 3 while A P swaps columns 2, 3", (P63 * H, H * P63), (rswap(H, 1, 2), cswap(H, 1, 2)))
check("7.6 section: ranks after elementary operations are unchanged",
      [m.rank() for m in (P63 * H, H * P63, Ec * H, H * Ea, radd(H, 1, 0, 3))], [H.rank()] * 5)
check("7.6 section: A A^-1 = E for every elementary matrix", (Es * Es.inv(), Ec * Ec.inv(), Ea * Ea.inv()), (E3, E3, E3))
# matrix equivalence: same shape + same rank <=> equivalent (via the canonical form)
W1 = M([1, 2, 3], [2, 4, 6], [1, 1, 1])
W2 = M([1, 0, 2], [0, 1, 1], [1, 1, 3])
P1c, Q1c, C1c = to_canonical(W1)
P2c, Q2c, C2c = to_canonical(W2)
check("7.6 section: r(W1) = r(W2) = 2", (W1.rank(), W2.rank()), (2, 2))
check("7.6 section: P W1 Q = [[1,0,0],[0,1,0],[0,0,0]] with P, Q products of elementary matrices",
      P1c * W1 * Q1c, canonical_of_rank((3, 3), 2))
check("7.6 section: W2 reduces to the same form", (P2c * W2 * Q2c, C2c),
      (canonical_of_rank((3, 3), 2), canonical_of_rank((3, 3), 2)))
check("7.6 section: so W2 = (P W1 Q) with invertible P, Q",
      (P2c.inv() * P1c) * W1 * (Q1c * Q2c.inv()), W2)
W3 = M([1, 2, 3], [1, 2, 3])
P3c, Q3c, C3c = to_canonical(W3)
W4 = M([1, 0], [2, 0], [0, 0])
P4c, Q4c, C4c = to_canonical(W4)
check("7.6 section: a rank-1 matrix of shape 2x3 and one of shape 3x2 have canonical forms of different shapes",
      (P3c * W3 * Q3c, P4c * W4 * Q4c), (canonical_of_rank((2, 3), 1), canonical_of_rank((3, 2), 1)))
W5 = M([1, 0], [0, 0])
P5c, Q5c, C5c = to_canonical(W5)
check("7.6 section: same rank 1 but shapes 2x2 vs 2x3 give different canonical forms (not equivalent)",
      (P5c * W5 * Q5c, C5c.shape == C3c.shape), (canonical_of_rank((2, 2), 1), False))

# ex1 (low, choice): which matrix is elementary
OA = M([1, 0, 0], [0, 1, 0], [0, 2, 1])
OB = M([1, 0, 0], [0, 0, 0], [0, 0, 1])
OC = M([2, 0, 0], [0, 2, 0], [0, 0, 1])
OD = M([1, 1, 0], [0, 1, 1], [0, 0, 1])
check("7.6 ex1 option A = eye(3) after r3 + 2 r2 (ONE operation)", radd(E3, 2, 1, 2), OA)
check("7.6 ex1 option A: one non-zero off-diagonal entry, det 1", (offdiag(OA), OA.det()), ([2], 1))
check("7.6 ex1 option B: det = 0, and no elementary operation produces a zero row", OB.det(), 0)
check("7.6 ex1 option B: elementary matrices are invertible (non-zero det), this one is not",
      (bool(Es.det() != 0), bool(Ec.det() != 0), bool(Ea.det() != 0), OB.det() != 0), (True, True, True, False))
check("7.6 ex1 option C: diagonal entries differing from 1 are rows 1 and 2 (two scalings needed)",
      [i + 1 for i in range(3) if OC[i, i] != 1], [1, 2])
check("7.6 ex1 option C: eye(3) after r1 x 2 AND r2 x 2", (rscale(rscale(E3, 0, 2), 1, 2), bool(rscale(E3, 0, 2) != OC)),
      (OC, True))
check("7.6 ex1 option D: two non-zero off-diagonal entries (two additions needed)", offdiag(OD), [1, 1])
check("7.6 ex1 option D: eye(3) after r1 + r2 AND r2 + r3", (radd(radd(E3, 0, 1, 1), 1, 2, 1), bool(radd(E3, 0, 1, 1) != OD)),
      (OD, True))

# ex2 (medium, choice): P = eye(3) with r3 - 2 r1, what is A P
P62 = M([1, 0, 0], [0, 1, 0], [-2, 0, 1])
A62 = M([1, 2, 3], [4, 5, 6], [7, 8, 9])
check("7.6 ex2 P = eye(3) after r3 - 2 r1", radd(E3, 2, 0, -2), P62)
check("7.6 ex2 A P = A after c1 - 2 c3 (option A, the answer)", A62 * P62, cadd(A62, 0, 2, -2))
check("7.6 ex2 A P = [[-5,2,3],[-8,5,6],[-11,8,9]]", A62 * P62, M([-5, 2, 3], [-8, 5, 6], [-11, 8, 9]))
check("7.6 ex2 column 1 of A P = column 1 of A - 2 (column 3 of A)", (A62 * P62).col(0), A62.col(0) - 2 * A62.col(2))
check("7.6 ex2 columns 2 and 3 of A P are those of A", (A62 * P62)[:, 1:], A62[:, 1:])
check("7.6 ex2 option B (c3 - 2 c1) gives a different matrix", bool(cadd(A62, 2, 0, -2) != A62 * P62), True)
check("7.6 ex2 option C (r3 - 2 r1) is P A, a different matrix from A P",
      (bool(radd(A62, 2, 0, -2) != A62 * P62), P62 * A62), (True, M([1, 2, 3], [4, 5, 6], [5, 4, 3])))
check("7.6 ex2 option D (r1 - 2 r3) gives a different matrix", bool(radd(A62, 0, 2, -2) != A62 * P62), True)
Gg = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"g{i + 1}{j + 1}"))
check("7.6 ex2 in general: row 3 of P A = row 3 of A - 2 (row 1 of A)",
      (P62 * Gg).row(2), Gg.row(2) - 2 * Gg.row(0))
check("7.6 ex2 in general: rows 1, 2 of P A are unchanged", ((P62 * Gg)[:2, :], Gg[:2, :]), (Gg[:2, :], Gg[:2, :]))
check("7.6 ex2 in general: column 1 of A P = column 1 of A - 2 (column 3 of A)",
      (Gg * P62).col(0), Gg.col(0) - 2 * Gg.col(2))
check("7.6 ex2 in general: columns 2, 3 of A P are unchanged", ((Gg * P62)[:, 1:], Gg[:, 1:]), (Gg[:, 1:], Gg[:, 1:]))

# ex3 (high, choice): P A P for P = eye(3) with rows 2, 3 swapped
P63 = M([1, 0, 0], [0, 0, 1], [0, 1, 0])
check("7.6 ex3 P = eye(3) after swapping rows 2 and 3", rswap(E3, 1, 2), P63)
check("7.6 ex3 P A (option B: only the rows are swapped)", P63 * A62, M([1, 2, 3], [7, 8, 9], [4, 5, 6]))
check("7.6 ex3 A P (option C: only the columns are swapped)", A62 * P63, M([1, 3, 2], [4, 6, 5], [7, 9, 8]))
check("7.6 ex3 P A P = [[1,3,2],[7,9,8],[4,6,5]] (option A, the answer)", P63 * A62 * P63, M([1, 3, 2], [7, 9, 8], [4, 6, 5]))
check("7.6 ex3 rows first then columns", (P63 * A62) * P63, P63 * A62 * P63)
check("7.6 ex3 columns first then rows (same result)", P63 * (A62 * P63), P63 * A62 * P63)
check("7.6 ex3 option D is A itself, which differs from P A P", (bool(P63 * A62 * P63 != A62), A62),
      (True, M([1, 2, 3], [4, 5, 6], [7, 8, 9])))
check("7.6 ex3 P P = E (swapping twice restores A), but P A P is not P P A", bool(P63 * P63 == E3 and P63 * A62 * P63 != A62), True)
check("7.6 ex3 P^-1 = P", P63.inv(), P63)

# variant: which matrix is equivalent to [[1,2],[2,4]]
Av6 = M([1, 2], [2, 4])
check("7.6 variant r(A) = 1", Av6.rank(), 1)
check("7.6 variant option B [[1,0],[0,0]]: same shape, rank 1", (M([1, 0], [0, 0]).shape, M([1, 0], [0, 0]).rank()), ((2, 2), 1))
check("7.6 variant option A E2: rank 2", E2.rank(), 2)
check("7.6 variant option C O: rank 0", sp.zeros(2).rank(), 0)
check("7.6 variant option D: shape 2x3 (not the same shape)", M([1, 0, 0], [0, 1, 0]).shape, (2, 3))
Pv, Qv = E_add(2, 1, 0, -2), E_add(2, 0, 1, -2)
check("7.6 variant P = eye(2) after r2 - 2 r1, Q = eye(2) after r1 - 2 r2", (Pv, Qv), (M([1, 0], [-2, 1]), M([1, -2], [0, 1])))
check("7.6 variant r2 - 2 r1 gives [[1,2],[0,0]]", Pv * Av6, M([1, 2], [0, 0]))
check("7.6 variant then c2 - 2 c1 gives [[1,0],[0,0]]", Pv * Av6 * Qv, M([1, 0], [0, 0]))
check("7.6 variant P A Q = [[1,0],[0,0]] = B, so A ~ B", bool(Pv * Av6 * Qv == M([1, 0], [0, 0])), True)

# ======================= 7.7 rank =======================
A71 = M([1, 2, 3], [2, 4, 6], [1, 1, 1])
A72 = M([1, 2, 3, 4], [1, -2, 4, 5], [1, 10, 1, 2])
# section: definition and properties
check("7.7 section: r(A^T) = r(A)", (A72.T.rank(), A72.rank()), (2, 2))
check("7.7 section: 0 <= r(A) <= min(m, n): a 2x4 matrix of rank 1", M([1, 2, 1, 2], [2, 4, 2, 4]).rank(), 1)
check("7.7 section: a 2x4 matrix of the largest possible rank 2", M([1, 0, 0, 0], [0, 1, 0, 0]).rank(), 2)
check("7.7 section: r(A) = n iff |A| != 0 (A52: det 1, rank 3)", (A52.det(), A52.rank()), (1, 3))
check("7.7 section: r(A) < n iff |A| = 0 (A71: det 0, rank 2)", (A71.det(), A71.rank()), (0, 2))
check("7.7 section: rank of the zero matrix is 0", sp.zeros(2, 3).rank(), 0)
check("7.7 section: r(E) = n", sp.eye(4).rank(), 4)
check("7.7 section: elementary row operations keep the rank of A72",
      [radd(A72, 0, 1, 5).rank(), rswap(A72, 0, 2).rank(), rscale(A72, 1, -3).rank()], [2, 2, 2])
check("7.7 section: elementary column operations keep the rank of A72",
      [cadd(A72, 0, 1, 5).rank(), cswap(A72, 0, 3).rank(), cscale(A72, 1, -3).rank()], [2, 2, 2])
check("7.7 section: rank of a row echelon matrix = number of non-zero rows",
      M([1, 2, 3, 4], [0, 0, 1, 2], [0, 0, 0, 0]).rank(), 2)
check("7.7 section: rank of a 4x4 matrix with non-zero det = 4", T4.rank(), 4)

# ex1 (low, fill-in): r([[1,2,3],[2,4,6],[1,1,1]]) = 2
check("7.7 ex1 r(A) = 2", A71.rank(), 2)
check("7.7 ex1 row 2 = 2 (row 1)", A71.row(1), 2 * A71.row(0))
K71 = radd(radd(A71, 1, 0, -2), 2, 0, -1)
check("7.7 ex1 after r2 - 2 r1, r3 - r1", K71, M([1, 2, 3], [0, 0, 0], [0, -1, -2]))
check("7.7 ex1 after moving the zero row down (row echelon form)", rswap(K71, 1, 2), M([1, 2, 3], [0, -1, -2], [0, 0, 0]))
check("7.7 ex1 the row echelon form has 2 non-zero rows",
      sum(1 for i in range(3) if rswap(K71, 1, 2).row(i) != sp.zeros(1, 3)), 2)
check("7.7 ex1 pitfall: the ORIGINAL matrix has 3 non-zero rows",
      sum(1 for i in range(3) if A71.row(i) != sp.zeros(1, 3)), 3)
check("7.7 ex1 by definition: a non-zero 2nd-order minor (rows 1,3; columns 1,2) = -1", A71.minor_submatrix(1, 2).det(), -1)
check("7.7 ex1 by definition: the only 3rd-order minor |A| = 0", A71.det(), 0)

# ex2 (medium, choice): r([[1,2,3,4],[1,-2,4,5],[1,10,1,2]]) = 2
check("7.7 ex2 r(A) = 2", A72.rank(), 2)
K72a = radd(radd(A72, 1, 0, -1), 2, 0, -1)
check("7.7 ex2 after r2 - r1, r3 - r1", K72a, M([1, 2, 3, 4], [0, -4, 1, 1], [0, 8, -2, -2]))
check("7.7 ex2 at that stage row 3 = -2 (row 2)", K72a.row(2), -2 * K72a.row(1))
K72 = radd(K72a, 2, 1, 2)
check("7.7 ex2 after r3 + 2 r2 (row echelon form)", K72, M([1, 2, 3, 4], [0, -4, 1, 1], [0, 0, 0, 0]))
check("7.7 ex2 pitfall: the intermediate matrix has 3 non-zero rows but is NOT a staircase",
      (sum(1 for i in range(3) if K72a.row(i) != sp.zeros(1, 4)), K72a[2, 1]), (3, 8))
check("7.7 ex2 pitfall: the leading entries of rows 2 and 3 are both in column 2",
      ([j for j in range(4) if K72a[1, j] != 0][0], [j for j in range(4) if K72a[2, j] != 0][0]), (1, 1))
check("7.7 ex2 a non-zero 2nd-order minor (rows 1,2; columns 1,2) = -4", A72.extract([0, 1], [0, 1]).det(), -4)
check("7.7 ex2 all 3rd-order minors are 0 (there are 4 of them)",
      [A72.extract([0, 1, 2], [c for c in range(4) if c != t]).det() for t in range(4)], [0, 0, 0, 0])
check("7.7 ex2 r(A) <= min(3, 4) = 3, so option D (4) is impossible", A72.rank() <= min(A72.shape), True)

# ex3 (high, choice): r([[1,a,1],[1,1,a],[a,1,1]]) = 2 iff a = -2
aa = sp.symbols("a")
A73 = M([1, aa, 1], [1, 1, aa], [aa, 1, 1])
check("7.7 ex3 |A| expanded = a^3 - 3a + 2", sp.expand(A73.det()), aa ** 3 - 3 * aa + 2)
check("7.7 ex3 |A| = (a-1)^2 (a+2)", sp.factor(A73.det()), (aa - 1) ** 2 * (aa + 2))
check("7.7 ex3 |A| by expanding along row 1: (1-a) - a(1-a^2) + (1-a) = a^3 - 3a + 2",
      sp.expand(1 * (1 - aa) - aa * (1 - aa ** 2) + 1 * (1 - aa)), aa ** 3 - 3 * aa + 2)
check("7.7 ex3 the three minors of row 1: (1-a), (1-a^2), (1-a)",
      (M([1, aa], [1, 1]).det(), M([1, aa], [aa, 1]).det(), M([1, 1], [aa, 1]).det()), (1 - aa, 1 - aa ** 2, 1 - aa))
check("7.7 ex3 |A| = 0 at a = 1 and at a = -2", (A73.subs(aa, 1).det(), A73.subs(aa, -2).det()), (0, 0))
check("7.7 ex3 |A| = 0 gives a = 1 or a = -2", sp.solve(A73.det(), aa), [-2, 1])
Am1, Am2 = A73.subs(aa, 1), A73.subs(aa, -2)
check("7.7 ex3 a = 1: the three rows are equal", (Am1, Am1.row(1), Am1.row(2)),
      (M([1, 1, 1], [1, 1, 1], [1, 1, 1]), sp.Matrix([[1, 1, 1]]), sp.Matrix([[1, 1, 1]])))
check("7.7 ex3 a = 1: r(A) = 1", Am1.rank(), 1)
check("7.7 ex3 a = -2: A = [[1,-2,1],[1,1,-2],[-2,1,1]]", Am2, M([1, -2, 1], [1, 1, -2], [-2, 1, 1]))
check("7.7 ex3 a = -2: after r2 - r1, r3 + 2 r1", radd(radd(Am2, 1, 0, -1), 2, 0, 2),
      M([1, -2, 1], [0, 3, -3], [0, -3, 3]))
check("7.7 ex3 a = -2: then r3 + r2 (row echelon form)", radd(radd(radd(Am2, 1, 0, -1), 2, 0, 2), 2, 1, 1),
      M([1, -2, 1], [0, 3, -3], [0, 0, 0]))
check("7.7 ex3 a = -2: r(A) = 2", Am2.rank(), 2)
check("7.7 ex3 for other values (a = 0, 2, -1, 3): r(A) = 3", [A73.subs(aa, v).rank() for v in (0, 2, -1, 3)], [3] * 4)
check("7.7 ex3 among a = -3..3 the rank is 2 only for a = -2",
      [v for v in range(-3, 4) if A73.subs(aa, v).rank() == 2], [-2])
check("7.7 ex3 pitfall (option C): a = 1 makes |A| = 0 but the rank is 1, not 2", (Am1.det(), Am1.rank()), (0, 1))

# variant: r([[1,1,1],[1,a,1],[1,1,a]])
A7v = M([1, 1, 1], [1, aa, 1], [1, 1, aa])
check("7.7 variant |A| = (a-1)^2", sp.factor(A7v.det()), (aa - 1) ** 2)
check("7.7 variant a = 1: rows 2 and 3 equal row 1, r = 1",
      (A7v.subs(aa, 1).row(1), A7v.subs(aa, 1).row(2), A7v.subs(aa, 1).rank()),
      (sp.Matrix([[1, 1, 1]]), sp.Matrix([[1, 1, 1]]), 1))
check("7.7 variant a != 1 (a = 0, 2, -1, 3): r = 3", [A7v.subs(aa, v).rank() for v in (0, 2, -1, 3)], [3] * 4)
check("7.7 variant the rank is never 2 (a = -5..5)", [v for v in range(-5, 6) if A7v.subs(aa, v).rank() == 2], [])

print(f"\nALL {len(results)} CHECKS PASSED")
