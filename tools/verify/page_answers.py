# -*- coding: utf-8 -*-
"""Page-level consistency check for chapters 1-3 (written by the lead author).

Run from the project root:  python tools/verify/page_answers.py
The SymPy scripts (chNN.py) verify the answers that were *designed*; this script
verifies that those very answers are what actually *landed in the pages*
(guards against transcription slips). Every entry is a distinctive substring of a
final answer that must appear verbatim in the given page, in order.
"""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

ROOT = "docs"

EXPECTED = {
    "ch01/01-function-domain.md": ["[1,3)", r"(-1,1)\cup(1,2]", r"[-\sqrt{3},-1]\cup[1,\sqrt{3}]", "**答案**：$1$"],
    "ch01/02-function-properties.md": ["故选 **B**", "故选 **C**", "故选 **D**", r"f(1)>f(-2)>f(3)"],
    "ch01/03-piecewise-limit-continuity.md": [r"所以 $a=1$", r"所以 $a=2$", r"$a=2$，$b=0$", r"$a=0$，$b=1$"],
    "ch01/04-two-important-limits.md": [r"=\frac{3}{2}$$", r"e^{3}$$", r"c=\ln 2", r"**答案**：$-1$"],
    "ch01/05-equivalent-infinitesimal.md": [r"=\frac{2}{3}$$", r"\dfrac{x^{2}}{2}}=1$$", r"=\frac{1}{2}$$", r"**答案**：$\dfrac{1}{2}$"],
    "ch01/06-infinitesimal-order.md": ["选 **A**", "选 **C**", "**3** 阶无穷小", "**答案**：$a=3$"],
    "ch01/07-limit-computation.md": [r"=2$$", r"=\frac{1}{6}$$", r"**答案**：$\dfrac{3}{2}$"],
    "ch01/08-discontinuity.md": ["选 **B**", "$x=1$ 是可去间断点（第一类）", "$x=2$ 是无穷间断点（第二类）",
                                 "$x=1$ 是跳跃间断点（第一类）", "$x=-1$ 是无穷间断点（第二类）", "第二类（无穷）间断点"],
    "ch01/09-zero-point-theorem.md": ["故选 **B**", r"-3<0", r"25>0", "存在 $\\xi\\in[0,1]$，使 $f(\\xi)=\\xi$"],
    "ch01/10-sequence-limit.md": ["故选 **C**", "故选 **C**", "故选 **A**", "**答案**：$1$"],

    "ch02/01-derivative-definition.md": [r"=4$$", "故选 **D**", r"=\frac{3}{2}$$", r"=1$$", "**答案**：$2$"],
    "ch02/02-differentiable-continuous.md": ["故选 **C**", "故选 **B**", "故选 **D**", "**答案**：B"],
    "ch02/03-tangent-normal-line.md": [r"即 $y=3x-2$", r"x+2y-3e=0", r"$y=2x-1$ 和 $y=-2x-1$", r"$y=3x-2$ 和 $3x-4y+1=0$"],
    "ch02/04-derivative-rules-higher-order.md": [r"2x\cos x-x^{2}\sin x", r"f''(0)=\dfrac{2-0}{1}=2",
                                                  r"\frac{(-1)^{n}\,n!}{2}\left[\frac{1}{(x-1)^{n+1}}-\frac{1}{(x+1)^{n+1}}\right]",
                                                  "**答案**：$1$"],
    "ch02/05-implicit-parametric.md": [r"y'=-\dfrac{x}{y}", r"-\dfrac{1}{e}", r"=\cot\frac{t}{2}$$",
                                       r"-\frac{1}{4\sin^{4}\dfrac{t}{2}}$$", r"y''=-\dfrac{1}{y^{3}}"],
    "ch02/06-differential.md": [r"\mathrm{d}y=(3x^{2}-2)\,\mathrm{d}x", r"\dfrac{4}{5}\,\mathrm{d}x",
                                r"\frac{e^{x+y}-y}{x-e^{x+y}}\,\mathrm{d}x$$", r"2x(1+x)e^{2x}\,\mathrm{d}x"],
    "ch02/07-lhopital.md": [r"\frac{1}{2(1+x)}=\frac{1}{2}", r"\frac{1}{3}$$", r"原式 $=0\times 1=0$", "**答案**：$0$"],
    "ch02/08-monotonicity-extremum.md": [r"所以单调减少区间是 $(-1,1)$", r"极大值为 $f(-1)=-1-3+9+5=10$",
                                         r"极小值为 $f(3)=-22$", r"有极小值 $f(0)=1$，没有极大值", r"**答案**：$\dfrac{1}{e}$"],
    "ch02/09-max-min-application.md": [r"最小值为 $-1$", r"最大值为 $20$", r"最小值为 $0$",
                                       r"$r=\sqrt[3]{\dfrac{V}{2\pi}}$、高 $h=2r$", r"最大面积为 $50\,\mathrm{m}^{2}$"],
    "ch02/10-concavity-inflection.md": [r"所以拐点为 $(0,0)$", r"(0,1)$ 和 $\left(\dfrac{2}{3},\dfrac{11}{27}\right)$",
                                        r"$a=-\dfrac{3}{2}$，$b=\dfrac{9}{2}$", r"e^{-\frac{1}{2}}"],
    "ch02/11-asymptotes.md": [r"铅直渐近线为 $x=1$", r"水平渐近线为 $y=0$", r"铅直线 $x=0$ 和水平线 $y=1$",
                              r"铅直渐近线为 $x=0$ 和 $x=1$", r"水平渐近线只有 $y=0$"],
    "ch02/12-curve-sketching.md": ["故选 **C**", "故选 **A**", r"y(1)=\dfrac{1}{2}", r"y(-1)=-\dfrac{1}{2}",
                                   r"\left(\sqrt{3},\dfrac{\sqrt{3}}{4}\right)", r"拐点 $(0,1)$"],
    "ch02/13-mean-value-theorem.md": [r"得 $\xi=1\in(0,2)$", r"$\xi f'(\xi)+f(\xi)=0$。证毕",
                                      r"$f'(\xi)=\lambda f(\xi)$。证毕", r"$F(x)=\dfrac{f(x)}{x}$"],
    "ch02/14-inequality-roots.md": [r"$x>\ln(1+x)$。证毕", r"$e^{x}>1+x$。证毕", r"有且仅有一个实根。证毕",
                                    r"$F'(x)=e^{x}-e>0$"],

    "ch03/01-indefinite-integral-concept.md": [r"x^{2}+e^{x}+C$$", r"$f'(x)=\dfrac{1}{x}$", "故选 **B**",
                                               r"$f(x)=\dfrac{x^{3}}{3}+\dfrac{5}{3}$"],
    "ch03/02-substitution-first.md": [r"\frac{(2x+1)^{11}}{22}+C", r"\frac{1}{3}\left(1+x^{2}\right)^{\frac{3}{2}}+C",
                                      r"\frac{1}{2}\arctan\frac{x+1}{2}+C", r"$2\arctan\sqrt{x}+C$"],
    "ch03/03-substitution-second.md": [r"2\sqrt{x}-2\ln\left(1+\sqrt{x}\right)+C",
                                       r"2\arcsin\frac{x}{2}+\frac{x}{2}\sqrt{4-x^{2}}+C",
                                       r"-\frac{\sqrt{1+x^{2}}}{x}+C", r"\ln\left|x+\sqrt{x^{2}-1}\right|+C"],
    "ch03/04-integration-by-parts.md": [r"(x-1)e^{x}+C", r"\frac{x^{2}}{2}\ln x-\frac{x^{2}}{4}+C",
                                        r"\frac{e^{x}(\sin x-\cos x)}{2}+C", r"\dfrac{x^{2}+1}{2}\arctan x-\dfrac{x}{2}+C"],
    "ch03/05-rational-irrational.md": [r"x-\arctan x+C", r"\frac{1}{2}\ln\left|\frac{x-1}{x+1}\right|+C",
                                       r"3\ln|x+2|-\ln|x+1|+C", r"\dfrac{3}{4}\ln|x-2|+\dfrac{1}{4}\ln|x+2|+C"],
    "ch03/06-definite-integral-properties.md": [r"所以积分为 $0$", r"=\frac{\pi}{2}$$", r"所以原式 $=0+1=1$", r"**答案**：$\pi$"],
    "ch03/07-variable-upper-limit.md": [r"F'(x)=e^{-x^{2}}$$", r"\frac{2x}{1+x^{6}}$$", r"=\frac{1}{6}$$", r"$2x\cos x^{4}-\cos x^{2}$"],
    "ch03/08-definite-integral-methods.md": [r"=e-\frac{2}{3}$$", r"=\pi+0=\pi", r"=\frac{16}{3}-2\ln 3", r"**答案**：$1$"],
    "ch03/09-improper-integral.md": [r"\left(1-\frac{1}{b}\right)=1", r"=1$$", r"=+\infty$$", r"**答案**：$\dfrac{\pi}{2}$"],
    "ch03/10-area.md": [r"\frac{1}{2}-\frac{1}{3}=\frac{1}{6}", r"(e-e)-(0-1)=1",
                        r"\frac{40}{3}-\left(-\frac{14}{3}\right)=18", r"$\dfrac{3}{2}-\ln 2$"],
    "ch03/11-volume-of-revolution.md": [r"\pi\int_{0}^{1}x\,\mathrm{d}x=\frac{\pi}{2}", r"\frac{2\pi}{15}",
                                        r"=\frac{\pi}{6}$$", r"**答案**：$\dfrac{\pi^{2}}{2}$"],
    "ch03/12-definite-integral-comprehensive.md": [r"=-\dfrac{1}{4}", r"即 $y=2x-1$", r"S=S_{1}+S_{2}=\dfrac{1}{12}",
                                                   r"S=\int_{0}^{1}\left(x-x^{2}\right)\mathrm{d}x=\frac{1}{6}",
                                                   r"\frac{2\pi}{15}", r"$2-e$"],

    "ch06/01-ode-concept.md": ["选 **C**", "选 **B**", r"$y''-2y'-3y=0$", r"**答案**：$y''-4y'+4y=0$"],
    "ch06/02-separable.md": [r"y=\ln\left(e^{x}+C\right)$$", r"取 $y=\sqrt{x^{2}+1}$",
                             r"\cos y=\frac{e^{x}+1}{4}$$", r"$y=\ln\dfrac{e^{2x}+1}{2}$"],
    "ch06/03-homogeneous.md": [r"\sin\frac{y}{x}=Cx$$", r"特解为 $y=xe^{2x}$",
                               r"\frac{y^{2}}{2x^{2}}=\ln\lvert x\rvert+2", r"\arctan\dfrac{y}{x}-\dfrac{1}{2}\ln\left(x^{2}+y^{2}\right)=C"],
    "ch06/04-first-order-linear.md": [r"y=\left(x+C\right)e^{-x}$$", r"特解为 $y=-x\cos x$",
                                      r"xy=\frac{y^{4}}{4}+C", r"$y=\dfrac{\sin x-1}{x^{2}-1}$"],
    "ch06/05-ode-applications.md": [r"所求曲线为 $y=e^{x^{2}}$", r"所求曲线为 $y=2x-x^{2}$",
                                    r"$f(x)=(x+1)e^{x}$", r"$T=20+60e^{-\frac{\ln 3}{10}t}$"],
    "ch06/06-second-order-homogeneous.md": [r"y=C_1e^{2x}+C_2e^{3x}$$", r"y=e^{-x}\left(C_1\cos 2x+C_2\sin 2x\right)$$",
                                            r"特解为 $y=(1-x)e^{2x}$", r"$y=\cos 2x+\sin 2x$"],
    "ch06/07-second-order-nonhomogeneous.md": [r"C_1e^{x}+C_2e^{-x}+\frac{1}{3}e^{2x}$$", r"C_1e^{3x}+C_2e^{-x}-x+\frac{1}{3}$$",
                                               r"C_1e^{2x}+C_2e^{3x}-\left(\frac{x^{2}}{2}+x\right)e^{2x}$$",
                                               r"$y=\left(C_1+C_2x+\dfrac{x^{2}}{2}\right)e^{2x}$"],

    "ch05/01-series-concept.md": ["故选 **C**", "所以该级数收敛，和为 $1$", "故选 **D**", r"**答案**：$\dfrac{1}{2}$"],
    "ch05/02-positive-series-tests.md": ["故选 **A**", "故选 **C**", r"$a$ 的取值范围是 $(0,1]$", r"$0<b<1$，即 $(0,1)$"],
    "ch05/03-alternating-series.md": ["故选 **D**", "由莱布尼茨审敛法，级数收敛。", "由莱布尼茨审敛法，级数收敛。", "**答案**：收敛。"],
    "ch05/04-absolute-conditional.md": ["故选 **B**", "所以是条件收敛", r"所以 $p$ 的取值范围是 $(0,1]$", "**答案**：绝对收敛。"],
    "ch05/05-power-series.md": [r"所以 $R=+\infty$", r"得 $[0,2)$", r"收敛域为 $[-2,2]$", r"**答案**：$[-2,2)$"],

    "ch04/01-multivariate-concept.md": ["选 **A**", "选 **A**", "选 **B**", "**答案**：B"],
    "ch04/02-partial-derivatives.md": [r"\frac{\partial z}{\partial x}=3x^{2}y^{2}-y", r"=-\frac{y}{x^{2}+y^{2}}", r"=3e$$",
                                       r"\dfrac{\partial u}{\partial z}=yx^{yz}\ln x"],
    "ch04/03-total-differential.md": [r"\mathrm{d}z=2xy^{3}\,\mathrm{d}x+3x^{2}y^{2}\,\mathrm{d}y", r"2e^{2}\left(\mathrm{d}x+\mathrm{d}y\right)$$",
                                      r"\frac{\mathrm{d}x}{1+x^{2}}+\frac{\mathrm{d}y}{1+y^{2}}$$"],
    "ch04/04-differentiable-continuous.md": ["故选 **B**", "连续，偏导数存在，但不可微", "故选 **C**", "**答案**：C"],
    "ch04/05-chain-rule.md": [r"e^{xy}\left[y\sin(x+y)+\cos(x+y)\right]$$", r"\frac{\partial z}{\partial y}=-2y f_{1}+x e^{xy}f_{2}$$",
                              r"f_{1}+xy f_{11}+(x+y)f_{12}+f_{22}$$", r"$\dfrac{\mathrm{d}z}{\mathrm{d}t}=e^{t}\cos t-e^{t}\sin t+\cos t$"],
    "ch04/06-implicit-function.md": [r"\frac{\partial z}{\partial y}=-\frac{2y}{2z-4}=\frac{y}{2-z}", r"y'\big|_{x=0}=\dfrac{1-0}{0+1}=1",
                                     r"-\frac{z\left(z^{2}-2z+2\right)}{x^{2}(z-1)^{3}}$$", r"=-\dfrac{xy}{z^{3}}$"],
    "ch04/07-unconditional-extremum.md": [r"极小值为 $z(1,-1)=-3$", r"函数有极大值 $z(0,0)=0$，没有极小值",
                                          r"极大值为 $z(-3,2)=31$，极小值为 $z(1,0)=-5$", r"极大值 $z(-1,-1)=4$，极小值 $z(1,1)=-4$"],
    "ch04/08-conditional-extremum.md": [r"取得极大值 $\dfrac{1}{4}$", r"此时用料 $S=3\sqrt[3]{4V^{2}}$", r"最大值为 $6$",
                                        r"最小值为 $-1$", r"极大值 $z(1,2)=5$，极小值 $z(-1,-2)=-5$"],
    "ch04/09-double-integral-concept.md": [r"2\le I\le8$$", r"\int_{0}^{1}\mathrm{d}x\int_{x^{2}}^{x}f(x,y)\,\mathrm{d}y$$",
                                           r"I=\int_{0}^{1}\mathrm{d}y\int_{\sqrt{y}}^{3-2y}f(x,y)\,\mathrm{d}x$$", r"$\int_{0}^{1}\mathrm{d}y\int_{e^{y}}^{e}f(x,y)\,\mathrm{d}x$"],
    "ch04/10-double-integral-cartesian.md": [r"\frac{3-8+6}{24}=\frac{1}{24}", r"原式 $=2\times\dfrac{2}{3}=\dfrac{4}{3}$",
                                             r"\frac{1}{2}\left(1-\frac{1}{e}\right)$$", r"**答案**：$\dfrac{11}{15}$"],
    "ch04/11-double-integral-polar.md": [r"=\pi\left(1-\dfrac{1}{e}\right)$", r"\frac{16}{3}\times\frac{2}{3}=\frac{32}{9}$$",
                                         r"(-3\pi)=-6\pi^{2}$", r"**答案**：$\dfrac{15\pi}{2}$"],

    "ch07/01-determinant-properties.md": ["选 **C**", r"\left(\dfrac{1}{4}\right)^{2}=\dfrac{1}{16}", "选 **B**", r"=\dfrac{1}{4}$"],
    "ch07/02-determinant-computation.md": [r"=8+1+0-6-0+2=5", r"根为 $x=1$（二重根）和 $x=-2$", r"所以 $D=-12$",
                                            r"**答案**：$D=9$"],
    "ch07/03-matrix-operations.md": [r"AB=\begin{pmatrix}4&2\\10&4\end{pmatrix}",
                                     r"A^{T}B^{T}=(BA)^{T}=\begin{pmatrix}1&0&1\\2&3&-1\\0&1&-1\end{pmatrix}",
                                     r"A^{n}=\begin{pmatrix}1&n\\0&1\end{pmatrix}",
                                     r"A^{n}=\begin{pmatrix}1&0&2n\\0&1&0\\0&0&1\end{pmatrix}"],
    "ch07/04-special-matrices.md": ["选 **C**", "选 **C**", "**答案**：C"],
    "ch07/05-inverse-matrix.md": [r"A^{-1}=\frac{1}{-1}\begin{pmatrix}5&-2\\-3&1\end{pmatrix}=\begin{pmatrix}-5&2\\3&-1\end{pmatrix}",
                                  r"A^{-1}=\begin{pmatrix}1&-1&0\\1&0&-1\\-1&1&1\end{pmatrix}",
                                  r"X=(A^{-1}C)B^{-1}=\begin{pmatrix}4&3\\1&1\\2&1\end{pmatrix}\begin{pmatrix}1&-1\\-1&2\end{pmatrix}=\begin{pmatrix}1&2\\0&1\\1&0\end{pmatrix}",
                                  r"X=\begin{pmatrix}0&1&0\\-1&2&0\\-1&3&-2\end{pmatrix}"],
    "ch07/06-elementary-operations.md": ["选 **A**", "选 **A**", "选 **A**", "**答案**：B"],
    "ch07/07-rank.md": [r"所以 $r(A)=2$", r"$r(A)=2$，选 **B**", r"所以 $a=-2$，选 **B**",
                        r"当 $a\ne1$ 时 $r(A)=3$；当 $a=1$ 时 $r(A)=1$"],

    "ch08/01-linear-combination.md": ["所以选 **C**", r"\beta=4\alpha_{1}-\alpha_{2}-\alpha_{3}$$",
                                      "(1) $a\\ne-1$；(2) $a=-1$ 且 $b\\ne-1$；(3) $a=b=-1$",
                                      "**答案**：(1) $\\lambda\\ne2$ 时表示式唯一"],
    "ch08/02-linear-dependence.md": ["选 **A**", "令 $\\det A=0$，得 $t=7$", "选 **C**", "**答案**：B。"],
    "ch08/03-maximal-independent-set.md": [r"$\alpha_{1},\alpha_{2}$ 是一个极大线性无关组，秩为 $2$",
                                           r"秩为 $2$。主元在第 1、2 列", r"\alpha_{3}=\alpha_{1}-\alpha_{2}$$",
                                           r"**答案**：秩为 $3$"],
    "ch08/04-solvability.md": ["选 **B**", r"有非零解 $\iff r(A)<3\iff\lambda=0$", r"临界值 $a=5$",
                               r"$\lambda=3$ 时无解；不存在有无穷多解的 $\lambda$"],
    "ch08/05-homogeneous-system.md": [r"基础解系含 $n-r=5-2=3$ 个解向量", r"x=k\begin{pmatrix}-1\\1\\1\end{pmatrix}$$",
                                      r"k_{2}\begin{pmatrix}-2\\1\\0\\1\end{pmatrix}$$", r"\xi_{2}=\begin{pmatrix}1\\-2\\0\\1\end{pmatrix}$$"],
    "ch08/06-nonhomogeneous-system.md": [r"x=\eta^{*}+k_{1}\xi_{1}+k_{2}\xi_{2}$",
                                         r"x=\begin{pmatrix}1\\2\\1\\0\end{pmatrix}+k\begin{pmatrix}1\\-1\\-1\\1\end{pmatrix}$$",
                                         r"x=\begin{pmatrix}0\\1\\0\end{pmatrix}+k\begin{pmatrix}0\\-1\\1\end{pmatrix}$$",
                                         r"x=\begin{pmatrix}1\\1\\0\end{pmatrix}+k\begin{pmatrix}-3\\1\\1\end{pmatrix}$$"],
}

missing = []
total = 0
for rel, snippets in EXPECTED.items():
    text = open(f"{ROOT}/{rel}", encoding="utf-8").read()
    pos = -1
    for snip in snippets:
        total += 1
        idx = text.find(snip, pos + 1)
        if idx < 0:
            missing.append(f"{rel}: not found (in order): {snip!r}")
        else:
            pos = idx

print(f"pages: {len(EXPECTED)} | answer snippets checked: {total} | missing: {len(missing)}")
for m in missing:
    print("  - " + m)
sys.exit(1 if missing else 0)
