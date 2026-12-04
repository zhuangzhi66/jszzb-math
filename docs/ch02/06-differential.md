---
description: 江苏专转本高数题型 2.6「微分的计算」：常见落点 选择题、填空题，常见分值 4 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 2.6 微分的计算

> ⭐⭐ ｜ 常见落点：选择题、填空题 ｜ 常见分值：4 分

## 一、考情与题型特征

- **常考形式**：填空题“$dy=$”“$dy|_{x=x_0}=$”；选择题考“可微与可导的关系”；隐函数的微分。
- **识别信号**：记号 $dy$、$\mathrm{d}y$；“在点 $x_0$ 处的微分”。
- **本质**：求微分就是先求导，再乘 $\mathrm{d}x$。

## 二、核心公式与前置定理

**1. 微分的定义**

$$\mathrm{d}y=f'(x)\,\mathrm{d}x$$

函数在一点可微的充分必要条件是在该点可导。

**2. 微分法则**

$$\mathrm{d}(u\pm v)=\mathrm{d}u\pm\mathrm{d}v,\qquad \mathrm{d}(uv)=v\,\mathrm{d}u+u\,\mathrm{d}v,\qquad \mathrm{d}\left(\frac{u}{v}\right)=\frac{v\,\mathrm{d}u-u\,\mathrm{d}v}{v^{2}}\quad(v\ne 0)$$

**3. 一阶微分形式不变性**

$$\mathrm{d}\left[f(u)\right]=f'(u)\,\mathrm{d}u$$

不论 $u$ 是自变量还是中间变量，形式都一样。$u$ 是中间变量时，再把 $\mathrm{d}u=u'(x)\,\mathrm{d}x$ 代进去。

**4. 在一点的微分**

$\mathrm{d}y\big|_{x=x_0}=f'(x_0)\,\mathrm{d}x$：先求导，再代值。

## 三、实战解题套路

**求 $dy$（两步）**

1. 求出导数 $y'$（显函数直接求；隐函数用 2.5 的方法）。
2. 写成 $dy=y'\,dx$。

**隐函数求微分（两边直接取微分）**

对方程两边同时取微分，用微分法则和形式不变性展开，把含 $dy$ 的项归到一起，解出 $dy$。

**选填速解**：$\mathrm{d}y\big|_{x=x_0}$ 的结果一定带着 $\mathrm{d}x$；答案里没有 $\mathrm{d}x$ 的，写的是导数而不是微分。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　设 $y=x^{3}-2x$，则 $\mathrm{d}y=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　$y'=3x^{2}-2$，所以 $\mathrm{d}y=(3x^{2}-2)\,\mathrm{d}x$。

</details>

**例 2**（难度：中 · 填空题）　设 $y=\ln(1+x^{2})$，则 $\mathrm{d}y\big|_{x=2}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　先求导：$y'=\dfrac{2x}{1+x^{2}}$，所以 $\mathrm{d}y=\dfrac{2x}{1+x^{2}}\,\mathrm{d}x$。再代值：$\mathrm{d}y\big|_{x=2}=\dfrac{4}{5}\,\mathrm{d}x$。

</details>

**例 3**（难度：高 · 计算题）　设 $y=y(x)$ 由方程 $xy=e^{x+y}$ 确定，求 $\mathrm{d}y$.

<details>
<summary>点击展开：解析</summary>

**解析**　对方程两边同时取微分：

$$\mathrm{d}(xy)=\mathrm{d}\left(e^{x+y}\right)$$

左边用乘积的微分法则，右边用形式不变性：

$$y\,\mathrm{d}x+x\,\mathrm{d}y=e^{x+y}\,\mathrm{d}(x+y)=e^{x+y}\,(\mathrm{d}x+\mathrm{d}y)$$

把含 $\mathrm{d}y$ 的项归到左边，含 $\mathrm{d}x$ 的项归到右边：

$$\left(x-e^{x+y}\right)\mathrm{d}y=\left(e^{x+y}-y\right)\mathrm{d}x$$

所以

$$\mathrm{d}y=\frac{e^{x+y}-y}{x-e^{x+y}}\,\mathrm{d}x$$

</details>

**⚠ 高频失分点**

1. **微分漏写 $\mathrm{d}x$**（例 1、例 2）。$\mathrm{d}y=f'(x)\,\mathrm{d}x$，只写 $f'(x)$ 是导数，不是微分。
2. **用形式不变性时忘了继续展开**（例 3）。$\mathrm{d}\left(e^{x+y}\right)=e^{x+y}\,\mathrm{d}(x+y)=e^{x+y}(\mathrm{d}x+\mathrm{d}y)$，写成 $e^{x+y}\,\mathrm{d}x$ 是错的。
3. **先代值再求导**。$\mathrm{d}y\big|_{x=x_0}$ 是先求出 $\mathrm{d}y=f'(x)\,\mathrm{d}x$，再把 $x_0$ 代进导数里；例 2 中不要把 $x=2$ 先代入原函数。

## 五、同类变式题

**变式题**　设 $y=x^{2}e^{2x}$，则 $\mathrm{d}y=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：乘积法则加链式法则，$y'=2x e^{2x}+2x^{2}e^{2x}=2x(1+x)e^{2x}$，再乘 $\mathrm{d}x$。

**答案**：$\mathrm{d}y=2x(1+x)e^{2x}\,\mathrm{d}x$。

</details>

---

**关联题型**：[2.4 复合函数与四则运算求导、高阶导数](./04-derivative-rules-higher-order.md)　｜　[2.5 隐函数求导与参数方程求导](./05-implicit-parametric.md)
