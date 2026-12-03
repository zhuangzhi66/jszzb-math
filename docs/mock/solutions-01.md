---
description: 模拟自测卷（一）参考答案与详解：25 题逐题解析、采分点评分说明、错题对应题型复盘表。
---

# 模拟自测卷（一）· 参考答案与详解

> 对应试卷：[高等数学模拟自测卷（一）](./paper-01.md)　｜　满分 150 分

## 答案速查

**选择题**：1 A　2 B　3 B　4 B　5 A　6 B　7 B　8 C

**填空题**：9 $e^{3}$　10 $e^{x^{2}}$　11 $\dfrac{e-1}{2}$　12 $\dfrac{1}{2}(\mathrm{d}y-\mathrm{d}x)$　13 $[-2,\,4)$　14 $2$

**计算题**

- 15：$e^{2}$
- 16：$\dfrac{\mathrm{d}y}{\mathrm{d}x}=\cot\dfrac{t}{2}$，$\dfrac{\mathrm{d}^{2}y}{\mathrm{d}x^{2}}=-\dfrac{1}{4\sin^{4}\frac{t}{2}}$
- 17：$\dfrac{x^{2}+1}{2}\arctan x-\dfrac{x}{2}+C$
- 18：$\dfrac{3\pi}{2}$
- 19：极小值 $z(1,1)=-1$
- 20：$y=C_{1}\cos x+C_{2}\sin x-\dfrac{x}{2}\cos x$
- 21：$\begin{pmatrix}4&-1\\-1&1\end{pmatrix}$
- 22：$(x_{1},x_{2},x_{3})^{\mathrm{T}}=(-1,2,0)^{\mathrm{T}}+t(4,-3,1)^{\mathrm{T}}$，$t\in\mathbb{R}$

**评分说明**：选择、填空每题 4 分，只看结果；计算题按采分点给分，最后结果错但关键步骤正确可得步骤分；证明题逻辑链完整即可。全卷难度分布：较易 44 分、中等 76 分、较难 30 分。

---

## 一、单项选择题（每题 4 分）

### 1.（A｜较易）

本题考查无穷小阶的比较。判断阶就是看两者之比的极限：

$$
\lim_{x\to 0}\frac{x-\sin x}{x^{2}}
=\lim_{x\to 0}\frac{1-\cos x}{2x}
=\lim_{x\to 0}\frac{\sin x}{2}=0.
$$

极限为 $0$，说明 $x-\sin x$ 比 $x^{2}$ 趋于 $0$ 更快，是 $x^{2}$ 的**高阶无穷小**，选 **A**。

也可直接用结论 $x-\sin x\sim\dfrac{x^{3}}{6}$（$x\to 0$），与 $x^{2}$ 相比阶数为 $3>2$。

> **失分点**：在减法 $x-\sin x$ 中直接把 $\sin x$ 换成 $x$，得到 $0$，无法判断阶。等价替换只能用于乘除的整个因式，加减要先化成乘积或比较阶。

### 2.（B｜较易）

$f(x)$ 在 $x=0$ 处无定义，故 $x=0$ 是间断点。分别求左右极限：

$$
\lim_{x\to 0^{-}}\arctan\frac{1}{x}=\arctan(-\infty)=-\frac{\pi}{2},\qquad
\lim_{x\to 0^{+}}\arctan\frac{1}{x}=\arctan(+\infty)=\frac{\pi}{2}.
$$

左右极限都存在且都有限，但不相等，所以是**跳跃间断点**（第一类），选 **B**。

> **失分点**：看到 $\arctan$ 有界就以为极限存在、误判为可去间断点。可去间断点要求左右极限**相等**。

### 3.（B｜中等）

由 $f$ 在 $x=0$ 处可导，按导数定义作一阶展开：

$$
f(u)=f(0)+f'(0)u+o(u)=u+o(u)\qquad(u\to 0).
$$

令 $u=1-\cos x$，则 $x\to 0$ 时 $u\to 0$，于是

$$
\frac{f(1-\cos x)}{x^{2}}
=\frac{1-\cos x}{x^{2}}+\frac{o(1-\cos x)}{x^{2}}.
$$

第一项 $\dfrac{1-\cos x}{x^{2}}\to\dfrac{1}{2}$；第二项

$$
\frac{o(1-\cos x)}{x^{2}}
=\frac{o(1-\cos x)}{1-\cos x}\cdot\frac{1-\cos x}{x^{2}}\to 0\cdot\frac{1}{2}=0.
$$

所以原极限为 $\dfrac{1}{2}$，选 **B**。

> **失分点**：直接洛必达得 $\dfrac{f'(1-\cos x)\sin x}{2x}$，再令 $x\to 0$ 写成 $\dfrac{f'(0)}{2}$。这步暗中用了“$f'$ 在 $0$ 处连续”，题目只给“可导”，条件不够。用导数定义展开才严密。

