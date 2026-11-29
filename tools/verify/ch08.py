# -*- coding: utf-8 -*-
"""Chapter 8 (vectors and linear systems) answer verification with SymPy.

Run:  python tools/verify/ch08.py
Every check corresponds to an example / variant / pitfall / formula claim in docs/ch08/*.md.
Layout of each page: 3 examples (difficulty low / medium / high) + 1 collapsible variant.

How answers are verified: vectors are column vectors; the matrix whose columns are the given
vectors is built with cols(). Linear dependence is verified by rank / determinant; every claimed
solution is substituted into the original system (A x = 0 or A x = b) and the residual must be
the zero vector; a basis of the null space is checked to consist of solutions, to be linearly
independent and to contain n - r vectors. For systems with parameters the claimed echelon rows
are recomputed with the symbolic parameter and the critical parameter values are then substituted
one by one. Only ASCII is printed (Windows console).
"""
import sympy as sp

lam, a, b, t = sp.symbols("lam a b t")   # parameters appearing in the problems
c1, c2, c3 = sp.symbols("c1 c2 c3")      # coefficients of a linear combination
k1, k2 = sp.symbols("k1 k2")             # arbitrary constants of a general solution
results = []


def check(label, got, want):
    """got/want: SymPy objects (their difference must simplify to 0), matrices (must be equal), or plain Python values."""
    if isinstance(got, (sp.sets.Set, bool)) or isinstance(want, (sp.sets.Set, bool)):
        same = got == want
    elif isinstance(got, sp.MatrixBase) or isinstance(want, sp.MatrixBase):
        diff = got - want
        same = diff.applyfunc(sp.simplify) == sp.zeros(diff.rows, diff.cols)
        got = got.applyfunc(sp.simplify)
    elif isinstance(got, sp.Basic) and isinstance(want, sp.Basic):
        same = sp.simplify(got - want) == 0
        got = sp.simplify(got)
    else:
        same = got == want
    assert same, f"{label}: got {got}, want {want}"
    results.append(label)
    print(f"[ok] {label} = {got}")


def vec(*entries):
    """Column vector."""
    return sp.Matrix(entries)


def cols(*vectors):
    """Matrix whose columns are the given vectors."""
    return sp.Matrix.hstack(*vectors)


def aug(A, rhs):
    """Augmented matrix (A  b)."""
    return sp.Matrix.hstack(A, rhs)


def unique_sol(A, rhs):
    """The unique solution of A x = rhs as a tuple (asserts that it is unique)."""
    sol = sp.linsolve((A, rhs))
    assert isinstance(sol, sp.FiniteSet) and len(sol) == 1, sol
    return tuple(sol.args[0])


def is_solution(A, x, rhs):
    """True iff A x = rhs."""
    return A * x == rhs


# ======================= 8.1 linear combination and linear representation =======================
s1, s2, s3 = sp.symbols("s1 s2 s3")
e1, e2, e3 = vec(1, 0, 0), vec(0, 1, 0), vec(0, 0, 1)
check("8.1 section: any 3-dim vector (s1, s2, s3) is s1 e1 + s2 e2 + s3 e3",
      s1 * e1 + s2 * e2 + s3 * e3, vec(s1, s2, s3))
p, q = vec(1, 2, 3), vec(4, 5, 6)
check("8.1 section: the zero vector is represented by ANY group: 0 p + 0 q = 0", 0 * p + 0 * q, vec(0, 0, 0))
m, n = sp.symbols("m n")
check("8.1 section: shortcut for alpha1 = (1,0,m), alpha2 = (0,1,n): third component of c1 alpha1 + c2 alpha2 is m c1 + n c2",
      (c1 * vec(1, 0, m) + c2 * vec(0, 1, n))[2], m * c1 + n * c2)
# criterion: beta is representable  <=>  r(A) = r(A, beta)  <=>  alpha1, alpha2, beta are dependent
u1, u2 = vec(1, 1, 0), vec(0, 1, 1)
w1, w2 = 3 * u1 + 2 * u2, vec(1, 0, 0)
check("8.1 section: beta = 3 u1 + 2 u2 is representable: r(u1, u2) = r(u1, u2, beta) = 2",
      (cols(u1, u2).rank(), cols(u1, u2, w1).rank()), (2, 2))
check("8.1 section: then u1, u2, beta are dependent (r = 2 < 3)", cols(u1, u2, w1).rank(), 2)
check("8.1 section: w2 = (1,0,0) is NOT representable: r(u1, u2) = 2 < r(u1, u2, w2) = 3",
      (cols(u1, u2).rank(), cols(u1, u2, w2).rank()), (2, 3))
check("8.1 section: w2 = (1,0,0) is NOT representable (the system has no solution)",
      sp.linsolve((cols(u1, u2), w2)), sp.EmptySet)
# equivalent vector groups
GI = cols(vec(1, 0, 0), vec(0, 1, 0), vec(1, 1, 0))
GII = cols(vec(2, 0, 0), vec(0, 3, 0))
check("8.1 section: (I) and (II) are equivalent: r(I) = r(II) = r(I, II) = 2",
      (GI.rank(), GII.rank(), cols(GI, GII).rank()), (2, 2, 2))
check("8.1 section: every vector of (II) is represented by (I)",
      [sp.linsolve((GI, GII[:, j])) != sp.EmptySet for j in range(2)], [True, True])
check("8.1 section: every vector of (I) is represented by (II)",
      [sp.linsolve((GII, GI[:, j])) != sp.EmptySet for j in range(3)], [True, True, True])
GIII = cols(vec(1, 0, 1), vec(0, 3, 0))
check("8.1 section: (I) and (III) are NOT equivalent: r(I, III) = 3 while r(I) = 2", cols(GI, GIII).rank(), 3)
check("8.1 section: (1,0,1) of (III) cannot be represented by (I)", sp.linsolve((GI, GIII[:, 0])), sp.EmptySet)
# the representation is unique  <=>  the vectors of the group are linearly independent
A82 = cols(vec(1, 1, 1), vec(1, 1, 0), vec(1, 0, 0))
beta82 = vec(2, 3, 4)
check("8.1 section: independent group (det = -1): the representation of beta is unique",
      (A82.det(), unique_sol(A82, beta82)), (-1, (4, -1, -1)))
A83 = cols(vec(1, 1, 0), vec(1, 0, 1), vec(0, 1, a))
check("8.1 section: dependent group (a = -1, alpha3 = alpha1 - alpha2): two different coefficient triples give the same vector",
      (A83.subs(a, -1) * vec(3, -1, 0), A83.subs(a, -1) * vec(2, 0, 1)), (vec(2, 3, -1), vec(2, 3, -1)))

# ex1 (low, choice): which statement is correct  ->  C
A81o = cols(vec(1, 0), vec(2, 0), vec(0, 1))
beta81 = vec(3, 1)
check("8.1 ex1 option A is false: beta = (3,1,..) = alpha1 + alpha2 + alpha3", A81o * vec(1, 1, 1), beta81)
check("8.1 ex1 option A is false: ... and also beta = 3 alpha1 + 0 alpha2 + alpha3 (not unique)", A81o * vec(3, 0, 1), beta81)
check("8.1 ex1 option A is false: the three vectors are dependent (r = 2 < 3)", A81o.rank(), 2)
check("8.1 ex1 option B is false: 0 (1,2) + 0 (3,4) = 0 (coefficients all zero)", 0 * vec(1, 2) + 0 * vec(3, 4), vec(0, 0))
check("8.1 ex1 option C is true: (2, -1, 5) = 2 e1 - e2 + 5 e3", 2 * e1 - 1 * e2 + 5 * e3, vec(2, -1, 5))
d1, d2, d3 = vec(1, 0, 0), vec(0, 1, 0), vec(1, 1, 1)
check("8.1 ex1 option D is false: beta = d3 cannot be represented by d1, d2",
      sp.linsolve((cols(d1, d2), d3)), sp.EmptySet)
check("8.1 ex1 option D is false: ... but beta = 0 d1 + 0 d2 + 1 d3", 0 * d1 + 0 * d2 + 1 * d3, d3)

# ex2 (medium, fill-in): beta = 4 alpha1 - alpha2 - alpha3
check("8.1 ex2 answer beta = 4 alpha1 - alpha2 - alpha3", A82 * vec(4, -1, -1), beta82)
check("8.1 ex2 back substitution: the third component of c1 alpha1 + c2 alpha2 + c3 alpha3 is c1",
      (A82 * vec(c1, c2, c3))[2], c1)
check("8.1 ex2 back substitution: the second component is c1 + c2, so c2 = 3 - 4 = -1",
      (A82 * vec(c1, c2, c3))[1], c1 + c2)
check("8.1 ex2 back substitution: the first component is c1 + c2 + c3, so c3 = 2 - 4 + 1 = -1",
      (A82 * vec(c1, c2, c3))[0], c1 + c2 + c3)
check("8.1 ex2 unique solution of the system", unique_sol(A82, beta82), (4, -1, -1))
check("8.1 ex2 the representation is unique: det = -1 != 0", A82.det(), -1)
# pitfall 2: attaching the coefficients to the vectors in the wrong order (-alpha1 - alpha2 + 4 alpha3)
check("8.1 ex2 pitfall: -alpha1 - alpha2 + 4 alpha3 = (2, -2, -1), not beta = (2, 3, 4)",
      A82 * vec(-1, -1, 4), vec(2, -2, -1))

