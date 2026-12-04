---
description: 江苏专转本高数题型 3.4「分部积分法」：常见落点 计算题，常见分值 计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 3.4 分部积分法

> ⭐⭐⭐ ｜ 常见落点：计算题 ｜ 常见分值：计算 8 分

## 一、考情与题型特征

- **常考形式**：计算题，如“求 $\int x e^{x}\,\mathrm{d}x$”“$\int x\ln x\,\mathrm{d}x$”“$\int e^{x}\sin x\,\mathrm{d}x$”；被积函数是两类不同函数的乘积。
- **识别信号**：幂函数乘指数、幂函数乘三角、幂函数乘对数、幂函数乘反三角；指数乘三角。
- **本质**：$\int u\,\mathrm{d}v=uv-\int v\,\mathrm{d}u$，把难积的换成容易积的。选对 $u$（谁求导、谁积分）是关键。

## 二、核心公式与前置定理

**1. 分部积分公式**

$$\int u\,\mathrm{d}v=uv-\int v\,\mathrm{d}u$$

也就是

$$\int u v'\,\mathrm{d}x=uv-\int u'v\,\mathrm{d}x$$

**2. 选 $u$ 的原则：“反、对、幂、指、三”**

被积函数是两类函数之积时，按反三角函数、对数函数、幂函数、指数函数、三角函数的顺序，排在前面的作 $u$（拿去求导），排在后面的凑进 $\mathrm{d}v$（拿去积分）。

| 被积函数类型 | 例子 | $u$ | $\mathrm{d}v$ |
|---|---|---|---|
| 幂 $\times$ 指数 | $x e^{x}$ | $x$ | $e^{x}\mathrm{d}x$ |
| 幂 $\times$ 三角 | $x\cos x$ | $x$ | $\cos x\,\mathrm{d}x$ |
| 幂 $\times$ 对数 | $x\ln x$ | $\ln x$ | $x\,\mathrm{d}x$ |
| 幂 $\times$ 反三角 | $x\arctan x$ | $\arctan x$ | $x\,\mathrm{d}x$ |
| 指数 $\times$ 三角 | $e^{x}\sin x$ | 任选其一 | 另一个 |

**3. 循环型**

指数乘三角：分部积分两次后，会重新出现原来的积分，移项解出即可（见例 3）。两次分部的选择要一致：两次都把指数作 $u$，或者两次都把三角作 $u$。

## 三、实战解题套路

**分部积分（四步）**

1. 按“反、对、幂、指、三”确定 $u$，把剩下的部分写成 $\mathrm{d}v$。
2. 求出 $v$（$v$ 不带常数）和 $\mathrm{d}u$。
3. 套公式 $\int u\,\mathrm{d}v=uv-\int v\,\mathrm{d}u$，新的积分 $\int v\,\mathrm{d}u$ 应当比原来的容易。
4. 新积分若还是分部型，再做一次；若出现循环型，移项解方程。结果带 $C$。

**选填速解**：对结果求导检验。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 计算题）　求 $\int x e^{x}\,\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**　“幂 $\times$ 指数”，幂函数在前，取 $u=x$，$\mathrm{d}v=e^{x}\mathrm{d}x$，则 $\mathrm{d}u=\mathrm{d}x$，$v=e^{x}$：

$$\int x e^{x}\,\mathrm{d}x=x e^{x}-\int e^{x}\,\mathrm{d}x=x e^{x}-e^{x}+C=(x-1)e^{x}+C$$

</details>

**例 2**（难度：中 · 计算题）　求 $\int x\ln x\,\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**　“幂 $\times$ 对数”，对数在前，取 $u=\ln x$，$\mathrm{d}v=x\,\mathrm{d}x$，则 $\mathrm{d}u=\dfrac{\mathrm{d}x}{x}$，$v=\dfrac{x^{2}}{2}$：

$$\int x\ln x\,\mathrm{d}x=\frac{x^{2}}{2}\ln x-\int\frac{x^{2}}{2}\cdot\frac{\mathrm{d}x}{x}=\frac{x^{2}}{2}\ln x-\frac{1}{2}\int x\,\mathrm{d}x=\frac{x^{2}}{2}\ln x-\frac{x^{2}}{4}+C$$

</details>

**例 3**（难度：高 · 计算题）　求 $\int e^{x}\sin x\,\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**　“指数 $\times$ 三角”，两次分部都取 $u=e^{x}$。第一次：$u=e^{x}$，$\mathrm{d}v=\sin x\,\mathrm{d}x$，则 $v=-\cos x$：

$$\int e^{x}\sin x\,\mathrm{d}x=-e^{x}\cos x+\int e^{x}\cos x\,\mathrm{d}x$$

第二次：对 $\int e^{x}\cos x\,\mathrm{d}x$ 再分部，仍取 $u=e^{x}$，$\mathrm{d}v=\cos x\,\mathrm{d}x$，则 $v=\sin x$：

$$\int e^{x}\cos x\,\mathrm{d}x=e^{x}\sin x-\int e^{x}\sin x\,\mathrm{d}x$$

记原积分为 $I$，则

$$I=-e^{x}\cos x+e^{x}\sin x-I,\qquad 2I=e^{x}(\sin x-\cos x)$$

所以

$$\int e^{x}\sin x\,\mathrm{d}x=\frac{e^{x}(\sin x-\cos x)}{2}+C$$

</details>

**⚠ 高频失分点**

1. **$u$ 选反**（例 1、例 2）。$x\ln x$ 若取 $u=x$，会让 $\ln x$ 进入积分，越做越难。记住“反、对、幂、指、三”，排在前面的作 $u$。
2. **公式记成加号**。$\int u\,\mathrm{d}v=uv-\int v\,\mathrm{d}u$，中间是减号；$v$ 不带任意常数。
3. **循环型两次分部的选择不一致**（例 3）。两次必须对同一类函数作 $u$；第一次取 $u=e^{x}$、第二次取 $u=\cos x$，会得到恒等式 $I=I$，解不出结果。移项之后别忘了补上 $C$。

## 五、同类变式题

**变式题**　求 $\int x\arctan x\,\mathrm{d}x$.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：“幂 $\times$ 反三角”，取 $u=\arctan x$，$\mathrm{d}v=x\,\mathrm{d}x$，把 $v$ 取成 $\dfrac{x^{2}+1}{2}$，分部后剩下的积分是 $\int\dfrac{1}{2}\,\mathrm{d}x$。

**答案**：$\dfrac{x^{2}+1}{2}\arctan x-\dfrac{x}{2}+C$。

</details>

---

**关联题型**：[3.2 第一类换元法（凑微分）](./02-substitution-first.md)　｜　[3.8 牛顿-莱布尼茨公式与定积分的换元、分部积分法](./08-definite-integral-methods.md)