### 4.（B｜中等）

$f'(x)=(x-1)^{2}(x+2)$ 的符号由 $(x+2)$ 决定（$(x-1)^{2}\ge 0$）：

| $x$ | $(-\infty,-2)$ | $-2$ | $(-2,1)$ | $1$ | $(1,+\infty)$ |
|---|---|---|---|---|---|
| $f'(x)$ | $-$ | $0$ | $+$ | $0$ | $+$ |
| $f(x)$ | 单调递减 | 极小值 | 单调递增 | 不是极值点 | 单调递增 |

在 $x=-2$ 两侧 $f'$ 由负变正，取极小值；在 $x=1$ 两侧 $f'$ 都为正，虽然 $f'(1)=0$，但单调性不变，不是极值点。选 **B**。

> **失分点**：见到 $f'(1)=0$ 就选 $x=1$ 为极值点。驻点只是极值的**候选**，必须看两侧导数是否变号。

### 5.（A｜中等）

先把 $F(x)$ 拆开，把与 $t$ 无关的 $x$ 提到积分号外：

$$
F(x)=x\int_{0}^{x}f(t)\,\mathrm{d}t-\int_{0}^{x}tf(t)\,\mathrm{d}t.
$$

求导，注意第一项是乘积，要用乘积法则：

$$
F'(x)=\int_{0}^{x}f(t)\,\mathrm{d}t+xf(x)-xf(x)=\int_{0}^{x}f(t)\,\mathrm{d}t.
$$

再求导一次（$f$ 连续，变上限积分可导）：

$$
F''(x)=f(x).
$$

选 **A**。

> **失分点**：对 $x\int_{0}^{x}f(t)\,\mathrm{d}t$ 求导时漏掉 $\int_{0}^{x}f(t)\,\mathrm{d}t$ 这一项，只写 $xf(x)$，再减 $xf(x)$ 得 $0$。

### 6.（B｜中等）

逐项判断：

- **A**：$\sum\dfrac{1}{n^{2}}$ 是 $p=2>1$ 的 $p$-级数，收敛，故原级数**绝对收敛**。
- **B**：$u_{n}=\dfrac{1}{\sqrt{n}}$ 单调递减且趋于 $0$，由莱布尼茨审敛法，$\sum\dfrac{(-1)^{n}}{\sqrt{n}}$ 收敛；但绝对值级数 $\sum\dfrac{1}{\sqrt{n}}$ 是 $p=\dfrac{1}{2}\le 1$ 的 $p$-级数，发散。故为**条件收敛**。
- **C**：通项 $(-1)^{n}\dfrac{n}{n+1}$ 不趋于 $0$（绝对值趋于 $1$），由收敛的必要条件，级数发散。
- **D**：$\left|\dfrac{u_{n+1}}{u_{n}}\right|=\dfrac{1}{n+1}\to 0<1$，绝对收敛。

选 **B**。

> **失分点**：把“收敛”与“绝对收敛”混为一谈；C 项只看到 $(-1)^{n}$ 就套莱布尼茨，忘记先检查通项是否趋于 $0$。

### 7.（B｜较易）

伴随矩阵满足

$$
AA^{*}=|A|E.
$$

两边取行列式（$A$ 为 3 阶）：

$$
|A|\cdot|A^{*}|=\bigl||A|E\bigr|=|A|^{3}.
$$

由 $|A|=2\ne 0$，得

$$
|A^{*}|=|A|^{3-1}=|A|^{2}=4.
$$

选 **B**。

> **失分点**：把公式记成 $|A^{*}|=|A|^{n}$，得 $8$。正确结论是 $|A^{*}|=|A|^{n-1}$。

### 8.（C｜中等）

看哪一组存在“不全为零的系数，使线性组合为零”。

C 组三个向量首尾相接，直接相加：

$$
(\alpha_{1}-\alpha_{2})+(\alpha_{2}-\alpha_{3})+(\alpha_{3}-\alpha_{1})=\mathbf{0},
$$

系数 $1,1,1$ 不全为零，故 C 组**线性相关**。

其余三组用过渡矩阵判别（以 $\alpha_{1},\alpha_{2},\alpha_{3}$ 为基，看坐标矩阵的行列式）：

- A 组坐标矩阵行列式为 $2\ne 0$，线性无关；
- B 组坐标矩阵是上三角、对角元全为 $1$，行列式为 $1\ne 0$，线性无关；
- D 组坐标矩阵行列式为 $1\ne 0$，线性无关。

选 **C**。