# ex3 (high, computation): alpha1 = (1,1,0), alpha2 = (1,0,1), alpha3 = (0,1,a), beta = (2,3,b)
beta83 = vec(2, 3, b)
Ab83 = aug(A83, beta83)
row2 = Ab83[1, :] - Ab83[0, :]
check("8.1 ex3 step: r2 - r1 = (0, -1, 1, 1)", row2, sp.Matrix([[0, -1, 1, 1]]))
check("8.1 ex3 step: r3 + (r2 - r1) = (0, 0, a + 1, b + 1)", Ab83[2, :] + row2, sp.Matrix([[0, 0, a + 1, b + 1]]))
s = (b + 1) / (a + 1)
cu = vec(3 - s, s - 1, s)
check("8.1 ex3 case a != -1: unique representation, c3 = (b+1)/(a+1), c2 = c3 - 1, c1 = 3 - c3 (substituted back)",
      A83 * cu, beta83)
check("8.1 ex3 case a != -1: example a = 1, b = 5 -> beta = 0 alpha1 + 2 alpha2 + 3 alpha3",
      unique_sol(A83.subs(a, 1), beta83.subs(b, 5)), (0, 2, 3))
check("8.1 ex3 case a != -1: example a = 0, b = 0 -> (2, 0, 1)",
      unique_sol(A83.subs(a, 0), beta83.subs(b, 0)), (2, 0, 1))
check("8.1 ex3 case a = -1, b != -1 (b = 1): r(A) = 2 < r(A, beta) = 3 -> not representable",
      (A83.subs(a, -1).rank(), Ab83.subs({a: -1, b: 1}).rank(),
       sp.linsolve((A83.subs(a, -1), beta83.subs(b, 1)))), (2, 3, sp.EmptySet))
check("8.1 ex3 case a = b = -1: r(A) = r(A, beta) = 2 < 3 (number of vectors) -> infinitely many representations",
      (A83.subs(a, -1).rank(), Ab83.subs({a: -1, b: -1}).rank()), (2, 2))
cg = vec(3 - t, t - 1, t)
check("8.1 ex3 case a = b = -1: general representation (3-t) alpha1 + (t-1) alpha2 + t alpha3 (substituted back)",
      A83.subs(a, -1) * cg, beta83.subs(b, -1))
check("8.1 ex3 case a = b = -1: at a = -1 the vectors are dependent: alpha3 = alpha1 - alpha2",
      A83.subs(a, -1)[:, 0] - A83.subs(a, -1)[:, 1], A83.subs(a, -1)[:, 2])
# pitfall 3: dividing by a + 1 silently drops a = -1, where beta IS representable when b = -1
check("8.1 ex3 pitfall: at a = -1, b = -1 the system HAS solutions, so 'a = -1 -> cannot be represented' is wrong",
      sp.linsolve((A83.subs(a, -1), beta83.subs(b, -1))) != sp.EmptySet, True)
check("8.1 ex3 pitfall: at a = -1, b = 1 it is indeed not representable",
      sp.linsolve((A83.subs(a, -1), beta83.subs(b, 1))), sp.EmptySet)
# pitfall: a single representation is not the general one
check("8.1 ex3 pitfall: t = 0 gives 3 alpha1 - alpha2 = beta", A83.subs(a, -1) * vec(3, -1, 0), vec(2, 3, -1))
check("8.1 ex3 pitfall: t = 1 gives 2 alpha1 + alpha3 = beta (a second, different representation)",
      A83.subs(a, -1) * vec(2, 0, 1), vec(2, 3, -1))

# variant: alpha1 = (1,0,1), alpha2 = (0,1,1), alpha3 = (1,1,lam), beta = (3,4,7)
A8v = cols(vec(1, 0, 1), vec(0, 1, 1), vec(1, 1, lam))
beta8v = vec(3, 4, 7)
Ab8v = aug(A8v, beta8v)
r3 = Ab8v[2, :] - Ab8v[0, :]
check("8.1 variant step: r3 - r1 = (0, 1, lam - 1, 4)", r3, sp.Matrix([[0, 1, lam - 1, 4]]))
check("8.1 variant step: then minus r2 = (0, 0, lam - 2, 0)", r3 - Ab8v[1, :], sp.Matrix([[0, 0, lam - 2, 0]]))
check("8.1 variant lam != 2 (lam = 1): unique, beta = 3 alpha1 + 4 alpha2",
      unique_sol(A8v.subs(lam, 1), beta8v), (3, 4, 0))
check("8.1 variant lam = 3: unique (3, 4, 0)", unique_sol(A8v.subs(lam, 3), beta8v), (3, 4, 0))
check("8.1 variant lam = 2: r(A) = r(A, beta) = 2 < 3 -> infinitely many representations",
      (A8v.subs(lam, 2).rank(), Ab8v.subs(lam, 2).rank()), (2, 2))
check("8.1 variant lam = 2: general form (3-t) alpha1 + (4-t) alpha2 + t alpha3 (substituted back)",
      A8v.subs(lam, 2) * vec(3 - t, 4 - t, t), beta8v)
check("8.1 variant lam = 2: alpha3 = alpha1 + alpha2", A8v[:, 0] + A8v[:, 1], A8v.subs(lam, 2)[:, 2])
check("8.1 variant lam = 2: t = 1 gives a second representation 2 alpha1 + 3 alpha2 + alpha3 = beta",
      A8v.subs(lam, 2) * vec(2, 3, 1), beta8v)
check("8.1 variant lam = 2: ... different from 3 alpha1 + 4 alpha2 (coefficient of alpha3 is 1, not 0)",
      vec(3, 4, 0) != vec(2, 3, 1), True)

# ======================= 8.2 linear dependence / independence =======================
check("8.2 section: two vectors: (2, 4, -6) = 2 (1, 2, -3) -> dependent (r = 1 < 2)",
      cols(vec(1, 2, -3), vec(2, 4, -6)).rank(), 1)
check("8.2 section: two vectors: (1, 2, 3) and (1, 2, 4) are not proportional -> independent (r = 2)",
      cols(vec(1, 2, 3), vec(1, 2, 4)).rank(), 2)
check("8.2 section: a group containing the zero vector is dependent: r(0, (1,0,0), (0,1,0)) = 2 < 3",
      cols(vec(0, 0, 0), vec(1, 0, 0), vec(0, 1, 0)).rank(), 2)
check("8.2 section: ... because 1*0 + 0*(1,0,0) + 0*(0,1,0) = 0 with a non-zero coefficient",
      1 * vec(0, 0, 0) + 0 * vec(1, 0, 0) + 0 * vec(0, 1, 0), vec(0, 0, 0))
check("8.2 section: a dependent part makes the whole group dependent: (1,1,1), (2,2,2), (0,1,0) has r = 2 < 3",
      cols(vec(1, 1, 1), vec(2, 2, 2), vec(0, 1, 0)).rank(), 2)
check("8.2 section: an independent whole has independent parts: r(e1, e2) = 2", cols(e1, e2).rank(), 2)
check("8.2 section: more vectors than dimensions -> dependent: e1, e2, e3, (1,1,1) has r = 3 < 4",
      cols(e1, e2, e3, vec(1, 1, 1)).rank(), 3)
# section: s >= 2 vectors are dependent  <=>  one of them is a linear combination of the others
check("8.2 section: (2, 4, 6) = 2 (1, 2, 3): dependent, and one vector is represented by the others",
      (cols(vec(1, 2, 3), vec(2, 4, 6)).rank(), 2 * vec(1, 2, 3)), (1, vec(2, 4, 6)))
check("8.2 section: a single non-zero vector is independent (r = 1 = number of vectors)", cols(vec(1, 2, 3)).rank(), 1)
check("8.2 section: the zero vector alone is dependent (r = 0 < 1)", cols(vec(0, 0, 0)).rank(), 0)

# ex1 (low, choice): which pair is dependent  ->  A
pairs81 = {"A": (vec(1, -2, 3), vec(-2, 4, -6)), "B": (vec(1, 2, 1), vec(2, 4, 3)),
           "C": (vec(1, 2, 3), vec(3, 2, 1)), "D": (vec(1, 1, 0), vec(0, 1, 1))}
for nm, (vp, vq) in pairs81.items():
    check(f"8.2 ex1 option {nm}: rank of the pair", cols(vp, vq).rank(), 1 if nm == "A" else 2)
check("8.2 ex1 option A: alpha2 = -2 alpha1 (every pair of components is proportional)",
      -2 * pairs81["A"][0], pairs81["A"][1])
pb, qb = pairs81["B"]
# pitfall 1: in option B only the FIRST TWO components are proportional
check("8.2 ex1 pitfall (option B): 2 * (1, 2, 1) = (2, 4, 2), but alpha2 = (2, 4, 3)", 2 * pb, vec(2, 4, 2))
check("8.2 ex1 pitfall (option B): the third components give 3 / 1 = 3 while the first give 2 / 1 = 2",
      (qb[2] / pb[2], qb[0] / pb[0]), (3, 2))

