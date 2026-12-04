---
description: 江苏专转本高数题型 3.3「第二类换元法：三角代换与根式代换」：常见落点 计算题，常见分值 计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 3.3 第二类换元法：三角代换与根式代换

> ⭐⭐ ｜ 常见落点：计算题 ｜ 常见分值：计算 8 分

## 一、考情与题型特征

- **常考形式**：计算题，被积函数含根式 $\sqrt{a^{2}-x^{2}}$、$\sqrt{a^{2}+x^{2}}$、$\sqrt{x^{2}-a^{2}}$ 或 $\sqrt[n]{ax+b}$。
- **识别信号**：根号下是“平方项的代数和”（用三角代换），或根号下是一次式（用根式代换）。
- **本质**：引入新变量 $t$，让 $x=\varphi(t)$，把根号去掉，化为关于 $t$ 的积分。

## 二、核心公式与前置定理

**1. 第二类换元法**

设 $x=\varphi(t)$ 单调、可导，且 $\varphi'(t)\ne 0$，则

$$\int f(x)\,\mathrm{d}x=\int f[\varphi(t)]\varphi'(t)\,\mathrm{d}t$$

算出关于 $t$ 的结果后，要换回 $x$。

**2. 三种三角代换**

| 被积函数含 | 代换 | 去根号的结果 |
|---|---|---|
| $\sqrt{a^{2}-x^{2}}$ | $x=a\sin t$，$t\in\left(-\dfrac{\pi}{2},\dfrac{\pi}{2}\right)$ | $\sqrt{a^{2}-x^{2}}=a\cos t$ |
| $\sqrt{a^{2}+x^{2}}$ | $x=a\tan t$，$t\in\left(-\dfrac{\pi}{2},\dfrac{\pi}{2}\right)$ | $\sqrt{a^{2}+x^{2}}=a\sec t$ |
| $\sqrt{x^{2}-a^{2}}$ | $x=a\sec t$，$t\in\left(0,\dfrac{\pi}{2}\right)$ | $\sqrt{x^{2}-a^{2}}=a\tan t$ |

**3. 根式代换**

被积函数含 $\sqrt[n]{ax+b}$：令 $t=\sqrt[n]{ax+b}$，即 $x=\dfrac{t^{n}-b}{a}$，直接去掉根号。

**4. 回代：辅助直角三角形**

换回 $x$ 时，画一个直角三角形。例如由 $x=a\sin t$ 知“对边为 $x$，斜边为 $a$”，则邻边为 $\sqrt{a^{2}-x^{2}}$，$\cos t$、$\tan t$ 都能从三角形里读出来。

## 三、实战解题套路

**三角代换（五步）**

1. 按根号的形式选择代换，写出 $x=\varphi(t)$ 和 $\mathrm{d}x=\varphi'(t)\,\mathrm{d}t$。
2. 把根号化成关于 $t$ 的表达式（利用 $\sin^{2}t+\cos^{2}t=1$ 或 $1+\tan^{2}t=\sec^{2}t$）。
3. 计算关于 $t$ 的积分（常要用倍角公式降幂）。
4. 用辅助直角三角形把 $t$ 的函数换回 $x$ 的函数。
5. 结果带 $C$；可以对结果求导检验。

**根式代换（三步）**

1. 令 $t=\sqrt[n]{ax+b}$，解出 $x$，写出 $\mathrm{d}x$。
2. 代入化简，得到关于 $t$ 的有理函数积分。
3. 积分后把 $t$ 换回 $\sqrt[n]{ax+b}$。

**选填速解**：$\int\dfrac{\mathrm{d}x}{\sqrt{a^{2}-x^{2}}}=\arcsin\dfrac{x}{a}+C$ 这类结果本身已是基本公式，不必再代换。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 计算题）　求 $\int\dfrac{\mathrm{d}x}{1+\sqrt{x}}$.

<details>
<summary>点击展开：解析</summary>

**解析**　令 $t=\sqrt{x}$，则 $x=t^{2}$（$t\ge 0$），$\mathrm{d}x=2t\,\mathrm{d}t$：

$$\int\frac{\mathrm{d}x}{1+\sqrt{x}}=\int\frac{2t}{1+t}\,\mathrm{d}t=2\int\frac{(1+t)-1}{1+t}\,\mathrm{d}t=2\int\left(1-\frac{1}{1+t}\right)\mathrm{d}t=2t-2\ln(1+t)+C$$

把 $t=\sqrt{x}$ 代回：