> **失分点**：只凭“看起来不一样”判断相关性。判断向量组相关性要算坐标矩阵的秩或行列式，或找出具体的线性关系式。

---

## 二、填空题（每题 4 分）

### 9.（较易）　$e^{3}$

这是 $1^{\infty}$ 型，凑第二重要极限：

$$
(1+3x)^{\frac{1}{x}}=\left[(1+3x)^{\frac{1}{3x}}\right]^{3}\longrightarrow e^{3}.
$$

### 10.（较易）　$y=e^{x^{2}}$

可分离变量方程。由 $y(0)=1>0$，在 $y>0$ 的范围内分离变量：

$$
\frac{\mathrm{d}y}{y}=2x\,\mathrm{d}x
\;\Longrightarrow\;
\ln y=x^{2}+C
\;\Longrightarrow\;
y=Ce^{x^{2}}.
$$

代入 $y(0)=1$ 得 $C=1$，故 $y=e^{x^{2}}$。

### 11.（较易）　$\dfrac{e-1}{2}$

令 $u=x^{2}$，则 $\mathrm{d}u=2x\,\mathrm{d}x$，$x:0\to 1$ 对应 $u:0\to 1$：

$$
\int_{0}^{1}xe^{x^{2}}\,\mathrm{d}x
=\frac{1}{2}\int_{0}^{1}e^{u}\,\mathrm{d}u
=\frac{1}{2}(e-1).
$$

### 12.（中等）　$\dfrac{1}{2}(\mathrm{d}y-\mathrm{d}x)$

先求两个偏导：

$$
\frac{\partial z}{\partial x}
=\frac{1}{1+\left(\frac{y}{x}\right)^{2}}\cdot\left(-\frac{y}{x^{2}}\right)
=-\frac{y}{x^{2}+y^{2}},
\qquad
\frac{\partial z}{\partial y}
=\frac{1}{1+\left(\frac{y}{x}\right)^{2}}\cdot\frac{1}{x}
=\frac{x}{x^{2}+y^{2}}.
$$

在 $(1,1)$ 处：$z_{x}=-\dfrac{1}{2}$，$z_{y}=\dfrac{1}{2}$，所以

$$
\left.\mathrm{d}z\right|_{(1,1)}
=-\frac{1}{2}\mathrm{d}x+\frac{1}{2}\mathrm{d}y
=\frac{1}{2}(\mathrm{d}y-\mathrm{d}x).
$$

> **失分点**：求 $z_{x}$ 时漏掉链式法则的 $-\dfrac{y}{x^{2}}$ 因子；把 $\mathrm{d}z$ 写成 $\dfrac{\partial z}{\partial x}+\dfrac{\partial z}{\partial y}$（漏 $\mathrm{d}x,\mathrm{d}y$）。

### 13.（中等）　$[-2,\,4)$

记 $a_{n}=\dfrac{1}{n\cdot 3^{n}}$，则

$$
\rho=\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_{n}}\right|
=\lim_{n\to\infty}\frac{n\cdot 3^{n}}{(n+1)\cdot 3^{n+1}}
=\lim_{n\to\infty}\frac{n}{3(n+1)}
=\frac{1}{3},
$$

收敛半径 $R=\dfrac{1}{\rho}=3$，收敛区间为以 $1$ 为中心、半径 $3$ 的开区间：

$$
|x-1|<3\quad\Longleftrightarrow\quad -2<x<4.
$$

再讨论两个端点：

- $x=4$：级数为 $\sum\limits_{n=1}^{\infty}\dfrac{3^{n}}{n\cdot 3^{n}}=\sum\limits_{n=1}^{\infty}\dfrac{1}{n}$，调和级数，**发散**；
- $x=-2$：级数为 $\sum\limits_{n=1}^{\infty}\dfrac{(-3)^{n}}{n\cdot 3^{n}}=\sum\limits_{n=1}^{\infty}\dfrac{(-1)^{n}}{n}$，交错级数，$\dfrac{1}{n}$ 单调递减趋于 $0$，由莱布尼茨审敛法**收敛**。

所以收敛域为 $[-2,\,4)$。

> **失分点**：只写收敛区间 $(-2,4)$，漏掉端点讨论；把 $x=-2$ 的符号算错（$(-3)^{n}$ 与 $3^{n}$ 约去后是 $(-1)^{n}$）。

### 14.（较易）　$2$

$A$ 是 $4\times 5$ 矩阵，未知量个数 $n=5$。齐次方程组 $Ax=\mathbf{0}$ 的解空间维数为

$$
n-r(A)=5-3=2,
$$

故基础解系含 $2$ 个解向量。

> **失分点**：把 $4$（方程个数）当成 $n$，算成 $4-3=1$。基础解系个数由**未知量个数**减秩决定。

---

## 三、计算题（每题 8 分）