# ex2 (medium, fill-in): alpha1 = (1,2,3), alpha2 = (2,3,4), alpha3 = (3,5,t) dependent  ->  t = 7
tt = sp.symbols("t")
A82d = cols(vec(1, 2, 3), vec(2, 3, 4), vec(3, 5, tt))
check("8.2 ex2 determinant of the matrix with columns alpha1, alpha2, alpha3 = 7 - t", sp.expand(A82d.det()), 7 - tt)
r2 = A82d[1, :] - 2 * A82d[0, :]
check("8.2 ex2 step: r2 - 2 r1 = (0, -1, -1)", r2, sp.Matrix([[0, -1, -1]]))
r3 = A82d[2, :] - 3 * A82d[0, :]
check("8.2 ex2 step: r3 - 3 r1 = (0, -2, t - 9)", r3, sp.Matrix([[0, -2, tt - 9]]))
check("8.2 ex2 step: r3 - 2 r2 = (0, 0, t - 7)", r3 - 2 * r2, sp.Matrix([[0, 0, tt - 7]]))
check("8.2 ex2 answer t = 7: rank = 2 < 3 -> dependent", A82d.subs(tt, 7).rank(), 2)
check("8.2 ex2 t = 7: alpha1 + alpha2 - alpha3 = 0", A82d.subs(tt, 7) * vec(1, 1, -1), vec(0, 0, 0))
check("8.2 ex2 t = 7: alpha3 = alpha1 + alpha2", vec(1, 2, 3) + vec(2, 3, 4), vec(3, 5, 7))
check("8.2 ex2 t != 7 (t = 0): det = 7 != 0, rank 3 -> independent",
      (A82d.subs(tt, 0).det(), A82d.subs(tt, 0).rank()), (7, 3))
check("8.2 ex2 t != 7 (t = 2): det = 5 != 0 -> independent", A82d.subs(tt, 2).det(), 5)
# pitfall 2: remembering the criterion the wrong way round, or dividing by t - 7 without discussion
check("8.2 ex2 pitfall: 'det != 0 -> dependent' would give t != 7; but for t = 0 the three vectors are independent",
      A82d.subs(tt, 0).rank(), 3)
check("8.2 ex2 pitfall: after dividing by t - 7 one loses t = 7, where the homogeneous system has the non-zero solution (-1,-1,1)",
      A82d.subs(tt, 7).nullspace(), [vec(-1, -1, 1)])
check("8.2 ex2 expansion along the first row: the three 2x2 minors are 3t - 20, 2t - 15 and 8 - 9 = -1",
      (sp.Matrix([[3, 5], [4, tt]]).det(), sp.Matrix([[2, 5], [3, tt]]).det(), sp.Matrix([[2, 3], [3, 4]]).det()),
      (3 * tt - 20, 2 * tt - 15, -1))
check("8.2 ex2 1*(3t - 20) - 2*(2t - 15) + 3*(8 - 9) = 7 - t",
      sp.expand(1 * (3 * tt - 20) - 2 * (2 * tt - 15) + 3 * (8 - 9)), 7 - tt)
check("8.2 ex2 arranging the vectors as ROWS gives the same determinant (det A = det A^T)",
      A82d.T.det(), A82d.det())

# ex3 (high, choice): alpha1, alpha2, alpha3 independent; which group is dependent  ->  C
al = [vec(1, 0, 0), vec(1, 1, 0), vec(1, 1, 1)]
check("8.2 ex3 the concrete alpha1, alpha2, alpha3 used for testing are independent", cols(*al).rank(), 3)


def betas(K):
    """The three vectors k1-column: beta_j = K[0,j] alpha1 + K[1,j] alpha2 + K[2,j] alpha3."""
    return cols(*[K[0, j] * al[0] + K[1, j] * al[1] + K[2, j] * al[2] for j in range(3)])


KA = sp.Matrix([[1, 0, 1], [1, 1, 0], [0, 1, 1]])      # alpha1+alpha2,  alpha2+alpha3,  alpha3+alpha1
KB = sp.Matrix([[1, 1, 1], [0, 1, 1], [0, 0, 1]])      # alpha1,  alpha1+alpha2,  alpha1+alpha2+alpha3
KC = sp.Matrix([[1, 0, -1], [-1, 1, 0], [0, -1, 1]])   # alpha1-alpha2,  alpha2-alpha3,  alpha3-alpha1
KD = sp.Matrix([[1, 0, 2], [2, 1, 0], [0, 2, 1]])      # alpha1+2alpha2,  alpha2+2alpha3,  alpha3+2alpha1
for nm, K in [("A", KA), ("B", KB), ("C", KC), ("D", KD)]:
    check(f"8.2 ex3 option {nm}: determinant of the coefficient matrix", K.det(), {"A": 2, "B": 1, "C": 0, "D": 9}[nm])
    check(f"8.2 ex3 option {nm}: rank of the three combinations", betas(K).rank(), 2 if nm == "C" else 3)
check("8.2 ex3 option A: system k1 + k3 = 0, k1 + k2 = 0, k2 + k3 = 0 (only the zero solution)",
      (KA * vec(c1, c2, c3), list(KA.nullspace())), (vec(c1 + c3, c1 + c2, c2 + c3), []))
check("8.2 ex3 option A: adding the three equations gives 2 (k1 + k2 + k3) = 0",
      KA[0, :] + KA[1, :] + KA[2, :], sp.Matrix([[2, 2, 2]]))
check("8.2 ex3 option B: system k1 + k2 + k3 = 0, k2 + k3 = 0, k3 = 0 (back substitution gives only the zero solution)",
      (KB * vec(c1, c2, c3), list(KB.nullspace())), (vec(c1 + c2 + c3, c2 + c3, c3), []))
check("8.2 ex3 option C: system k1 - k3 = 0, k2 - k1 = 0, k3 - k2 = 0",
      KC * vec(c1, c2, c3), vec(c1 - c3, c2 - c1, c3 - c2))
check("8.2 ex3 option C: k = (1, 1, 1) is a non-zero solution -> dependent", KC * vec(1, 1, 1), vec(0, 0, 0))
check("8.2 ex3 option C: (alpha1 - alpha2) + (alpha2 - alpha3) + (alpha3 - alpha1) = 0",
      betas(KC) * vec(1, 1, 1), vec(0, 0, 0))
check("8.2 ex3 option C: null space of the coefficient matrix is spanned by (1, 1, 1)", KC.nullspace(), [vec(1, 1, 1)])
check("8.2 ex3 option D: system k1 + 2 k3 = 0, 2 k1 + k2 = 0, 2 k2 + k3 = 0",
      KD * vec(c1, c2, c3), vec(c1 + 2 * c3, 2 * c1 + c2, 2 * c2 + c3))
check("8.2 ex3 option D: substituting k1 = -2 k3, k2 = 4 k3 into the third equation 2 k2 + k3 gives 9 k3 = 0",
      sp.expand(2 * (4 * c3) + c3), 9 * c3)
# pitfall 3: using only part of the equations
check("8.2 ex3 pitfall (option A): k = (1, -1, -1) satisfies the first two equations but NOT the third",
      KA * vec(1, -1, -1), vec(0, 0, -2))

# variant: alpha1, alpha2, alpha3 independent; which group is dependent  ->  B
VA = sp.Matrix([[1, 1, 1], [0, 1, 1], [0, 0, 1]])      # alpha1,  alpha1+alpha2,  alpha1+alpha2+alpha3
VB = sp.Matrix([[1, 0, -1], [1, 1, 0], [0, 1, 1]])     # alpha1+alpha2,  alpha2+alpha3,  alpha3-alpha1
VC = sp.Matrix([[1, 0, 2], [2, 1, 0], [0, 2, 1]])      # alpha1+2alpha2,  alpha2+2alpha3,  alpha3+2alpha1
VD = sp.Matrix([[1, 0, -1], [-1, 1, 0], [0, -2, 1]])   # alpha1-alpha2,  alpha2-2alpha3,  alpha3-alpha1
for nm, K, dt in [("A", VA, 1), ("B", VB, 0), ("C", VC, 9), ("D", VD, -1)]:
    check(f"8.2 variant option {nm}: determinant of the coefficient matrix", K.det(), dt)
    check(f"8.2 variant option {nm}: rank of the three combinations", betas(K).rank(), 2 if nm == "B" else 3)
check("8.2 variant option B: (alpha1+alpha2) - (alpha2+alpha3) + (alpha3-alpha1) = 0", betas(VB) * vec(1, -1, 1),
      vec(0, 0, 0))
check("8.2 variant option B: null space of the coefficient matrix is spanned by (1, -1, 1)", VB.nullspace(),
      [vec(1, -1, 1)])
check("8.2 variant option D: only the zero solution (empty null space)", VD.nullspace(), [])

# ======================= 8.3 maximal independent set and rank =======================
# section: rank of a matrix = rank of its row vectors = rank of its column vectors
M83 = cols(vec(1, 1, 0, 1), vec(0, 1, 1, 1), vec(1, 0, -1, 0), vec(1, 0, 1, 0))
check("8.3 section: r(A) = r(row vectors) = r(column vectors) = 3", (M83.rank(), M83.T.rank()), (3, 3))
R83 = M83.rref()[0]
check("8.3 section: row operations keep the relation among columns: alpha3 = alpha1 - alpha2 (original)",
      M83[:, 2] - (M83[:, 0] - M83[:, 1]), sp.zeros(4, 1))
