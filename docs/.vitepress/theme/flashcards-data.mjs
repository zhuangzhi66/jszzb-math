// 公式自测卡片数据：被 /review 页面（Flashcards.vue）使用。
// front = 提问（考生先想），back = 结论（与对应题型页“核心公式”模块一致），
// tag = 考点标签（用于按标签筛选），link = 对应题型页（点“看详解”跳转）。
// link 是不带站点子路径（base）的站内路径，Flashcards.vue 渲染时统一用 withBase() 补上。
// 内容来源：docs/chNN/ 各页“二、核心公式与前置定理”模块，均经 SymPy 验算。
export const flashcards = [
  // ---------- 第 1 章 函数、极限与连续 ----------
  { ch: 1, front: '两个重要极限是什么？', back: '$\\lim\\limits_{x\\to 0}\\dfrac{\\sin x}{x}=1$；$\\lim\\limits_{x\\to\\infty}\\left(1+\\dfrac{1}{x}\\right)^{x}=e$，$\\lim\\limits_{x\\to 0}(1+x)^{\\frac{1}{x}}=e$', tag: '重要极限', link: '/ch01/04-two-important-limits.html' },
  { ch: 1, front: '$1^{\\infty}$ 型极限的速算口诀？', back: '底数减 $1$ 乘以指数：若 $\\alpha\\to 0$、$\\beta\\to\\infty$ 且 $\\alpha\\beta\\to A$，则 $\\lim[1+\\alpha]^{\\beta}=e^{A}$', tag: '重要极限', link: '/ch01/04-two-important-limits.html' },
  { ch: 1, front: '当 $x\\to 0$ 时，$\\sin x$、$\\tan x$、$\\arcsin x$、$\\arctan x$ 各等价于什么？', back: '都等价于 $x$：$x\\sim\\sin x\\sim\\tan x\\sim\\arcsin x\\sim\\arctan x$', tag: '等价无穷小', link: '/ch01/05-equivalent-infinitesimal.html' },
  { ch: 1, front: '当 $x\\to 0$ 时，$1-\\cos x$ 等价于什么？', back: '$1-\\cos x\\sim\\dfrac{x^{2}}{2}$', tag: '等价无穷小', link: '/ch01/05-equivalent-infinitesimal.html' },
  { ch: 1, front: '当 $x\\to 0$ 时，$e^{x}-1$ 与 $\\ln(1+x)$ 各等价于什么？', back: '$e^{x}-1\\sim x$；$\\ln(1+x)\\sim x$', tag: '等价无穷小', link: '/ch01/05-equivalent-infinitesimal.html' },
  { ch: 1, front: '$\\lim\\limits_{x\\to\\infty}\\dfrac{\\sin x}{x}=?$', back: '$0$（有界函数乘无穷小）。注意与 $x\\to 0$ 的第一重要极限区分，不要答成 $1$', tag: '极限计算', link: '/ch01/04-two-important-limits.html' },
  { ch: 1, front: '间断点分哪几类？判定条件是什么？', back: '第一类：左右极限都存在——相等为可去，不相等为跳跃；第二类：左右极限至少一个不存在（趋于无穷为无穷间断点）', tag: '间断点', link: '/ch01/08-discontinuity.html' },
  { ch: 1, front: '零点定理的条件和结论？', back: '$f$ 在 $[a,b]$ 连续且 $f(a)\\cdot f(b)<0$ $\\Rightarrow$ 存在 $\\xi\\in(a,b)$ 使 $f(\\xi)=0$', tag: '连续性', link: '/ch01/09-zero-point-theorem.html' },

  // ---------- 第 2 章 一元函数微分学 ----------
  { ch: 2, front: '$(\\sin x)\'$、$(\\cos x)\'$、$(\\tan x)\'$ 分别是什么？', back: '$(\\sin x)\'=\\cos x$；$(\\cos x)\'=-\\sin x$；$(\\tan x)\'=\\sec^{2}x$', tag: '求导公式', link: '/ch02/04-derivative-rules-higher-order.html' },
  { ch: 2, front: '$(\\arcsin x)\'$ 与 $(\\arctan x)\'$ 分别是什么？', back: '$(\\arcsin x)\'=\\dfrac{1}{\\sqrt{1-x^{2}}}$；$(\\arctan x)\'=\\dfrac{1}{1+x^{2}}$', tag: '求导公式', link: '/ch02/04-derivative-rules-higher-order.html' },
  { ch: 2, front: '$(a^{x})\'$ 与 $(\\log_a x)\'$ 分别是什么？', back: '$(a^{x})\'=a^{x}\\ln a$；$(\\log_a x)\'=\\dfrac{1}{x\\ln a}$', tag: '求导公式', link: '/ch02/04-derivative-rules-higher-order.html' },
  { ch: 2, front: '参数方程 $\\begin{cases}x=\\varphi(t)\\\\ y=\\psi(t)\\end{cases}$ 的 $\\dfrac{dy}{dx}=?$', back: '$\\dfrac{dy}{dx}=\\dfrac{\\psi\'(t)}{\\varphi\'(t)}$；二阶：$\\dfrac{d^{2}y}{dx^{2}}=\\dfrac{\\frac{d}{dt}\\left(\\frac{dy}{dx}\\right)}{\\frac{dx}{dt}}$（不是 $\\frac{\\psi\'\'(t)}{\\varphi\'\'(t)}$）', tag: '参数方程', link: '/ch02/05-implicit-parametric.html' },
  { ch: 2, front: '$\\left(\\dfrac{u}{v}\\right)\'=?$', back: '$\\dfrac{u\'v-uv\'}{v^{2}}$（分子顺序：分子先导减分母后导）', tag: '求导法则', link: '/ch02/04-derivative-rules-higher-order.html' },
  { ch: 2, front: '微分的定义式？', back: '$\\mathrm{d}y=f\'(x)\\,\\mathrm{d}x$（答案必须带 $\\mathrm{d}x$）', tag: '微分', link: '/ch02/06-differential.html' },
  { ch: 2, front: '凹凸性与拐点分别看几阶导数？', back: '凹凸性看 $f\'\'$ 的符号（$>0$ 凹、$<0$ 凸）；拐点是 $f\'\'$ 变号的点，要写成坐标 $(x_0,f(x_0))$', tag: '凹凸性', link: '/ch02/10-concavity-inflection.html' },
  { ch: 2, front: '罗尔定理的三个条件与结论？', back: '闭区间连续、开区间可导、$f(a)=f(b)$ $\\Rightarrow$ 存在 $\\xi\\in(a,b)$ 使 $f\'(\\xi)=0$', tag: '中值定理', link: '/ch02/13-mean-value-theorem.html' },
  { ch: 2, front: '拉格朗日中值定理的结论？', back: '$f(b)-f(a)=f\'(\\xi)(b-a)$，$\\xi\\in(a,b)$', tag: '中值定理', link: '/ch02/13-mean-value-theorem.html' },
  { ch: 2, front: '水平渐近线与铅直渐近线分别怎么找？', back: '水平：$x\\to+\\infty$ 或 $-\\infty$ 时 $f(x)\\to A$，则 $y=A$（两个方向要分开算）；铅直：无定义点处 $f(x)\\to\\infty$，则 $x=x_0$（需验证极限确为无穷大）', tag: '渐近线', link: '/ch02/11-asymptotes.html' },
  { ch: 2, front: '$\\left[\\dfrac{1}{x+a}\\right]^{(n)}=?$', back: '$\\dfrac{(-1)^{n}\\,n!}{(x+a)^{n+1}}$', tag: '高阶导数', link: '/ch02/04-derivative-rules-higher-order.html' },

  // ---------- 第 3 章 一元函数积分学 ----------
  { ch: 3, front: '$\\int\\tan x\\,\\mathrm{d}x=?$', back: '$-\\ln\\lvert\\cos x\\rvert+C$（联动：$(\\ln\\cos x)\'=-\\tan x$）', tag: '积分公式', link: '/ch03/02-substitution-first.html' },
  { ch: 3, front: '$\\int\\dfrac{\\mathrm{d}x}{a^{2}+x^{2}}=?$', back: '$\\dfrac{1}{a}\\arctan\\dfrac{x}{a}+C$', tag: '积分公式', link: '/ch03/02-substitution-first.html' },
  { ch: 3, front: '$\\int\\dfrac{\\mathrm{d}x}{\\sqrt{a^{2}-x^{2}}}=?$', back: '$\\arcsin\\dfrac{x}{a}+C$', tag: '积分公式', link: '/ch03/02-substitution-first.html' },
  { ch: 3, front: '$\\int\\dfrac{\\mathrm{d}x}{x^{2}-a^{2}}=?$', back: '$\\dfrac{1}{2a}\\ln\\left\\lvert\\dfrac{x-a}{x+a}\\right\\rvert+C$', tag: '积分公式', link: '/ch03/05-rational-irrational.html' },
  { ch: 3, front: '分部积分公式？选 $u$ 的口诀？', back: '$\\int u\\,\\mathrm{d}v=uv-\\int v\\,\\mathrm{d}u$；口诀“反、对、幂、指、三”，排在前面的作 $u$', tag: '分部积分', link: '/ch03/04-integration-by-parts.html' },
  { ch: 3, front: '变上限积分 $\\dfrac{\\mathrm{d}}{\\mathrm{d}x}\\int_{\\psi(x)}^{\\varphi(x)}f(t)\\,\\mathrm{d}t=?$', back: '$f[\\varphi(x)]\\varphi\'(x)-f[\\psi(x)]\\psi\'(x)$（上限代入乘上限导数，减下限代入乘下限导数）', tag: '变上限积分', link: '/ch03/07-variable-upper-limit.html' },
  { ch: 3, front: '牛顿-莱布尼茨公式？', back: '$\\int_{a}^{b}f(x)\\,\\mathrm{d}x=F(b)-F(a)$（上限的值减下限的值）', tag: '定积分', link: '/ch03/08-definite-integral-methods.html' },
  { ch: 3, front: '$\\int_{1}^{+\\infty}\\dfrac{\\mathrm{d}x}{x^{p}}$ 何时收敛？', back: '$p>1$ 时收敛（值为 $\\dfrac{1}{p-1}$）；$p\\le 1$ 时发散', tag: '反常积分', link: '/ch03/09-improper-integral.html' },
  { ch: 3, front: '对称区间上奇偶函数的定积分？', back: '奇：$\\int_{-a}^{a}f(x)\\,\\mathrm{d}x=0$；偶：$=2\\int_{0}^{a}f(x)\\,\\mathrm{d}x$（反常积分的无穷区间上不能直接用）', tag: '定积分性质', link: '/ch03/06-definite-integral-properties.html' },
  { ch: 3, front: '绕 $x$ 轴旋转体体积公式？', back: '$V_{x}=\\pi\\int_{a}^{b}f^{2}(x)\\,\\mathrm{d}x$；有内孔时 $\\pi\\int(R^{2}-r^{2})\\,\\mathrm{d}x$（别忘 $\\pi$ 和平方）', tag: '旋转体', link: '/ch03/11-volume-of-revolution.html' },
  { ch: 3, front: '定积分换元后上下限怎么办？', back: '必须同时换成新变量的限（换元必换限）；也可换回原变量再用原上下限', tag: '定积分', link: '/ch03/08-definite-integral-methods.html' },

  // ---------- 第 4 章 多元函数微积分学 ----------
  { ch: 4, front: '$z=x^{y}$（$x>0$）的两个一阶偏导？', back: '$\\dfrac{\\partial z}{\\partial x}=yx^{y-1}$（对 $x$ 是幂函数）；$\\dfrac{\\partial z}{\\partial y}=x^{y}\\ln x$（对 $y$ 是指数函数）', tag: '偏导数', link: '/ch04/02-partial-derivatives.html' },
  { ch: 4, front: '全微分公式？', back: '$\\mathrm{d}z=\\dfrac{\\partial z}{\\partial x}\\mathrm{d}x+\\dfrac{\\partial z}{\\partial y}\\mathrm{d}y$（两个偏导都要带 $\\mathrm{d}x$、$\\mathrm{d}y$）', tag: '全微分', link: '/ch04/03-total-differential.html' },
  { ch: 4, front: '二元函数“偏导数连续、可微、连续”的关系链？', back: '偏导数连续 $\\Rightarrow$ 可微 $\\Rightarrow$ 连续（且可微 $\\Rightarrow$ 偏导数存在）；反过来都不成立，偏导数存在与连续互不推出', tag: '可微', link: '/ch04/04-differentiable-continuous.html' },
  { ch: 4, front: '二元极值的 $AC-B^{2}$ 判别法？', back: '$AC-B^{2}>0$ 且 $A>0$ 极小、$A<0$ 极大；$AC-B^{2}<0$ 不是极值；$=0$ 失效需另判', tag: '极值', link: '/ch04/07-unconditional-extremum.html' },
  { ch: 4, front: '隐函数 $F(x,y,z)=0$ 的偏导公式？', back: '$\\dfrac{\\partial z}{\\partial x}=-\\dfrac{F_x}{F_z}$，$\\dfrac{\\partial z}{\\partial y}=-\\dfrac{F_y}{F_z}$（注意负号，分母是 $F_z$）', tag: '隐函数', link: '/ch04/06-implicit-function.html' },
  { ch: 4, front: '极坐标下二重积分的面积微元？', back: '$\\mathrm{d}\\sigma=r\\,\\mathrm{d}r\\,\\mathrm{d}\\theta$（被积函数整体要再乘一个 $r$）', tag: '二重积分', link: '/ch04/11-double-integral-polar.html' },
  { ch: 4, front: '$z=f(xy,\\ x+y)$（$f$ 有二阶连续偏导）的 $\\dfrac{\\partial z}{\\partial x}=?$', back: '$y f_{1}+f_{2}$（每条路径一项，乘上中间变量的导数）', tag: '链式法则', link: '/ch04/05-chain-rule.html' },

  // ---------- 第 5 章 无穷级数 ----------
  { ch: 5, front: '$p$-级数 $\\sum\\limits_{n=1}^{\\infty}\\dfrac{1}{n^{p}}$ 何时收敛？', back: '$p>1$ 收敛；$p\\le 1$ 发散（调和级数 $p=1$ 发散）', tag: '常用级数', link: '/ch05/01-series-concept.html' },
  { ch: 5, front: '几何级数 $\\sum\\limits_{n=0}^{\\infty}aq^{n}$ 何时收敛？和是多少？', back: '$\\lvert q\\rvert<1$ 收敛，和为 $\\dfrac{a}{1-q}$；$\\lvert q\\rvert\\ge 1$（$a\\ne 0$）发散', tag: '常用级数', link: '/ch05/01-series-concept.html' },
  { ch: 5, front: '比值审敛法的判据？', back: '$\\rho=\\lim\\limits_{n\\to\\infty}\\dfrac{u_{n+1}}{u_n}$：$\\rho<1$ 收敛，$\\rho>1$ 发散（此时 $u_n\\not\\to 0$），$\\rho=1$ 失效改比较法', tag: '审敛法', link: '/ch05/02-positive-series-tests.html' },
  { ch: 5, front: '莱布尼茨审敛法的两个条件？', back: '$u_n$ 单调递减且 $\\lim u_n=0$（缺一不可；先查 $u_n\\to 0$，不满足直接发散）', tag: '交错级数', link: '/ch05/03-alternating-series.html' },
  { ch: 5, front: '幂级数收敛半径公式？收敛区间与收敛域的区别？', back: '$R=\\dfrac{1}{\\rho}$，$\\rho=\\lim\\limits_{n\\to\\infty}\\left\\lvert\\dfrac{a_{n+1}}{a_n}\\right\\rvert$；收敛区间是开区间 $(-R,R)$，收敛域还要把端点代回逐个判敛散', tag: '幂级数', link: '/ch05/05-power-series.html' },

  // ---------- 第 6 章 常微分方程 ----------
  { ch: 6, front: '一阶线性方程 $y\'+P(x)y=Q(x)$ 的通解公式？', back: '$y=e^{-\\int P\\,\\mathrm{d}x}\\left[\\int Q\\,e^{\\int P\\,\\mathrm{d}x}\\,\\mathrm{d}x+C\\right]$', tag: '一阶方程', link: '/ch06/04-first-order-linear.html' },
  { ch: 6, front: '二阶常系数齐次方程特征根与通解的三种情形？', back: '$\\Delta>0$ 两不等实根：$y=C_1e^{r_1x}+C_2e^{r_2x}$；$\\Delta=0$ 二重根：$y=(C_1+C_2x)e^{rx}$（别忘乘 $x$）；$\\Delta<0$ 共轭复根 $\\alpha\\pm\\beta i$：$y=e^{\\alpha x}(C_1\\cos\\beta x+C_2\\sin\\beta x)$', tag: '二阶方程', link: '/ch06/06-second-order-homogeneous.html' },
  { ch: 6, front: '自由项 $f(x)=P_m(x)e^{\\lambda x}$ 的特解设法？', back: '$y^{\\ast}=x^{k}Q_m(x)e^{\\lambda x}$，$k$ 是 $\\lambda$ 作为特征根的重数（不是根 $k=0$、单根 $1$、二重根 $2$）', tag: '二阶方程', link: '/ch06/07-second-order-nonhomogeneous.html' },
  { ch: 6, front: '非齐次线性方程的通解结构？', back: '$y=Y+y^{\\ast}$：齐次通解 + 任一特解（两个任意常数一个不能少）', tag: '解的结构', link: '/ch06/07-second-order-nonhomogeneous.html' },

  // ---------- 第 7 章 行列式与矩阵 ----------
  { ch: 7, front: '$\\lvert kA\\rvert=?$（$A$ 为 $n$ 阶方阵）', back: '$k^{n}\\lvert A\\rvert$（每一列都提出一个 $k$，共 $n$ 个；不是 $k\\lvert A\\rvert$）', tag: '行列式', link: '/ch07/01-determinant-properties.html' },
  { ch: 7, front: '$\\lvert AB\\rvert$ 与 $\\lvert A\\rvert\\lvert B\\rvert$ 的关系？', back: '$\\lvert AB\\rvert=\\lvert A\\rvert\\,\\lvert B\\rvert$；但一般 $\\lvert A+B\\rvert\\ne\\lvert A\\rvert+\\lvert B\\rvert$', tag: '行列式', link: '/ch07/01-determinant-properties.html' },
  { ch: 7, front: '二阶矩阵 $\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}$ 的逆矩阵公式？', back: '$\\dfrac{1}{ad-bc}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}$（主对角线互换、副对角线变号、除以行列式，别忘除！）', tag: '逆矩阵', link: '/ch07/05-inverse-matrix.html' },
  { ch: 7, front: '$(AB)^{-1}=?$；$(AB)^{T}=?$', back: '$(AB)^{-1}=B^{-1}A^{-1}$；$(AB)^{T}=B^{T}A^{T}$（都反序）', tag: '逆矩阵', link: '/ch07/05-inverse-matrix.html' },
  { ch: 7, front: '初等行变换求秩的流程？', back: '化成行阶梯形，数非零行的行数（不是原矩阵的非零行数）', tag: '秩', link: '/ch07/07-rank.html' },
  { ch: 7, front: '$A^{\\ast}$ 与 $A^{-1}$ 的关系？', back: '$A^{-1}=\\dfrac{1}{\\lvert A\\rvert}A^{\\ast}$；$A^{\\ast}$ 的第 $i$ 列是 $A$ 第 $i$ 行元素的代数余子式（“按行求、按列放”）', tag: '伴随矩阵', link: '/ch07/05-inverse-matrix.html' },

  // ---------- 第 8 章 向量与线性方程组 ----------
  { ch: 8, front: '齐次方程组 $Ax=\\mathbf{0}$ 有非零解的充要条件？', back: '$r(A)<n$（$n$ 是未知数个数即 $A$ 的列数）；$n$ 个方程 $n$ 个未知数时即 $\\lvert A\\rvert=0$', tag: '解的判定', link: '/ch08/04-solvability.html' },
  { ch: 8, front: '非齐次方程组 $Ax=b$ 解的判定？', back: '$r(A)<r(A\\,\\,b)$ 无解；$=n$ 唯一解；$<n$ 无穷多解', tag: '解的判定', link: '/ch08/04-solvability.html' },
  { ch: 8, front: '基础解系含多少个向量？', back: '$n-r$ 个（$n$ 未知数个数，$r=r(A)$；与方程个数无关）', tag: '基础解系', link: '/ch08/05-homogeneous-system.html' },
  { ch: 8, front: '非齐次方程组的通解结构？', back: '$x=\\eta^{\\ast}+k_1\\xi_1+\\cdots+k_{n-r}\\xi_{n-r}$：特解加齐次通解（特解不能漏）', tag: '通解结构', link: '/ch08/06-nonhomogeneous-system.html' },
  { ch: 8, front: '$s$ 个向量线性相关的快速判定法有哪些？', back: '含零向量；个数 $s>$ 维数 $n$；有两个向量成比例；$s=n$ 时排方阵看 $\\det=0$', tag: '线性相关性', link: '/ch08/02-linear-dependence.html' },
]

export const CHAPTER_NAMES = {
  1: '第1章 函数、极限与连续',
  2: '第2章 一元函数微分学',
  3: '第3章 一元函数积分学',
  4: '第4章 多元函数微积分学',
  5: '第5章 无穷级数',
  6: '第6章 常微分方程',
  7: '第7章 行列式与矩阵',
  8: '第8章 向量与线性方程组',
}