### 15.（较易）　$e^{2}$

**采分点**：判定 $1^{\infty}$ 型（2 分）→ 取对数或用 $u^{v}=e^{v\ln u}$（3 分）→ 等价无穷小算指数（2 分）→ 结果（1 分）。

这是 $1^{\infty}$ 型。设极限为 $L$，取对数：

$$
\ln L=\lim_{x\to 0}\frac{\ln(1+\sin^{2}x)}{1-\cos x}.
$$

当 $x\to 0$ 时，$\ln(1+\sin^{2}x)\sim\sin^{2}x\sim x^{2}$，且 $1-\cos x\sim\dfrac{x^{2}}{2}$，所以

$$
\ln L=\lim_{x\to 0}\frac{x^{2}}{\frac{x^{2}}{2}}=2,
\qquad L=e^{2}.
$$

> **失分点**：把 $1-\cos x$ 直接当成 $0$；或把指数上的 $1-\cos x$ 换成 $x^{2}$ 却漏了系数 $\dfrac{1}{2}$，算出 $e$。

### 16.（中等）　$\dfrac{\mathrm{d}y}{\mathrm{d}x}=\cot\dfrac{t}{2}$，$\dfrac{\mathrm{d}^{2}y}{\mathrm{d}x^{2}}=-\dfrac{1}{4\sin^{4}\frac{t}{2}}$

**采分点**：一阶导公式（3 分）→ 化简（1 分）→ 二阶导公式（2 分）→ 计算（2 分）。

先算对 $t$ 的导数：

$$
\frac{\mathrm{d}x}{\mathrm{d}t}=1-\cos t,\qquad
\frac{\mathrm{d}y}{\mathrm{d}t}=\sin t.
$$

**一阶导**：

$$
\frac{\mathrm{d}y}{\mathrm{d}x}
=\frac{\mathrm{d}y/\mathrm{d}t}{\mathrm{d}x/\mathrm{d}t}
=\frac{\sin t}{1-\cos t}
=\frac{2\sin\frac{t}{2}\cos\frac{t}{2}}{2\sin^{2}\frac{t}{2}}
=\cot\frac{t}{2}.
$$

**二阶导**：参数方程的二阶导公式是

$$
\frac{\mathrm{d}^{2}y}{\mathrm{d}x^{2}}
=\frac{\dfrac{\mathrm{d}}{\mathrm{d}t}\left(\dfrac{\mathrm{d}y}{\mathrm{d}x}\right)}{\dfrac{\mathrm{d}x}{\mathrm{d}t}}.
$$

先算分子：

$$
\frac{\mathrm{d}}{\mathrm{d}t}\cot\frac{t}{2}
=-\frac{1}{2}\csc^{2}\frac{t}{2}
=-\frac{1}{2\sin^{2}\frac{t}{2}}.
$$

再除以 $\dfrac{\mathrm{d}x}{\mathrm{d}t}=1-\cos t=2\sin^{2}\dfrac{t}{2}$：

$$
\frac{\mathrm{d}^{2}y}{\mathrm{d}x^{2}}
=\frac{-\dfrac{1}{2\sin^{2}\frac{t}{2}}}{2\sin^{2}\frac{t}{2}}
=-\frac{1}{4\sin^{4}\frac{t}{2}}.
$$

> **失分点**：求出 $\dfrac{\mathrm{d}y}{\mathrm{d}x}$ 后直接对 $t$ 再求导，忘记除以 $\dfrac{\mathrm{d}x}{\mathrm{d}t}$；或把二阶导写成 $\dfrac{y''(t)}{x''(t)}$（正确公式是 $\dfrac{\mathrm{d}}{\mathrm{d}t}\left(\dfrac{y'}{x'}\right)\Big/x'$）。

### 17.（中等）　$\dfrac{x^{2}+1}{2}\arctan x-\dfrac{x}{2}+C$

**采分点**：分部积分设 $u,\mathrm{d}v$（3 分）→ 处理 $\dfrac{x^{2}}{1+x^{2}}$（3 分）→ 结果与 $+C$（2 分）。

分部积分，取 $u=\arctan x$，$\mathrm{d}v=x\,\mathrm{d}x$，则 $\mathrm{d}u=\dfrac{\mathrm{d}x}{1+x^{2}}$，$v=\dfrac{x^{2}}{2}$：

$$
\int x\arctan x\,\mathrm{d}x
=\frac{x^{2}}{2}\arctan x-\frac{1}{2}\int\frac{x^{2}}{1+x^{2}}\,\mathrm{d}x.
$$

把假分式拆开：

$$
\frac{x^{2}}{1+x^{2}}=1-\frac{1}{1+x^{2}},
$$

于是