check("8.3 section: row operations keep the relation among columns: column 3 = column 1 - column 2 (reduced)",
      R83[:, 2] - (R83[:, 0] - R83[:, 1]), sp.zeros(4, 1))
check("8.3 section: a vector group is independent  <=>  its rank = the number of vectors (alpha1, alpha2, alpha4)",
      M83[:, [0, 1, 3]].rank(), 3)
check("8.3 section: adding any other vector of the group to a maximal independent set makes it dependent: r(alpha1, alpha2, alpha4, alpha3) = 3 < 4",
      M83.rank(), 3)

# ex1 (low, fill-in): alpha1 = (1,1,1), alpha2 = (0,1,1), alpha3 = (1,2,2)  ->  rank 2
M81 = cols(vec(1, 1, 1), vec(0, 1, 1), vec(1, 2, 2))
check("8.3 ex1 rank of the group = 2", M81.rank(), 2)
check("8.3 ex1 alpha3 = alpha1 + alpha2", M81[:, 0] + M81[:, 1], M81[:, 2])
check("8.3 ex1 alpha1, alpha2 are independent (r = 2), so {alpha1, alpha2} is a maximal independent set",
      M81[:, :2].rank(), 2)
check("8.3 ex1 rref = [[1,0,1],[0,1,1],[0,0,0]], pivots in columns 1, 2", (M81.rref()[0], M81.rref()[1]),
      (sp.Matrix([[1, 0, 1], [0, 1, 1], [0, 0, 0]]), (0, 1)))
# pitfall 1: counting the rows of the original matrix / the number of vectors
check("8.3 ex1 pitfall: the original matrix has 3 non-zero rows but its determinant is 0, so the rank is NOT 3",
      (sum(1 for i in range(3) if M81[i, :] != sp.zeros(1, 3)), M81.det()), (3, 0))
check("8.3 ex1 pitfall: the number of vectors is 3, but 3 vectors of rank 2 are dependent", M81.rank() < 3, True)
check("8.3 ex1 step: r2 - r1 = (0, 1, 1)", M81[1, :] - M81[0, :], sp.Matrix([[0, 1, 1]]))
check("8.3 ex1 step: r3 - r1 = (0, 1, 1), the same row (rows 2 and 3 of the original matrix are equal)",
      (M81[2, :] - M81[0, :], M81[1, :] == M81[2, :]), (sp.Matrix([[0, 1, 1]]), True))
check("8.3 ex1 step: no further step is needed, the entry of row 1 in column 2 is already 0, so the reduced form is [[1,0,1],[0,1,1],[0,0,0]]",
      (M81[0, 1], M81.rref()[0]), (0, sp.Matrix([[1, 0, 1], [0, 1, 1], [0, 0, 0]])))

# ex2 (medium, computation): alpha1 = (1,1,1), alpha2 = (1,2,3), alpha3 = (2,3,4), alpha4 = (3,5,7)
M82 = cols(vec(1, 1, 1), vec(1, 2, 3), vec(2, 3, 4), vec(3, 5, 7))
r2 = M82[1, :] - M82[0, :]
check("8.3 ex2 step: r2 - r1 = (0, 1, 1, 2)", r2, sp.Matrix([[0, 1, 1, 2]]))
r3 = M82[2, :] - M82[0, :]
check("8.3 ex2 step: r3 - r1 = (0, 2, 2, 4)", r3, sp.Matrix([[0, 2, 2, 4]]))
check("8.3 ex2 step: r3 - 2 r2 = 0", r3 - 2 * r2, sp.zeros(1, 4))
check("8.3 ex2 step: r1 - r2 = (1, 0, 1, 1)", M82[0, :] - r2, sp.Matrix([[1, 0, 1, 1]]))
check("8.3 ex2 rref = [[1,0,1,1],[0,1,1,2],[0,0,0,0]] with pivots in columns 1, 2", (M82.rref()[0], M82.rref()[1]),
      (sp.Matrix([[1, 0, 1, 1], [0, 1, 1, 2], [0, 0, 0, 0]]), (0, 1)))
check("8.3 ex2 rank = 2", M82.rank(), 2)
check("8.3 ex2 maximal independent set {alpha1, alpha2}: rank 2", M82[:, :2].rank(), 2)
check("8.3 ex2 alpha3 = alpha1 + alpha2", M82[:, 0] + M82[:, 1], M82[:, 2])
check("8.3 ex2 alpha4 = alpha1 + 2 alpha2", M82[:, 0] + 2 * M82[:, 1], M82[:, 3])
# pitfall 2: putting the vectors as ROWS and quoting the reduced rows as a maximal independent set of the ORIGINAL group
T82 = sp.Matrix([[1, 1, 1], [1, 2, 3], [2, 3, 4], [3, 5, 7]])
Tred = T82.rref()[0]
check("8.3 ex2 pitfall: with the vectors as rows the reduced non-zero rows are (1,0,-1) and (0,1,2)",
      (Tred[0, :], Tred[1, :]), (sp.Matrix([[1, 0, -1]]), sp.Matrix([[0, 1, 2]])))
check("8.3 ex2 pitfall: neither (1,0,-1) nor (0,1,2) is one of the original vectors",
      [all(v != M82[:, j] for j in range(4)) for v in (vec(1, 0, -1), vec(0, 1, 2))], [True, True])
check("8.3 ex2 pitfall: they are combinations instead: (1,0,-1) = 2 alpha1 - alpha2 and (0,1,2) = alpha2 - alpha1",
      (2 * M82[:, 0] - M82[:, 1], M82[:, 1] - M82[:, 0]), (vec(1, 0, -1), vec(0, 1, 2)))
check("8.3 ex2 rank 2: any 3 of the 4 vectors are dependent (rank of every triple = 2 < 3)",
      [M82[:, c].rank() for c in ([0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3])], [2, 2, 2, 2])
check("8.3 ex2 a maximal independent set is not unique: {alpha1, alpha3} and {alpha2, alpha4} also have rank 2",
      (M82[:, [0, 2]].rank(), M82[:, [1, 3]].rank()), (2, 2))

# ex3 (high, computation): alpha1 = (1,1,0,1), alpha2 = (0,1,1,1), alpha3 = (1,0,-1,0), alpha4 = (1,0,1,0)
old_r2 = M83[1, :]
new_r2 = M83[1, :] - M83[0, :]
check("8.3 ex3 step 1: r2 - r1 = (0, 1, -1, -1)", new_r2, sp.Matrix([[0, 1, -1, -1]]))
check("8.3 ex3 step 1: r4 - (old) r2 = 0", M83[3, :] - old_r2, sp.zeros(1, 4))
check("8.3 ex3 step 2: r3 - (new) r2 = (0, 0, 0, 2)", M83[2, :] - new_r2, sp.Matrix([[0, 0, 0, 2]]))
E83 = sp.Matrix([[1, 0, 1, 1], [0, 1, -1, -1], [0, 0, 0, 1], [0, 0, 0, 0]])
check("8.3 ex3 echelon form after r3 / 2: pivots in columns 1, 2, 4", E83.rref()[1], (0, 1, 3))
check("8.3 ex3 rank = 3 (three non-zero rows)", E83.rank(), 3)
check("8.3 ex3 step 3: r1 - r3 = (1, 0, 1, 0)", E83[0, :] - E83[2, :], sp.Matrix([[1, 0, 1, 0]]))
check("8.3 ex3 step 3: r2 + r3 = (0, 1, -1, 0)", E83[1, :] + E83[2, :], sp.Matrix([[0, 1, -1, 0]]))
check("8.3 ex3 rref = [[1,0,1,0],[0,1,-1,0],[0,0,0,1],[0,0,0,0]]",
      R83, sp.Matrix([[1, 0, 1, 0], [0, 1, -1, 0], [0, 0, 0, 1], [0, 0, 0, 0]]))
check("8.3 ex3 maximal independent set {alpha1, alpha2, alpha4}: rank 3", M83[:, [0, 1, 3]].rank(), 3)
check("8.3 ex3 a maximal independent set is not unique: {alpha1, alpha3, alpha4} also has rank 3",
      M83[:, [0, 2, 3]].rank(), 3)
check("8.3 ex3 alpha3 = alpha1 - alpha2 (read from column 3 of the rref)", M83[:, 0] - M83[:, 1], M83[:, 2])
# pitfall 3: the first three vectors are NOT a maximal independent set
check("8.3 ex3 pitfall: alpha1, alpha2, alpha3 are dependent (r = 2 < 3), so the first three vectors do not form a maximal independent set",
      M83[:, :3].rank(), 2)
check("8.3 ex3 pitfall: and alpha4 cannot be represented by alpha1, alpha2 (r(A) = 2 < r = 3)",
      (M83[:, :2].rank(), M83[:, [0, 1, 3]].rank(), sp.linsolve((M83[:, :2], M83[:, 3]))), (2, 3, sp.EmptySet))

# variant: alpha1 = (1,0,1,1), alpha2 = (1,1,0,1), alpha3 = (2,1,1,2), alpha4 = (1,1,1,2)
M8v = cols(vec(1, 0, 1, 1), vec(1, 1, 0, 1), vec(2, 1, 1, 2), vec(1, 1, 1, 2))
r3 = M8v[2, :] - M8v[0, :]
check("8.3 variant step 1: r3 - r1 = (0, -1, -1, 0)", r3, sp.Matrix([[0, -1, -1, 0]]))
r4 = M8v[3, :] - M8v[0, :]
check("8.3 variant step 1: r4 - r1 = (0, 0, 0, 1)", r4, sp.Matrix([[0, 0, 0, 1]]))
check("8.3 variant step 2: r3 + r2 = (0, 0, 0, 1), the same as r4, so r3 - r4 = 0",
      r3 + M8v[1, :] - r4, sp.zeros(1, 4))
