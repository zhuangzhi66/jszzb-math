---
description: 江苏专转本高数题型 3.1「原函数与不定积分的概念、基本积分公式」：常见落点 选择题、填空题，常见分值 4 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 3.1 原函数与不定积分的概念、基本积分公式

> ⭐⭐ ｜ 常见落点：选择题、填空题 ｜ 常见分值：4 分

## 一、考情与题型特征

- **常考形式**：填空题直接套基本积分公式；“$f(x)$ 的一个原函数为…，求 $f'(x)$”；已知切线斜率求曲线方程（积分曲线）；选择题考原函数、不定积分的概念。
- **识别信号**：记号 $\int\cdots\mathrm{d}x$；“原函数”“不定积分”；“一个原函数”。
- **本质**：求不定积分就是求导的逆运算，答案必须带任意常数 $C$。

## 二、核心公式与前置定理

**1. 原函数与不定积分**

若 $F'(x)=f(x)$，则称 $F(x)$ 是 $f(x)$ 的一个原函数。$f(x)$ 的全体原函数称为它的不定积分：

$$\int f(x)\,\mathrm{d}x=F(x)+C$$

其中 $C$ 是任意常数。

**2. 积分与求导互为逆运算**

$$\left[\int f(x)\,\mathrm{d}x\right]'=f(x),\qquad \int F'(x)\,\mathrm{d}x=F(x)+C$$

$$\mathrm{d}\left[\int f(x)\,\mathrm{d}x\right]=f(x)\,\mathrm{d}x,\qquad \int\mathrm{d}F(x)=F(x)+C$$

**3. 不定积分的线性性质**

$$\int\left[k_{1}f(x)\pm k_{2}g(x)\right]\mathrm{d}x=k_{1}\int f(x)\,\mathrm{d}x\pm k_{2}\int g(x)\,\mathrm{d}x$$

**4. 基本积分公式**

$$\int k\,\mathrm{d}x=kx+C,\qquad \int x^{\mu}\,\mathrm{d}x=\frac{x^{\mu+1}}{\mu+1}+C\quad(\mu\ne-1),\qquad \int\frac{\mathrm{d}x}{x}=\ln|x|+C$$

$$\int e^{x}\,\mathrm{d}x=e^{x}+C,\qquad \int a^{x}\,\mathrm{d}x=\frac{a^{x}}{\ln a}+C,\qquad \int\frac{\mathrm{d}x}{1+x^{2}}=\arctan x+C,\qquad \int\frac{\mathrm{d}x}{\sqrt{1-x^{2}}}=\arcsin x+C$$

$$\int\sin x\,\mathrm{d}x=-\cos x+C,\qquad \int\cos x\,\mathrm{d}x=\sin x+C,\qquad \int\sec^{2}x\,\mathrm{d}x=\tan x+C,\qquad \int\csc^{2}x\,\mathrm{d}x=-\cot x+C$$

$$\int\sec x\tan x\,\mathrm{d}x=\sec x+C,\qquad \int\csc x\cot x\,\mathrm{d}x=-\csc x+C$$

> 🔗 **联动记忆**：积分公式就是导数公式“倒着背”——每个等式右边求导就是被积函数。把 2.4 的导数表背熟，这张表自动免费；容易混的两对：$\tan x\to-\ln\lvert\cos x\rvert$ 与 $\cot x\to\ln\lvert\sin x\rvert$（符号跟着“谁在分母”走）。

## 三、实战解题套路

**直接积分（三步）**

1. 化简：把被积函数拆成若干项的和（多项式除法、三角恒等式等），每一项都能套公式。
2. 逐项积分，最后合并成一个 $C$。
3. 检验：对结果求导，看是否等于被积函数。

**“已知原函数”类（两步）**

1. “$F(x)$ 是 $f(x)$ 的一个原函数”，意思就是 $f(x)=F'(x)$。
2. 题目再要 $f'(x)$，就对 $f(x)$ 再求一次导。

**积分曲线（两步）**

1. 已知曲线上任意一点 $(x,y)$ 处的切线斜率为 $f(x)$，则 $y' = f(x)$，积分得 $y=F(x)+C$。
2. 代入曲线经过的已知点，定出 $C$。

**选填速解**：结果别忘写 $+C$；检验的最好办法是“求导回去”。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　$\int\left(2x+e^{x}\right)\mathrm{d}x=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　逐项积分：$\int 2x\,\mathrm{d}x=x^{2}$，$\int e^{x}\,\mathrm{d}x=e^{x}$，所以

$$\int\left(2x+e^{x}\right)\mathrm{d}x=x^{2}+e^{x}+C$$

检验：$\left(x^{2}+e^{x}+C\right)'=2x+e^{x}$，正确。

</details>

**例 2**（难度：中 · 填空题）　设 $f(x)$ 的一个原函数为 $x\ln x$，则 $f'(x)=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**

1. “$x\ln x$ 是 $f(x)$ 的一个原函数”，即 $f(x)=(x\ln x)'=\ln x+1$。
2. 再求导：$f'(x)=\dfrac{1}{x}$。

</details>

**例 3**（难度：高 · 选择题）　下列等式中正确的是（　）

A. $\int f'(x)\,\mathrm{d}x=f(x)$　　B. $\dfrac{\mathrm{d}}{\mathrm{d}x}\left[\int f(x)\,\mathrm{d}x\right]=f(x)$　　C. $\int f'(x)\,\mathrm{d}x=f'(x)+C$　　D. $\mathrm{d}\left[\int f(x)\,\mathrm{d}x\right]=f(x)$

<details>
<summary>点击展开：解析</summary>

**解析**　逐项对照“积分与求导互为逆运算”：

- A 错。先求导再积分，要回到原函数的全体：$\int f'(x)\,\mathrm{d}x=f(x)+C$，漏了 $C$。
- B 对。先积分再求导，正好回到被积函数。
- C 错。$\int f'(x)\,\mathrm{d}x=f(x)+C$，不是 $f'(x)+C$。
- D 错。微分要带 $\mathrm{d}x$：$\mathrm{d}\left[\int f(x)\,\mathrm{d}x\right]=f(x)\,\mathrm{d}x$。

故选 **B**。

</details>

**⚠ 高频失分点**

1. **漏写任意常数 $C$**（例 1）。不定积分是全体原函数，没有 $C$ 只写出了一个原函数。
2. **“原函数”的方向弄反**（例 2）。$F$ 是 $f$ 的原函数，指 $F'=f$；要求 $f$ 就对 $F$ 求导，不是积分。
3. **先积分后求导、先求导后积分混为一谈**（例 3）。口诀：先积后导，还原被积函数；先导后积，多出一个 $C$。

## 五、同类变式题

**变式题**　已知曲线 $y=f(x)$ 上任意一点 $(x,y)$ 处的切线斜率为 $x^{2}$，且曲线经过点 $(1,2)$，则 $f(x)=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：$f'(x)=x^{2}$，积分得 $f(x)=\dfrac{x^{3}}{3}+C$，再代入 $(1,2)$ 定出 $C=\dfrac{5}{3}$。

**答案**：$f(x)=\dfrac{x^{3}}{3}+\dfrac{5}{3}$。

</details>

---

**关联题型**：[3.2 第一类换元法（凑微分）](./02-substitution-first.md)　｜　[3.4 分部积分法](./04-integration-by-parts.md)　｜　切线斜率见 [2.3](../ch02/03-tangent-normal-line.md)