$$
\begin{aligned}
\int x\arctan x\,\mathrm{d}x
&=\frac{x^{2}}{2}\arctan x-\frac{1}{2}\int\left(1-\frac{1}{1+x^{2}}\right)\mathrm{d}x\\
&=\frac{x^{2}}{2}\arctan x-\frac{x}{2}+\frac{1}{2}\arctan x+C\\
&=\frac{x^{2}+1}{2}\arctan x-\frac{x}{2}+C.
\end{aligned}
$$

> **失分点**：把 $\displaystyle\int\frac{x^{2}}{1+x^{2}}\mathrm{d}x$ 写成 $\ln(1+x^{2})$（那是 $\displaystyle\int\frac{x}{1+x^{2}}\mathrm{d}x$ 的结果）；漏写 $+C$。

### 18.（中等）　$\dfrac{3\pi}{2}$

**采分点**：极坐标变换与被积函数（2 分）→ 区域边界 $r=2\cos\theta$ 与 $\theta$ 范围（3 分）→ 定积分计算（3 分）。

区域 $D:\ x^{2}+y^{2}\le 2x$ 即

$$
(x-1)^{2}+y^{2}\le 1,
$$

是以 $(1,0)$ 为圆心、$1$ 为半径的圆盘。令 $x=r\cos\theta$，$y=r\sin\theta$，则 $x^{2}+y^{2}=r^{2}$，边界 $x^{2}+y^{2}=2x$ 化为

$$
r^{2}=2r\cos\theta\quad\Longrightarrow\quad r=2\cos\theta.
$$

由 $r\ge 0$ 得 $\cos\theta\ge 0$，故

$$
-\frac{\pi}{2}\le\theta\le\frac{\pi}{2},\qquad 0\le r\le 2\cos\theta.
$$

面积元素 $\mathrm{d}\sigma=r\,\mathrm{d}r\,\mathrm{d}\theta$，于是

$$
\begin{aligned}
\iint\limits_{D}(x^{2}+y^{2})\,\mathrm{d}\sigma
&=\int_{-\pi/2}^{\pi/2}\int_{0}^{2\cos\theta}r^{2}\cdot r\,\mathrm{d}r\,\mathrm{d}\theta\\
&=\int_{-\pi/2}^{\pi/2}\left[\frac{r^{4}}{4}\right]_{0}^{2\cos\theta}\mathrm{d}\theta
=4\int_{-\pi/2}^{\pi/2}\cos^{4}\theta\,\mathrm{d}\theta.
\end{aligned}
$$

用偶函数性质与沃利斯公式 $\displaystyle\int_{0}^{\pi/2}\cos^{4}\theta\,\mathrm{d}\theta=\frac{3}{4}\cdot\frac{1}{2}\cdot\frac{\pi}{2}=\frac{3\pi}{16}$：

$$
\iint\limits_{D}(x^{2}+y^{2})\,\mathrm{d}\sigma
=4\cdot 2\cdot\frac{3\pi}{16}
=\frac{3\pi}{2}.
$$

> **失分点**：漏掉面积元素中的 $r$，算成 $\displaystyle\int r^{2}\mathrm{d}r\mathrm{d}\theta$；$\theta$ 范围写成 $[0,2\pi]$ 或 $[0,\pi]$，导致 $r=2\cos\theta$ 出现负值；把 $r$ 的上限写成 $2$。

### 19.（中等）　极小值 $z(1,1)=-1$

**采分点**：求偏导与驻点（3 分）→ 二阶偏导与判别式（4 分）→ 极值结论（1 分）。

求一阶偏导并令其为零：

$$
\begin{cases}
z_{x}=3x^{2}-3y=0,\\
z_{y}=3y^{2}-3x=0
\end{cases}
\;\Longrightarrow\;
\begin{cases}
y=x^{2},\\
x=y^{2}.
\end{cases}
$$

代入得 $x=x^{4}$，即 $x(x^{3}-1)=0$，实根 $x=0$ 或 $x=1$，对应驻点

$$
(0,0),\qquad (1,1).
$$

求二阶偏导：

$$
A=z_{xx}=6x,\qquad B=z_{xy}=-3,\qquad C=z_{yy}=6y.
$$

- 在 $(0,0)$ 处：$AC-B^{2}=0\cdot 0-(-3)^{2}=-9<0$，不是极值点（鞍点）；
- 在 $(1,1)$ 处：$AC-B^{2}=6\cdot 6-9=27>0$，且 $A=6>0$，是极小值点。

极小值为

$$
z(1,1)=1^{3}+1^{3}-3\cdot 1\cdot 1=-1.
$$

> **失分点**：只求驻点不判别；把 $(0,0)$ 也当成极小值点；把“极值点”写成坐标 $(1,1)$ 而漏掉极值 $-1$。