E8v = sp.Matrix([[1, 1, 2, 1], [0, 1, 1, 1], [0, 0, 0, 1], [0, 0, 0, 0]])
check("8.3 variant echelon form: pivots in columns 1, 2, 4", E8v.rref()[1], (0, 1, 3))
check("8.3 variant rank = 3 (three non-zero rows)", M8v.rank(), 3)
check("8.3 variant step 3: r2 - r3 = (0, 1, 1, 0)", E8v[1, :] - E8v[2, :], sp.Matrix([[0, 1, 1, 0]]))
check("8.3 variant step 3: r1 - r3 = (1, 1, 2, 0)", E8v[0, :] - E8v[2, :], sp.Matrix([[1, 1, 2, 0]]))
check("8.3 variant step 3: r1 - (new) r2 = (1, 0, 1, 0)", (E8v[0, :] - E8v[2, :]) - (E8v[1, :] - E8v[2, :]),
      sp.Matrix([[1, 0, 1, 0]]))
check("8.3 variant rref = [[1,0,1,0],[0,1,1,0],[0,0,0,1],[0,0,0,0]]",
      M8v.rref()[0], sp.Matrix([[1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]]))
check("8.3 variant maximal independent set {alpha1, alpha2, alpha4}: rank 3", M8v[:, [0, 1, 3]].rank(), 3)
check("8.3 variant alpha3 = alpha1 + alpha2 (read from column 3 of the rref)", M8v[:, 0] + M8v[:, 1], M8v[:, 2])
check("8.3 variant alpha4 cannot be represented by alpha1, alpha2, so alpha4 must belong to the maximal independent set",
      sp.linsolve((M8v[:, :2], M8v[:, 3])), sp.EmptySet)

# ======================= 8.4 solvability (with parameters) =======================
# section: homogeneous system A x = 0
Amn = sp.Matrix([[1, 0, 1], [0, 1, 1]])          # 2 x 3, r = 2 < n = 3
check("8.4 section: m < n (2 equations, 3 unknowns): r(A) <= 2 < 3, so A x = 0 has non-zero solutions",
      (Amn.rank(), Amn.nullspace()), (2, [vec(-1, -1, 1)]))
An = sp.Matrix([[1, 0], [0, 1], [1, 1]])          # 3 x 2, r = 2 = n
check("8.4 section: r(A) = n: A x = 0 has only the zero solution", An.nullspace(), [])
check("8.4 section: r(A) = m (full row rank) does NOT imply 'only the zero solution': A = [[1,0,1],[0,1,1]] has r = m = 2 but a non-zero solution",
      (Amn.rank(), Amn.rows, Amn.nullspace()), (2, 2, [vec(-1, -1, 1)]))
Alow = sp.Matrix([[1, 1], [2, 2], [3, 3]])        # 3 x 2, m > n but r = 1 < n
check("8.4 section: m > n does not guarantee 'only the zero solution' either: [[1,1],[2,2],[3,3]] has r = 1 < 2",
      (Alow.rank(), Alow.nullspace()), (1, [vec(-1, 1)]))
bb1, bb2 = sp.symbols("bb1 bb2")
check("8.4 section: r(A) = m implies A x = b is solvable for EVERY b: x = (b1, b2, 0)",
      Amn * vec(bb1, bb2, 0), vec(bb1, bb2))
# non-homogeneous system A x = b: the three cases are verified with the numbers of ex3 (see below)

# ex1 (low, choice): A is m x n; A x = 0 has only the zero solution  <=>  r(A) = n  ->  B
check("8.4 ex1 option B: r(A) = n is exactly the condition for 'only the zero solution' (r = 2 = n -> empty null space)",
      An.nullspace(), [])
check("8.4 ex1 option A is wrong: r(A) = m with A = [[1,0,1],[0,1,1]] (r = m = 2), still a non-zero solution",
      (Amn.rank(), Amn.rows, Amn.nullspace()), (2, 2, [vec(-1, -1, 1)]))
check("8.4 ex1 option C is wrong: m < n forces non-zero solutions (see above: 2 x 3 example)",
      (Amn.rows, Amn.cols, Amn.nullspace()), (2, 3, [vec(-1, -1, 1)]))
check("8.4 ex1 option D is wrong: m > n does not force 'only the zero solution' (see above: 3 x 2 example with r = 1)",
      (Alow.rows, Alow.cols, Alow.rank(), Alow.nullspace()), (3, 2, 1, [vec(-1, 1)]))
check("8.4 ex1 pitfall: A is m x n, the number of unknowns is n (the number of columns), not m (the number of rows)",
      (Amn.cols, Amn.rows), (3, 2))

# ex2 (medium, fill-in): x1 + x2 + 2 x3 = 0, x1 + 2 x2 + x3 = 0, x1 + 3 x2 + lam x3 = 0  ->  lam = 0
A82h = sp.Matrix([[1, 1, 2], [1, 2, 1], [1, 3, lam]])
check("8.4 ex2 determinant of the coefficient matrix = lam", sp.expand(A82h.det()), lam)
r2 = A82h[1, :] - A82h[0, :]
check("8.4 ex2 step: r2 - r1 = (0, 1, -1)", r2, sp.Matrix([[0, 1, -1]]))
r3 = A82h[2, :] - A82h[0, :]
check("8.4 ex2 step: r3 - r1 = (0, 2, lam - 2)", r3, sp.Matrix([[0, 2, lam - 2]]))
check("8.4 ex2 step: r3 - 2 r2 = (0, 0, lam)", r3 - 2 * r2, sp.Matrix([[0, 0, lam]]))
check("8.4 ex2 answer lam = 0: rank 2 < 3 -> non-zero solutions, basis (-3, 1, 1)",
      (A82h.subs(lam, 0).rank(), A82h.subs(lam, 0).nullspace()), (2, [vec(-3, 1, 1)]))
check("8.4 ex2 lam = 0: x1 + x2 + 2 x3 = 0 etc. is satisfied by (-3, 1, 1)", A82h.subs(lam, 0) * vec(-3, 1, 1),
      vec(0, 0, 0))
check("8.4 ex2 lam != 0 (lam = 1): det = 1 != 0, rank 3 -> only the zero solution",
      (A82h.subs(lam, 1).det(), A82h.subs(lam, 1).rank(), A82h.subs(lam, 1).nullspace()), (1, 3, []))
check("8.4 ex2 lam != 0 (lam = 4): only the zero solution", A82h.subs(lam, 4).nullspace(), [])
# pitfall 2: remembering the criterion the wrong way round
check("8.4 ex2 pitfall: 'det != 0 -> non-zero solutions' would give lam != 0; but for lam = 1 there is only the zero solution",
      A82h.subs(lam, 1).nullspace(), [])

# ex3 (high, comprehensive): x1 + x2 + x3 = 1, x1 + 2 x2 + 3 x3 = 2, x1 + 3 x2 + a x3 = b
A83s = sp.Matrix([[1, 1, 1], [1, 2, 3], [1, 3, a]])
Ab83s = aug(A83s, vec(1, 2, b))
r2 = Ab83s[1, :] - Ab83s[0, :]
check("8.4 ex3 step: r2 - r1 = (0, 1, 2, 1)", r2, sp.Matrix([[0, 1, 2, 1]]))
r3 = Ab83s[2, :] - Ab83s[0, :]
check("8.4 ex3 step: r3 - r1 = (0, 2, a - 1, b - 1)", r3, sp.Matrix([[0, 2, a - 1, b - 1]]))
check("8.4 ex3 step: r3 - 2 r2 = (0, 0, a - 5, b - 3)", r3 - 2 * r2, sp.Matrix([[0, 0, a - 5, b - 3]]))
check("8.4 ex3 case a != 5 (a = 6, b = 4): r(A) = r(A, b) = 3 = n -> unique solution",
      (A83s.subs(a, 6).rank(), Ab83s.subs({a: 6, b: 4}).rank(), unique_sol(A83s.subs(a, 6), vec(1, 2, 4))),
      (3, 3, (1, -1, 1)))
check("8.4 ex3 case a != 5 (a = 0, b = 0): unique solution", unique_sol(A83s.subs(a, 0), vec(1, 2, 0)),
      (sp.Rational(3, 5), sp.Rational(-1, 5), sp.Rational(3, 5)))
check("8.4 ex3 case a = 5, b != 3 (b = 1): r(A) = 2 < r(A, b) = 3 -> no solution",
      (A83s.subs(a, 5).rank(), Ab83s.subs({a: 5, b: 1}).rank(), sp.linsolve((A83s.subs(a, 5), vec(1, 2, 1)))),
      (2, 3, sp.EmptySet))
check("8.4 ex3 case a = 5, b = 3: r(A) = r(A, b) = 2 < 3 -> infinitely many solutions",
      (A83s.subs(a, 5).rank(), Ab83s.subs({a: 5, b: 3}).rank()), (2, 2))
