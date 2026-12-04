---
description: 江苏专转本高数题型 2.5「隐函数求导与参数方程求导」：常见落点 填空题、计算题，常见分值 填空 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 2.5 隐函数求导与参数方程求导

> ⭐⭐⭐ ｜ 常见落点：填空题、计算题 ｜ 常见分值：填空 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题“$\dfrac{dy}{dx}\Big|_{x=x_0}=$”；计算题“由方程确定 $y=y(x)$，求 $y'$ 或 $y''$”；参数方程求 $\dfrac{dy}{dx}$、$\dfrac{d^{2}y}{dx^{2}}$。
- **识别信号**：$y$ 无法（或不便）解成 $x$ 的显函数，如 $e^{y}+xy=e$；给出 $x=\varphi(t)$、$y=\psi(t)$。
- **本质**：$y$ 始终看作 $x$ 的函数，遇到 $y$ 就用链式法则乘上 $y'$；参数方程每求一次导，都要除以 $\dfrac{dx}{dt}$。

## 二、核心公式与前置定理

**1. 隐函数求导**

方程两边对 $x$ 求导（$y$ 是 $x$ 的函数），解出 $y'$。求 $y''$ 时，对 $y'$ 的表达式再求一次导，其中的 $y$ 仍是 $x$ 的函数。

**2. 参数方程确定的函数**

$$\begin{cases}x=\varphi(t),\\ y=\psi(t)\end{cases}\qquad\Longrightarrow\qquad \frac{dy}{dx}=\frac{\psi'(t)}{\varphi'(t)}\quad\left(\varphi'(t)\ne 0\right)$$

$$\frac{d^{2}y}{dx^{2}}=\frac{\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)}{\dfrac{dx}{dt}}$$

**3. 常用恒等变形**

$1-\cos t=2\sin^{2}\dfrac{t}{2}$，$\sin t=2\sin\dfrac{t}{2}\cos\dfrac{t}{2}$，所以 $\dfrac{\sin t}{1-\cos t}=\cot\dfrac{t}{2}$。

## 三、实战解题套路

**隐函数求 $y'$（四步）**

1. 两边对 $x$ 求导，含 $y$ 的项按复合函数处理，乘上 $y'$。
2. 把含 $y'$ 的项移到等式一边，解出 $y'$（表达式中可以含 $y$）。
3. 求某点的导数值时，先由原方程求出对应的 $y_0$，再代入。
4. 求二阶导：对解出的 $y'$ 再求导，然后代入 $y'$ 的表达式；可以借助原方程化简。

**参数方程求导（三步）**

1. 分别求 $\dfrac{dx}{dt}$、$\dfrac{dy}{dt}$，相除得 $\dfrac{dy}{dx}$（它是关于 $t$ 的函数），尽量化简。
2. 二阶导：先对 $t$ 求导 $\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)$，再除以 $\dfrac{dx}{dt}$。
3. 代入指定的 $t_0$。

**选填速解**：只问某点的导数值时，可以先把 $x_0$、$y_0$ 代入求导后的方程，直接解出该点的 $y'$，不必先解出一般的 $y'$。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　由方程 $x^{2}+y^{2}=4$ 确定的隐函数 $y=y(x)$ 的导数 $y'=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　两边对 $x$ 求导，$y^{2}$ 是 $x$ 的复合函数：$2x+2y\,y'=0$，解得 $y'=-\dfrac{x}{y}$。

</details>

**例 2**（难度：中 · 计算题）　设 $y=y(x)$ 由方程 $e^{y}+xy-e=0$ 确定，求 $\dfrac{dy}{dx}\Big|_{x=0}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 求 $y_0$：把 $x=0$ 代入方程，得 $e^{y}=e$，所以 $y=1$。
2. 两边对 $x$ 求导：$e^{y}\,y'+y+x\,y'=0$。
3. 解出 $y'$：$y'=-\dfrac{y}{e^{y}+x}$。
4. 代入 $(0,1)$：$\dfrac{dy}{dx}\Big|_{x=0}=-\dfrac{1}{e+0}=-\dfrac{1}{e}$。

</details>

**例 3**（难度：高 · 计算题）　设函数 $y=y(x)$ 由参数方程

$$\begin{cases}x=t-\sin t,\\ y=1-\cos t\end{cases}$$

确定，求 $\dfrac{dy}{dx}$ 与 $\dfrac{d^{2}y}{dx^{2}}$（$t\ne 2k\pi$，$k$ 为整数）。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 一阶导数：

   $$\frac{dx}{dt}=1-\cos t,\qquad \frac{dy}{dt}=\sin t$$

   $$\frac{dy}{dx}=\frac{\sin t}{1-\cos t}=\frac{2\sin\dfrac{t}{2}\cos\dfrac{t}{2}}{2\sin^{2}\dfrac{t}{2}}=\cot\frac{t}{2}$$

2. 二阶导数：先对 $t$ 求导，再除以 $\dfrac{dx}{dt}$：

   $$\frac{d^{2}y}{dx^{2}}=\frac{\dfrac{d}{dt}\left(\cot\dfrac{t}{2}\right)}{\dfrac{dx}{dt}}=\frac{-\dfrac{1}{2}\csc^{2}\dfrac{t}{2}}{2\sin^{2}\dfrac{t}{2}}=-\frac{1}{4\sin^{4}\dfrac{t}{2}}$$

</details>

**⚠ 高频失分点**

1. **隐函数求导时把 $y$ 当常数**（例 2）。$e^{y}$ 的导数是 $e^{y}y'$，$xy$ 的导数是 $y+xy'$，都不能漏掉 $y'$。
2. **参数方程的二阶导数做错**（例 3）。它不是 $\dfrac{y''(t)}{x''(t)}$；正确做法是先对 $t$ 求导，再除以 $\dfrac{dx}{dt}$。
3. **代入点时忘记先求 $y_0$**（例 2）。$x=0$ 时 $y=1$，这一步不写，后面的数值就代不进去。

## 五、同类变式题

**变式题**　由方程 $x^{2}+y^{2}=1$ 确定的隐函数 $y=y(x)$ 的二阶导数 $y''=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：$y'=-\dfrac{x}{y}$，对它再求导（$y$ 仍是 $x$ 的函数）得 $y''=-\dfrac{y-x y'}{y^{2}}$，代入 $y'$ 并利用 $x^{2}+y^{2}=1$ 化简。

**答案**：$y''=-\dfrac{1}{y^{3}}$。

</details>

---

**关联题型**：[2.4 复合函数与四则运算求导、高阶导数](./04-derivative-rules-higher-order.md)　｜　[2.3 切线方程与法线方程](./03-tangent-normal-line.md)　｜　[2.6 微分的计算](./06-differential.md)