### 20.（中等）　$y=C_{1}\cos x+C_{2}\sin x-\dfrac{x}{2}\cos x$

**采分点**：齐次方程通解（3 分）→ 特解形式（共振乘 $x$）（3 分）→ 待定系数（2 分）。

**第一步：齐次方程** $y''+y=0$。特征方程为

$$
r^{2}+1=0\quad\Longrightarrow\quad r=\pm \mathrm{i},
$$

故齐次通解为

$$
y_{h}=C_{1}\cos x+C_{2}\sin x.
$$

**第二步：设特解**。右端 $\sin x$ 对应的 $\pm\mathrm{i}$ 恰是特征根（共振），所以特解要乘 $x$：

$$
y_{p}=x(A\cos x+B\sin x).
$$

求导：

$$
\begin{aligned}
y_{p}'&=(A+Bx)\cos x+(B-Ax)\sin x,\\
y_{p}''&=(2B-Ax)\cos x-(2A+Bx)\sin x.
\end{aligned}
$$

于是

$$
y_{p}''+y_{p}
=2B\cos x-2A\sin x.
$$

令它等于 $\sin x$，比较系数：

$$
2B=0,\qquad -2A=1
\;\Longrightarrow\;
A=-\frac{1}{2},\quad B=0.
$$

所以 $y_{p}=-\dfrac{x}{2}\cos x$，通解为

$$
y=C_{1}\cos x+C_{2}\sin x-\frac{x}{2}\cos x.
$$

> **失分点**：设 $y_{p}=A\cos x+B\sin x$，代入左端得 $0$，无法等于 $\sin x$；忘记“右端函数是齐次解时要乘 $x$”。

### 21.（较易）　$X=\begin{pmatrix}4&-1\\-1&1\end{pmatrix}$

**采分点**：求 $|A|$ 与 $A^{-1}$（4 分）→ 左乘求 $X$（3 分）→ 结果（1 分）。

先求 $A$ 的行列式：

$$
|A|=1\cdot 3-2\cdot 1=1\ne 0,
$$

故 $A$ 可逆。二阶矩阵求逆公式：

$$
A^{-1}=\frac{1}{|A|}\begin{pmatrix}3&-2\\-1&1\end{pmatrix}
=\begin{pmatrix}3&-2\\-1&1\end{pmatrix}.
$$

在 $AX=B$ 两边**左乘** $A^{-1}$：

$$
X=A^{-1}B
=\begin{pmatrix}3&-2\\-1&1\end{pmatrix}
 \begin{pmatrix}2&1\\1&2\end{pmatrix}
=\begin{pmatrix}6-2&3-4\\-2+1&-1+2\end{pmatrix}
=\begin{pmatrix}4&-1\\-1&1\end{pmatrix}.
$$

代回验算：$AX=\begin{pmatrix}1&2\\1&3\end{pmatrix}\begin{pmatrix}4&-1\\-1&1\end{pmatrix}=\begin{pmatrix}2&1\\1&2\end{pmatrix}=B$，正确。

> **失分点**：写成 $X=BA^{-1}$（矩阵乘法不可交换）；二阶逆矩阵的元素位置记错（主对角互换、副对角变号）。

### 22.（中等）　$(x_{1},x_{2},x_{3})^{\mathrm{T}}=(-1,2,0)^{\mathrm{T}}+t(4,-3,1)^{\mathrm{T}}$，$t\in\mathbb{R}$

**采分点**：写出增广矩阵（2 分）→ 行变换与秩（3 分）→ 自由未知量与通解（3 分）。

对增广矩阵作初等行变换：

$$
\left(\begin{array}{ccc|c}
1&1&-1&1\\
2&3&1&4\\
1&2&2&3
\end{array}\right)
\xrightarrow[r_{3}-r_{1}]{r_{2}-2r_{1}}
\left(\begin{array}{ccc|c}
1&1&-1&1\\
0&1&3&2\\
0&1&3&2
\end{array}\right)
\xrightarrow{r_{3}-r_{2}}
\left(\begin{array}{ccc|c}
1&1&-1&1\\
0&1&3&2\\
0&0&0&0
\end{array}\right).
$$

于是 $r(A)=r(A\,|\,b)=2<3$，方程组有无穷多解，自由未知量个数为 $3-2=1$。

由第二行得

$$
x_{2}+3x_{3}=2\quad\Longrightarrow\quad x_{2}=2-3x_{3}.
$$

由第一行得

$$
x_{1}+x_{2}-x_{3}=1\quad\Longrightarrow\quad x_{1}=1-x_{2}+x_{3}.
$$

令 $x_{3}=t$（$t\in\mathbb{R}$），则