xg = vec(t, 1 - 2 * t, t)
check("8.4 ex3 case a = 5, b = 3: the solutions are x = (t, 1 - 2t, t) (substituted back)",
      A83s.subs(a, 5) * xg, vec(1, 2, 3))
# pitfall 3: 'consistent' is mistaken for 'unique'
check("8.4 ex3 pitfall: at a = 5, b = 3 both (0, 1, 0) and (1, -1, 1) are solutions, so the solution is not unique",
      (is_solution(A83s.subs(a, 5), vec(0, 1, 0), vec(1, 2, 3)),
       is_solution(A83s.subs(a, 5), vec(1, -1, 1), vec(1, 2, 3))), (True, True))
# pitfall: dividing by a - 5 silently drops a = 5
check("8.4 ex3 pitfall: at a = 5, b = 3 the system IS solvable, so 'a = 5 -> no solution' is wrong",
      sp.linsolve((A83s.subs(a, 5), vec(1, 2, 3))) != sp.EmptySet, True)

# variant: x1 + 2 x2 + x3 = 1, 2 x1 + 3 x2 + x3 = 2, x1 + 4 x2 + lam x3 = lam
A8v = sp.Matrix([[1, 2, 1], [2, 3, 1], [1, 4, lam]])
Ab8v = aug(A8v, vec(1, 2, lam))
r2 = Ab8v[1, :] - 2 * Ab8v[0, :]
check("8.4 variant step: r2 - 2 r1 = (0, -1, -1, 0)", r2, sp.Matrix([[0, -1, -1, 0]]))
r3 = Ab8v[2, :] - Ab8v[0, :]
check("8.4 variant step: r3 - r1 = (0, 2, lam - 1, lam - 1)", r3, sp.Matrix([[0, 2, lam - 1, lam - 1]]))
check("8.4 variant step: r3 + 2 r2 = (0, 0, lam - 3, lam - 1)", r3 + 2 * r2, sp.Matrix([[0, 0, lam - 3, lam - 1]]))
check("8.4 variant lam != 3 (lam = 1): unique solution (1, 0, 0)", unique_sol(A8v.subs(lam, 1), vec(1, 2, 1)), (1, 0, 0))
check("8.4 variant lam != 3 (lam = 5): unique solution (3, -2, 2)", unique_sol(A8v.subs(lam, 5), vec(1, 2, 5)), (3, -2, 2))
check("8.4 variant lam != 3 (lam = 0): unique solution (4/3, -1/3, 1/3)", unique_sol(A8v.subs(lam, 0), vec(1, 2, 0)),
      (sp.Rational(4, 3), sp.Rational(-1, 3), sp.Rational(1, 3)))
check("8.4 variant lam = 3: r(A) = 2 < r(A, b) = 3 -> no solution",
      (A8v.subs(lam, 3).rank(), Ab8v.subs(lam, 3).rank(), sp.linsolve((A8v.subs(lam, 3), vec(1, 2, 3)))),
      (2, 3, sp.EmptySet))
check("8.4 variant lam = 3: the last equation reads 0 = 2",
      (r3 + 2 * r2).subs(lam, 3), sp.Matrix([[0, 0, 0, 2]]))
check("8.4 variant: infinitely many solutions never occur: for lam != 3 the rank of A is 3, for lam = 3 the system has no solution",
      ([A8v.subs(lam, v).rank() for v in (0, 1, 2, 4, 5)], A8v.subs(lam, 3).rank()), ([3, 3, 3, 3, 3], 2))

# ======================= 8.5 homogeneous system: basis of the null space =======================
# section: properties of solutions, verified with the vectors of ex3
A85 = sp.Matrix([[1, 1, 0, 1], [2, 1, -1, 3], [1, 2, 1, 0]])
xi1, xi2 = vec(1, -1, 1, 0), vec(-2, 1, 0, 1)
check("8.5 section: if xi1, xi2 are solutions then k1 xi1 + k2 xi2 is a solution", A85 * (k1 * xi1 + k2 * xi2),
      sp.zeros(3, 1))
check("8.5 section: a basis is not unique: xi1 and xi1 + xi2 are also two independent solutions",
      (A85 * (xi1 + xi2), cols(xi1, xi1 + xi2).rank()), (sp.zeros(3, 1), 2))
Afull = sp.Matrix([[1, 1, 2], [1, 2, 1], [1, 3, 4]])
check("8.5 section: r(A) = n: only the zero solution, no basis of the null space", Afull.nullspace(), [])

# ex1 (low, fill-in): A is 3 x 5 with r(A) = 2  ->  n - r = 3 solution vectors
A51 = sp.Matrix([[1, 2, 0, 1, 0], [0, 1, 0, 0, 1], [1, 1, 0, 1, -1]])
check("8.5 ex1 example of a 3 x 5 matrix with rank 2", (A51.rows, A51.cols, A51.rank()), (3, 5, 2))
check("8.5 ex1 its basis of the null space contains 5 - 2 = 3 vectors", len(A51.nullspace()), 3)
check("8.5 ex1 n - r = 5 - 2 = 3", 5 - 2, 3)
check("8.5 ex1 pitfall: using the number of equations instead of the number of unknowns gives 5 - 3 = 2 (wrong)",
      5 - 3, 2)
check("8.5 ex1 pitfall: 2 is wrong, the null space really has dimension 3", len(A51.nullspace()) != 2, True)
check("8.5 section: with m equations and n unknowns the number of basis vectors n - r is at least n - m (3 x 5 example: 3 >= 2)",
      len(A51.nullspace()) >= A51.cols - A51.rows, True)

# ex2 (medium, fill-in): x1 + 2 x2 - x3 = 0, 2 x1 + x2 + x3 = 0, x1 - x2 + 2 x3 = 0  ->  xi = (-1, 1, 1)
A82h0 = sp.Matrix([[1, 2, -1], [2, 1, 1], [1, -1, 2]])
r2 = A82h0[1, :] - 2 * A82h0[0, :]
check("8.5 ex2 step: r2 - 2 r1 = (0, -3, 3)", r2, sp.Matrix([[0, -3, 3]]))
r3 = A82h0[2, :] - A82h0[0, :]
check("8.5 ex2 step: r3 - r1 = (0, -3, 3)", r3, sp.Matrix([[0, -3, 3]]))
check("8.5 ex2 step: r3 - r2 = 0", r3 - r2, sp.zeros(1, 3))
check("8.5 ex2 step: r2 / (-3) = (0, 1, -1)", r2 / (-3), sp.Matrix([[0, 1, -1]]))
check("8.5 ex2 step: r1 - 2 r2 = (1, 0, 1)", A82h0[0, :] - 2 * (r2 / (-3)), sp.Matrix([[1, 0, 1]]))
check("8.5 ex2 rref = [[1,0,1],[0,1,-1],[0,0,0]]", A82h0.rref()[0], sp.Matrix([[1, 0, 1], [0, 1, -1], [0, 0, 0]]))
check("8.5 ex2 rank = 2, basis contains 3 - 2 = 1 vector", (A82h0.rank(), len(A82h0.nullspace())), (2, 1))
xi = vec(-1, 1, 1)
check("8.5 ex2 answer xi = (-1, 1, 1) is a solution", A82h0 * xi, vec(0, 0, 0))
check("8.5 ex2 x = k xi is the general solution", A82h0 * (sp.Symbol("k") * xi), vec(0, 0, 0))
# pitfall 2: sign error when moving the free unknown to the other side
check("8.5 ex2 pitfall: (1, 1, 1) is NOT a solution (the left side equals (2, 4, 2))", A82h0 * vec(1, 1, 1), vec(2, 4, 2))
check("8.5 ex2 pitfall: x = xi alone is not the general solution: 2 xi = (-2, 2, 2) is also a solution",
      (2 * xi, A82h0 * (2 * xi)), (vec(-2, 2, 2), vec(0, 0, 0)))
check("8.5 ex2 the opposite vector (1, -1, -1) is an equally correct basis vector", A82h0 * vec(1, -1, -1),
      vec(0, 0, 0))

# ex3 (high, comprehensive): x1 + x2 + x4 = 0, 2 x1 + x2 - x3 + 3 x4 = 0, x1 + 2 x2 + x3 = 0
r2 = A85[1, :] - 2 * A85[0, :]
check("8.5 ex3 step: r2 - 2 r1 = (0, -1, -1, 1)", r2, sp.Matrix([[0, -1, -1, 1]]))
r3 = A85[2, :] - A85[0, :]
check("8.5 ex3 step: r3 - r1 = (0, 1, 1, -1)", r3, sp.Matrix([[0, 1, 1, -1]]))
check("8.5 ex3 step: r3 + r2 = 0", r3 + r2, sp.zeros(1, 4))
check("8.5 ex3 step: r1 - (-(r2 - 2 r1)) = (1, 0, -1, 2)", A85[0, :] - (-r2), sp.Matrix([[1, 0, -1, 2]]))
check("8.5 ex3 rref = [[1,0,-1,2],[0,1,1,-1],[0,0,0,0]]", A85.rref()[0],
      sp.Matrix([[1, 0, -1, 2], [0, 1, 1, -1], [0, 0, 0, 0]]))