$$\int\frac{\mathrm{d}x}{1+\sqrt{x}}=2\sqrt{x}-2\ln\left(1+\sqrt{x}\right)+C$$

</details>

**例 2**（难度：中 · 计算题）　求 $\int\sqrt{4-x^{2}}\,\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**　含 $\sqrt{a^{2}-x^{2}}$（$a=2$）。令 $x=2\sin t$，$t\in\left[-\dfrac{\pi}{2},\dfrac{\pi}{2}\right]$，则 $\mathrm{d}x=2\cos t\,\mathrm{d}t$，$\sqrt{4-x^{2}}=2\cos t$：

$$\int\sqrt{4-x^{2}}\,\mathrm{d}x=\int 2\cos t\cdot 2\cos t\,\mathrm{d}t=4\int\cos^{2}t\,\mathrm{d}t=4\int\frac{1+\cos 2t}{2}\,\mathrm{d}t=2t+\sin 2t+C$$

回代：$\sin t=\dfrac{x}{2}$，$t=\arcsin\dfrac{x}{2}$，$\cos t=\dfrac{\sqrt{4-x^{2}}}{2}$，所以 $\sin 2t=2\sin t\cos t=\dfrac{x\sqrt{4-x^{2}}}{2}$。于是

$$\int\sqrt{4-x^{2}}\,\mathrm{d}x=2\arcsin\frac{x}{2}+\frac{x}{2}\sqrt{4-x^{2}}+C$$

</details>

**例 3**（难度：高 · 计算题）　求 $\int\dfrac{\mathrm{d}x}{x^{2}\sqrt{1+x^{2}}}$.

<details>
<summary>点击展开：解析</summary>

**解析**　含 $\sqrt{a^{2}+x^{2}}$（$a=1$）。令 $x=\tan t$，$t\in\left(0,\dfrac{\pi}{2}\right)$（以 $x>0$ 为例），则 $\mathrm{d}x=\sec^{2}t\,\mathrm{d}t$，$\sqrt{1+x^{2}}=\sec t$：

$$\int\frac{\mathrm{d}x}{x^{2}\sqrt{1+x^{2}}}=\int\frac{\sec^{2}t\,\mathrm{d}t}{\tan^{2}t\,\sec t}=\int\frac{\sec t}{\tan^{2}t}\,\mathrm{d}t=\int\frac{\cos t}{\sin^{2}t}\,\mathrm{d}t=-\frac{1}{\sin t}+C$$

回代：$\tan t=x$，即对边为 $x$、邻边为 $1$，斜边为 $\sqrt{1+x^{2}}$，所以 $\sin t=\dfrac{x}{\sqrt{1+x^{2}}}$。于是

$$\int\frac{\mathrm{d}x}{x^{2}\sqrt{1+x^{2}}}=-\frac{\sqrt{1+x^{2}}}{x}+C$$

</details>

**⚠ 高频失分点**

1. **代换选错**（例 2、例 3）。$\sqrt{a^{2}-x^{2}}$ 用 $x=a\sin t$，$\sqrt{a^{2}+x^{2}}$ 用 $x=a\tan t$；选错了根号去不掉。
2. **忘记换 $\mathrm{d}x$**（例 1、例 2）。令 $x=\varphi(t)$ 之后，$\mathrm{d}x=\varphi'(t)\,\mathrm{d}t$；只换被积函数、不换 $\mathrm{d}x$ 是最常见的错误。
3. **回代出错**（例 3）。换回 $x$ 时借助辅助直角三角形，不要硬套三角恒等式；$t$ 的范围要选能保证 $\varphi'(t)\ne 0$、去掉根号后不出现负号的那一段。

## 五、同类变式题

**变式题**　求 $\int\dfrac{\mathrm{d}x}{\sqrt{x^{2}-1}}$（$x>1$）.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：含 $\sqrt{x^{2}-a^{2}}$（$a=1$），令 $x=\sec t$，则 $\sqrt{x^{2}-1}=\tan t$，$\mathrm{d}x=\sec t\tan t\,\mathrm{d}t$，积分化为 $\int\sec t\,\mathrm{d}t$。

**答案**：$\ln\left|x+\sqrt{x^{2}-1}\right|+C$。

</details>

---

**关联题型**：[3.2 第一类换元法（凑微分）](./02-substitution-first.md)　｜　[3.8 牛顿-莱布尼茨公式与定积分的换元、分部积分法](./08-definite-integral-methods.md)