$$
x_{2}=2-3t,\qquad
x_{1}=1-(2-3t)+t=-1+4t.
$$

所以通解为

$$
\begin{pmatrix}x_{1}\\x_{2}\\x_{3}\end{pmatrix}
=\begin{pmatrix}-1\\2\\0\end{pmatrix}
+t\begin{pmatrix}4\\-3\\1\end{pmatrix},
\qquad t\in\mathbb{R}.
$$

> **失分点**：只给出一组特解 $(-1,2,0)^{\mathrm{T}}$，漏掉齐次解部分；把自由未知量取成 $x_{1}$ 时回代算错；不写 $t\in\mathbb{R}$。

---

## 四、证明题（10 分）

### 23.（较难）

**采分点**：说明 $\ln x$ 在 $[a,b]$ 上的连续性、可导性（2 分）→ 拉格朗日中值定理（3 分）→ 由 $a<\xi<b$ 放缩（3 分）→ 同乘 $b-a$ 得结论（2 分）。

**证明**　令

$$
f(x)=\ln x,\qquad x\in[a,b]\quad(0<a<b).
$$

则 $f(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 内可导，且

$$
f'(x)=\frac{1}{x}.
$$

由拉格朗日中值定理，存在 $\xi\in(a,b)$，使得

$$
\frac{\ln b-\ln a}{b-a}=f'(\xi)=\frac{1}{\xi},
$$

即

$$
\ln\frac{b}{a}=\frac{b-a}{\xi}.
$$

因为 $0<a<\xi<b$，函数 $\dfrac{1}{x}$ 在正半轴上单调递减，所以

$$
\frac{1}{b}<\frac{1}{\xi}<\frac{1}{a}.
$$

又 $b-a>0$，三边同乘 $b-a$，不等号方向不变：

$$
\frac{b-a}{b}<\frac{b-a}{\xi}<\frac{b-a}{a}.
$$

而 $\dfrac{b-a}{\xi}=\ln\dfrac{b}{a}$，故

$$
\frac{b-a}{b}<\ln\frac{b}{a}<\frac{b-a}{a}.
$$

证毕。

> **失分点**：不验证中值定理的条件（连续、可导）；把 $\ln b-\ln a$ 写成 $\ln(b-a)$；由 $a<\xi<b$ 推出 $\dfrac{1}{\xi}$ 的范围时方向弄反；同乘 $b-a$ 时没有说明 $b-a>0$。

---

## 五、综合题（每题 10 分）

### 24.（较难）　面积 $\dfrac{4}{3}$，体积 $\dfrac{64\pi}{15}$

**采分点**：求交点并确定上下曲线（2 分）→ 面积积分（4 分）→ 旋转体体积公式与计算（4 分）。

**（1）求交点**。令

$$
x^{2}=2x\quad\Longrightarrow\quad x(x-2)=0\quad\Longrightarrow\quad x=0,\ 2.
$$

在 $0<x<2$ 内，$2x>x^{2}$，故上边界为 $y=2x$，下边界为 $y=x^{2}$。

**（2）面积**：

$$
\begin{aligned}
S&=\int_{0}^{2}\left(2x-x^{2}\right)\mathrm{d}x
=\left[x^{2}-\frac{x^{3}}{3}\right]_{0}^{2}\\
&=4-\frac{8}{3}=\frac{4}{3}.
\end{aligned}
$$

**（3）绕 $x$ 轴旋转的体积**。用垫圈法，外半径为 $2x$，内半径为 $x^{2}$：

$$
\begin{aligned}
V&=\pi\int_{0}^{2}\left[(2x)^{2}-\left(x^{2}\right)^{2}\right]\mathrm{d}x
=\pi\int_{0}^{2}\left(4x^{2}-x^{4}\right)\mathrm{d}x\\
&=\pi\left[\frac{4x^{3}}{3}-\frac{x^{5}}{5}\right]_{0}^{2}
=\pi\left(\frac{32}{3}-\frac{32}{5}\right)\\
&=\pi\cdot\frac{160-96}{15}
=\frac{64\pi}{15}.
\end{aligned}
$$

> **失分点**：面积积分上下限或上下曲线颠倒，算出 $-\dfrac{4}{3}$；体积写成 $\pi\displaystyle\int_{0}^{2}(2x-x^{2})^{2}\mathrm{d}x$（这是“两曲线之间区域绕轴旋转”的错误公式，正确做法是外半径平方减内半径平方）；最后漏掉 $\pi$。

### 25.（较难）　$f(x)=\dfrac{e^{x}-e^{-x}}{2}$

**采分点**：把积分拆开并对 $x$ 求导两次（4 分）→ 由原式求初始条件（2 分）→ 解二阶常系数齐次方程并定常数（4 分）。

**第一步：化成微分方程**。把积分拆开：

$$
f(x)=x+x\int_{0}^{x}f(t)\,\mathrm{d}t-\int_{0}^{x}tf(t)\,\mathrm{d}t.
$$

因为 $f$ 连续，变上限积分可导，所以 $f$ 可导。两边对 $x$ 求导（第一项是乘积）：

$$
f'(x)=1+\int_{0}^{x}f(t)\,\mathrm{d}t+xf(x)-xf(x)
=1+\int_{0}^{x}f(t)\,\mathrm{d}t.
$$

再求导一次：

$$
f''(x)=f(x),
$$

即

$$
f''-f=0.
$$

**第二步：初始条件**。在原式中令 $x=0$：

$$
f(0)=0+\int_{0}^{0}(0-t)f(t)\,\mathrm{d}t=0.
$$

在 $f'(x)=1+\displaystyle\int_{0}^{x}f(t)\,\mathrm{d}t$ 中令 $x=0$：

$$
f'(0)=1.
$$

**第三步：解方程**。特征方程

$$
r^{2}-1=0\quad\Longrightarrow\quad r=\pm 1,
$$

通解为

$$
f(x)=C_{1}e^{x}+C_{2}e^{-x}.
$$

代入初始条件：

$$
\begin{cases}
f(0)=C_{1}+C_{2}=0,\\
f'(0)=C_{1}-C_{2}=1.
\end{cases}
$$

解得 $C_{1}=\dfrac{1}{2}$，$C_{2}=-\dfrac{1}{2}$，所以

$$
f(x)=\frac{e^{x}-e^{-x}}{2}.
$$

> **失分点**：求导时漏掉 $\displaystyle\int_{0}^{x}f(t)\mathrm{d}t$ 这一项；初始条件只用了 $f(0)=0$，不会从 $f'$ 的表达式取 $f'(0)=1$；把 $f(0)$ 误认为 $1$（原式中的 $x$ 在 $x=0$ 时为 $0$）。

---

## 自评与复盘

| 得分 | 水平判断 | 下一步 |
|---|---|---|
| 135～150 | 基础扎实，接近满分 | 限时二刷错题，重点练综合题步骤书写 |
| 120～134 | 常规题稳，难题有失分 | 复盘证明题与综合题的采分点，补中值定理、旋转体 |
| 100～119 | 基础题基本过关，计算不稳 | 按错题定位到章，重做对应题型页的“中/高”例题 |
| 80～99 | 概念与套路有缺口 | 先过一遍 8 章导学 + 公式自测翻卡，再重做本卷 |
| 80 以下 | 需要系统复习 | 按章节顺序学习，每个题型先看“实战套路”再做例题 |

**错题归因表**（建议每题只选一个主因）：

| 题号 | 错因 | 对应题型 |
|---|---|---|
| 1、9、15 | 极限计算 / 等价无穷小 | [1.4](../ch01/04-two-important-limits.md)、[1.5](../ch01/05-equivalent-infinitesimal.md)
| 2 | 间断点分类 | [1.8](../ch01/08-discontinuity.md)
| 3 | 导数定义 | [2.1](../ch02/01-derivative-definition.md)
| 4 | 单调性与极值 | [2.8](../ch02/08-monotonicity-extremum.md)
| 5 | 变上限积分求导 | [3.7](../ch03/07-variable-upper-limit.md)
| 6、13 | 级数敛散 / 幂级数收敛域 | [5.2](../ch05/02-positive-series-tests.md)～[5.5](../ch05/05-power-series.md)
| 7、21 | 伴随矩阵 / 逆矩阵 | [7.4](../ch07/04-special-matrices.md)、[7.5](../ch07/05-inverse-matrix.md)
| 8、14、22 | 线性相关性 / 基础解系 / 方程组通解 | [8.2](../ch08/02-linear-dependence.md)、[8.5](../ch08/05-homogeneous-system.md)、[8.6](../ch08/06-nonhomogeneous-system.md)
| 10、20、25 | 微分方程 | [6.2](../ch06/02-separable.md)、[6.7](../ch06/07-second-order-nonhomogeneous.md)
| 12、18、19 | 偏导、二重积分、极值 | [4.3](../ch04/03-total-differential.md)、[4.6](../ch04/06-implicit-function.md)、[4.10](../ch04/10-double-integral-cartesian.md)
| 16、17、24 | 参数方程求导、分部积分、定积分应用 | [2.5](../ch02/05-implicit-parametric.md)、[3.4](../ch03/04-integration-by-parts.md)、[3.10](../ch03/10-area.md)、[3.11](../ch03/11-volume-of-revolution.md)
| 23 | 中值定理证明 | [2.13](../ch02/13-mean-value-theorem.md)