check("8.5 ex3 rank = 2, basis contains 4 - 2 = 2 vectors", (A85.rank(), len(A85.nullspace())), (2, 2))
check("8.5 ex3 answer xi1 = (1, -1, 1, 0) and xi2 = (-2, 1, 0, 1) are solutions",
      (A85 * xi1, A85 * xi2), (sp.zeros(3, 1), sp.zeros(3, 1)))
check("8.5 ex3 xi1, xi2 are linearly independent", cols(xi1, xi2).rank(), 2)
check("8.5 ex3 they span the whole null space: rank([xi1 xi2 | sympy basis]) = 2",
      sp.Matrix.hstack(cols(xi1, xi2), sp.Matrix.hstack(*A85.nullspace())).rank(), 2)
check("8.5 ex3 general solution x = k1 xi1 + k2 xi2", A85 * (k1 * xi1 + k2 * xi2), sp.zeros(3, 1))
check("8.5 ex3 taking (x3, x4) = (1, 0) gives xi1 = (1, -1, 1, 0)", (1 - 2 * 0, -1 + 0), (1, -1))
check("8.5 ex3 taking (x3, x4) = (0, 1) gives xi2 = (-2, 1, 0, 1)", (0 - 2 * 1, -0 + 1), (-2, 1))
# pitfall 3: the two free unknowns must not be chosen proportionally
w1, w2 = vec(-1, 0, 1, 1), vec(-2, 0, 2, 2)
check("8.5 ex3 pitfall: (x3, x4) = (1, 1) and (2, 2) give (-1, 0, 1, 1) and (-2, 0, 2, 2) = 2 (-1, 0, 1, 1) (dependent)",
      (2 * w1, cols(w1, w2).rank()), (w2, 1))
check("8.5 ex3 pitfall: both are solutions, but together they are NOT a basis", (A85 * w1, A85 * w2),
      (sp.zeros(3, 1), sp.zeros(3, 1)))

# variant: x1 + x2 + x3 + x4 = 0, 2 x1 + 3 x2 + x3 + 4 x4 = 0, 3 x1 + 4 x2 + 2 x3 + 5 x4 = 0
A8v = sp.Matrix([[1, 1, 1, 1], [2, 3, 1, 4], [3, 4, 2, 5]])
r2 = A8v[1, :] - 2 * A8v[0, :]
check("8.5 variant step: r2 - 2 r1 = (0, 1, -1, 2)", r2, sp.Matrix([[0, 1, -1, 2]]))
r3 = A8v[2, :] - 3 * A8v[0, :]
check("8.5 variant step: r3 - 3 r1 = (0, 1, -1, 2)", r3, sp.Matrix([[0, 1, -1, 2]]))
check("8.5 variant step: r3 - r2 = 0", r3 - r2, sp.zeros(1, 4))
check("8.5 variant step: r1 - r2 = (1, 0, 2, -1)", A8v[0, :] - r2, sp.Matrix([[1, 0, 2, -1]]))
check("8.5 variant rref = [[1,0,2,-1],[0,1,-1,2],[0,0,0,0]]", A8v.rref()[0],
      sp.Matrix([[1, 0, 2, -1], [0, 1, -1, 2], [0, 0, 0, 0]]))
eta1, eta2 = vec(-2, 1, 1, 0), vec(1, -2, 0, 1)
check("8.5 variant rank = 2, basis contains 4 - 2 = 2 vectors", (A8v.rank(), len(A8v.nullspace())), (2, 2))
check("8.5 variant answer xi1 = (-2, 1, 1, 0) and xi2 = (1, -2, 0, 1) are solutions",
      (A8v * eta1, A8v * eta2), (sp.zeros(3, 1), sp.zeros(3, 1)))
check("8.5 variant xi1, xi2 are linearly independent", cols(eta1, eta2).rank(), 2)
check("8.5 variant they span the whole null space",
      sp.Matrix.hstack(cols(eta1, eta2), sp.Matrix.hstack(*A8v.nullspace())).rank(), 2)
check("8.5 variant general solution x = k1 xi1 + k2 xi2", A8v * (k1 * eta1 + k2 * eta2), sp.zeros(3, 1))

# ======================= 8.6 non-homogeneous system: general solution =======================
# section: structure of solutions, verified with the numbers of ex2
A86 = sp.Matrix([[1, 1, 1, 1], [1, 2, -1, 0], [2, 1, 2, 1]])
b86 = vec(4, 4, 6)
eta = vec(1, 2, 1, 0)
xi86 = vec(1, -1, -1, 1)
check("8.6 section: A eta* = b (particular solution)", A86 * eta, b86)
check("8.6 section: A xi = 0 (solution of the homogeneous system)", A86 * xi86, sp.zeros(3, 1))
eta2 = eta + xi86
check("8.6 section: difference of two solutions of A x = b solves A x = 0", A86 * (eta2 - eta), sp.zeros(3, 1))
check("8.6 section: particular solution + homogeneous solution solves A x = b", A86 * (eta + sp.Symbol("k") * xi86), b86)
check("8.6 section: number of arbitrary constants = n - r(A) = 4 - 3 = 1", (A86.cols - A86.rank()), 1)
check("8.6 section: r(A) = r(A, b) < n here", (A86.rank(), aug(A86, b86).rank(), A86.cols), (3, 3, 4))

# ex1 (low, fill-in): eta* particular, xi1, xi2 basis of A x = 0  ->  x = eta* + k1 xi1 + k2 xi2
A61 = A85
eta0 = vec(1, 0, 0, 0)
b61 = A61 * eta0
check("8.6 ex1 concrete instance: A is 3 x 4 with rank 2, b = A eta*", (A61.rank(), b61), (2, vec(1, 2, 1)))
check("8.6 ex1 answer x = eta* + k1 xi1 + k2 xi2 solves A x = b for all k1, k2",
      A61 * (eta0 + k1 * xi1 + k2 * xi2), b61)
check("8.6 ex1 pitfall: x = k1 xi1 + k2 xi2 (particular solution forgotten) gives 0, not b",
      A61 * (k1 * xi1 + k2 * xi2), sp.zeros(3, 1))
check("8.6 ex1 pitfall: b = (1, 2, 1) is not the zero vector", b61 != sp.zeros(3, 1), True)
check("8.6 ex1 pitfall: x = eta* + k xi1 with ONE constant misses the solution eta* + xi2",
      (A61 * (eta0 + xi2), cols(xi1, xi2).rank()), (b61, 2))
check("8.6 ex1 pitfall: eta* + xi2 is not of the form eta* + k xi1 (xi2 is not a multiple of xi1)",
      sp.linsolve((cols(xi1), xi2)), sp.EmptySet)

# ex2 (medium, computation): x1 + x2 + x3 + x4 = 4, x1 + 2 x2 - x3 = 4, 2 x1 + x2 + 2 x3 + x4 = 6
Ab86 = aug(A86, b86)
r2 = Ab86[1, :] - Ab86[0, :]
check("8.6 ex2 step: r2 - r1 = (0, 1, -2, -1, 0)", r2, sp.Matrix([[0, 1, -2, -1, 0]]))
r3 = Ab86[2, :] - 2 * Ab86[0, :]
check("8.6 ex2 step: r3 - 2 r1 = (0, -1, 0, -1, -2)", r3, sp.Matrix([[0, -1, 0, -1, -2]]))
r3 = r3 + r2
check("8.6 ex2 step: r3 + r2 = (0, 0, -2, -2, -2)", r3, sp.Matrix([[0, 0, -2, -2, -2]]))
r3 = r3 / (-2)
check("8.6 ex2 step: r3 / (-2) = (0, 0, 1, 1, 1)", r3, sp.Matrix([[0, 0, 1, 1, 1]]))
r2 = r2 + 2 * r3
check("8.6 ex2 step: r2 + 2 r3 = (0, 1, 0, 1, 2)", r2, sp.Matrix([[0, 1, 0, 1, 2]]))
r1 = Ab86[0, :] - r3
check("8.6 ex2 step: r1 - r3 = (1, 1, 0, 0, 3)", r1, sp.Matrix([[1, 1, 0, 0, 3]]))
r1 = r1 - r2
check("8.6 ex2 step: r1 - r2 = (1, 0, 0, -1, 1)", r1, sp.Matrix([[1, 0, 0, -1, 1]]))
check("8.6 ex2 rref = [[1,0,0,-1,1],[0,1,0,1,2],[0,0,1,1,1]]", Ab86.rref()[0],
      sp.Matrix([[1, 0, 0, -1, 1], [0, 1, 0, 1, 2], [0, 0, 1, 1, 1]]))
check("8.6 ex2 ranks: r(A) = r(A, b) = 3 < 4", (A86.rank(), Ab86.rank(), A86.cols), (3, 3, 4))
check("8.6 ex2 answer eta* = (1, 2, 1, 0) is a particular solution", A86 * eta, b86)
check("8.6 ex2 answer xi = (1, -1, -1, 1) solves A x = 0", A86 * xi86, sp.zeros(3, 1))
check("8.6 ex2 general solution x = (1,2,1,0) + k (1,-1,-1,1) (substituted back)",
      A86 * (eta + sp.Symbol("k") * xi86), b86)
check("8.6 ex2 x1 = 1 + x4, x2 = 2 - x4, x3 = 1 - x4 read from the rref: x4 = k gives the same vectors",
      (1 + 1, 2 - 1, 1 - 1, 1), (2, 1, 0, 1))
check("8.6 ex2 x = eta* + xi = (2, 1, 0, 1) is another solution", A86 * (eta + xi86), b86)
# pitfall 2: sign error in the back substitution (x2 = 2 x3 + x4 written as x2 = 2 + x4)
xiw = vec(-1, 1, -1, 1)
check("8.6 ex2 pitfall: the wrong xi = (-1, 1, -1, 1) gives A xi = (0, 2, -2), not 0", A86 * xiw, vec(0, 2, -2))
check("8.6 ex2 pitfall: put into the SECOND equation x1 + 2 x2 - x3 the wrong xi gives -1 + 2 + 1 = 2, not 0",
      (A86 * xiw)[1], 2)
check("8.6 ex2 pitfall: the sign rule is x2 = 2 x3 + x4 with x3 = 1 - x4, i.e. x2 = 2 - x4",
      sp.expand(2 * (1 - sp.Symbol("x")) + sp.Symbol("x")), 2 - sp.Symbol("x"))

# ex3 (high, comprehensive): x1 + x2 + x3 = 1, x1 + 2 x2 + lam x3 = 2, x1 + 4 x2 + lam^2 x3 = lam + 2
A83n = sp.Matrix([[1, 1, 1], [1, 2, lam], [1, 4, lam**2]])
Ab83n = aug(A83n, vec(1, 2, lam + 2))
check("8.6 ex3 determinant of A = (lam - 1)(lam - 2)", sp.factor(A83n.det()), (lam - 1) * (lam - 2))
r2 = Ab83n[1, :] - Ab83n[0, :]
check("8.6 ex3 step: r2 - r1 = (0, 1, lam - 1, 1)", r2, sp.Matrix([[0, 1, lam - 1, 1]]))
r3 = Ab83n[2, :] - Ab83n[0, :]
check("8.6 ex3 step: r3 - r1 = (0, 3, lam^2 - 1, lam + 1)", r3, sp.Matrix([[0, 3, lam**2 - 1, lam + 1]]))
last = r3 - 3 * r2
check("8.6 ex3 step: r3 - 3 r2 = (0, 0, lam^2 - 3 lam + 2, lam - 2)", last, sp.Matrix([[0, 0, lam**2 - 3 * lam + 2, lam - 2]]))
check("8.6 ex3 step: lam^2 - 3 lam + 2 = (lam - 1)(lam - 2)", sp.expand((lam - 1) * (lam - 2)), lam**2 - 3 * lam + 2)
check("8.6 ex3 case lam = 1: last row (0, 0, 0, -1) -> 0 = -1, no solution",
      (last.subs(lam, 1), A83n.subs(lam, 1).rank(), Ab83n.subs(lam, 1).rank(),
       sp.linsolve((A83n.subs(lam, 1), vec(1, 2, 3)))), (sp.Matrix([[0, 0, 0, -1]]), 2, 3, sp.EmptySet))
check("8.6 ex3 case lam = 2: last row (0, 0, 0, 0) -> infinitely many solutions",
      (last.subs(lam, 2), A83n.subs(lam, 2).rank(), Ab83n.subs(lam, 2).rank()), (sp.zeros(1, 4), 2, 2))
xu = vec((lam - 2) / (lam - 1), 0, 1 / (lam - 1))
check("8.6 ex3 case lam not in {1, 2}: unique solution ((lam-2)/(lam-1), 0, 1/(lam-1)) (substituted back)",
      A83n * xu, vec(1, 2, lam + 2))
check("8.6 ex3 case lam not in {1, 2}: example lam = 3 -> (1/2, 0, 1/2)", unique_sol(A83n.subs(lam, 3), vec(1, 2, 5)),
      (sp.Rational(1, 2), 0, sp.Rational(1, 2)))
check("8.6 ex3 case lam not in {1, 2}: example lam = 0 -> (2, 0, -1)", unique_sol(A83n.subs(lam, 0), vec(1, 2, 2)),
      (2, 0, -1))
check("8.6 ex3 case lam = 2: rref of (A b) = [[1,0,0,0],[0,1,1,1],[0,0,0,0]]", Ab83n.subs(lam, 2).rref()[0],
      sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 1], [0, 0, 0, 0]]))
eta3 = vec(0, 1, 0)
xi3 = vec(0, -1, 1)
check("8.6 ex3 case lam = 2: eta* = (0, 1, 0) is a particular solution", A83n.subs(lam, 2) * eta3, vec(1, 2, 4))
check("8.6 ex3 case lam = 2: xi = (0, -1, 1) solves A x = 0", A83n.subs(lam, 2) * xi3, sp.zeros(3, 1))
check("8.6 ex3 case lam = 2: general solution x = (0,1,0) + k (0,-1,1) (substituted back)",
      A83n.subs(lam, 2) * (eta3 + sp.Symbol("k") * xi3), vec(1, 2, 4))
check("8.6 ex3 case lam = 2: r3 - r1 = (0, 3, 3, 3) = 3 (r2 - r1), i.e. the third row gives no new equation",
      (Ab83n.subs(lam, 2)[2, :] - Ab83n.subs(lam, 2)[0, :]) - 3 * (Ab83n.subs(lam, 2)[1, :] - Ab83n.subs(lam, 2)[0, :]),
      sp.zeros(1, 4))
# pitfall 3: cancelling lam - 2 on both sides silently drops lam = 2
check("8.6 ex3 pitfall: after cancelling lam - 2 one discusses only (lam - 1) x3 = 1 and loses lam = 2, where the system has infinitely many solutions",
      (sp.linsolve((A83n.subs(lam, 2), vec(1, 2, 4))) != sp.EmptySet, A83n.subs(lam, 2).rank()), (True, 2))
check("8.6 ex3 pitfall: two different solutions at lam = 2: (0, 1, 0) and (0, 0, 1)", (
    is_solution(A83n.subs(lam, 2), vec(0, 1, 0), vec(1, 2, 4)), is_solution(A83n.subs(lam, 2), vec(0, 0, 1), vec(1, 2, 4))),
    (True, True))

# variant: x1 + x2 + 2 x3 = 2, x1 + 2 x2 + x3 = 3, x1 + 3 x2 + lam x3 = 4
A8v = sp.Matrix([[1, 1, 2], [1, 2, 1], [1, 3, lam]])
Ab8v = aug(A8v, vec(2, 3, 4))
r2 = Ab8v[1, :] - Ab8v[0, :]
check("8.6 variant step: r2 - r1 = (0, 1, -1, 1)", r2, sp.Matrix([[0, 1, -1, 1]]))
r3 = Ab8v[2, :] - Ab8v[0, :]
check("8.6 variant step: r3 - r1 = (0, 2, lam - 2, 2)", r3, sp.Matrix([[0, 2, lam - 2, 2]]))
last = r3 - 2 * r2
check("8.6 variant step: r3 - 2 r2 = (0, 0, lam, 0)", last, sp.Matrix([[0, 0, lam, 0]]))
check("8.6 variant lam != 0 (lam = 1): unique solution (1, 1, 0)", unique_sol(A8v.subs(lam, 1), vec(2, 3, 4)), (1, 1, 0))
check("8.6 variant lam != 0 (lam = 2): unique solution (1, 1, 0)", unique_sol(A8v.subs(lam, 2), vec(2, 3, 4)), (1, 1, 0))
check("8.6 variant lam != 0 (lam = -1): unique solution (1, 1, 0)", unique_sol(A8v.subs(lam, -1), vec(2, 3, 4)), (1, 1, 0))
check("8.6 variant lam = 0: r(A) = r(A, b) = 2 < 3 -> infinitely many solutions",
      (A8v.subs(lam, 0).rank(), Ab8v.subs(lam, 0).rank()), (2, 2))
check("8.6 variant lam = 0: rref of (A b) = [[1,0,3,1],[0,1,-1,1],[0,0,0,0]]", Ab8v.subs(lam, 0).rref()[0],
      sp.Matrix([[1, 0, 3, 1], [0, 1, -1, 1], [0, 0, 0, 0]]))
etav, xiv = vec(1, 1, 0), vec(-3, 1, 1)
check("8.6 variant lam = 0: eta* = (1, 1, 0) is a particular solution", A8v.subs(lam, 0) * etav, vec(2, 3, 4))
check("8.6 variant lam = 0: xi = (-3, 1, 1) solves A x = 0", A8v.subs(lam, 0) * xiv, sp.zeros(3, 1))
check("8.6 variant lam = 0: general solution x = (1,1,0) + k (-3, 1, 1) (substituted back)",
      A8v.subs(lam, 0) * (etav + sp.Symbol("k") * xiv), vec(2, 3, 4))
check("8.6 variant: the system is solvable for EVERY lam (no 'no solution' case): rank of (A b) = rank of A",
      (Ab8v.subs(lam, 0).rank(), [aug(A8v.subs(lam, v), vec(2, 3, 4)).rank() - A8v.subs(lam, v).rank() for v in (-2, -1, 1, 2, 5)]),
      (2, [0, 0, 0, 0, 0]))
check("8.6 variant pitfall: dividing by lam without discussion loses lam = 0, where there are infinitely many solutions",
      (A8v.subs(lam, 0) * xiv, cols(etav, etav + xiv).rank()), (sp.zeros(3, 1), 2))

print(f"\nALL {len(results)} CHECKS PASSED")
