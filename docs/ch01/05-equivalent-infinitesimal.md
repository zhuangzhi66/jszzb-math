---
description: 江苏专转本高数题型 1.5「等价无穷小替换求极限」：常见落点 选择题、填空题；计算题中几乎必用的化简手段，常见分值 选填 4 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 1.5 等价无穷小替换求极限

> ⭐⭐⭐ ｜ 常见落点：选择题、填空题；计算题中几乎必用的化简手段 ｜ 常见分值：选填 4 分

## 一、考情与题型特征

- **常考形式**：填空题直接求极限；选择题判断无穷小的阶（与 1.6 联动）；计算题中作为第一步化简。
- **识别信号**：$\dfrac{0}{0}$ 型，趋势是 $x\to 0$（或其他使“方框”趋于 $0$ 的趋势），式中出现 $\sin$、$\tan$、$\ln(1+x)$、$e^{x}-1$、$1-\cos x$、$\sqrt[n]{1+x}-1$ 等。
- **本质**：背熟等价表；分清“能换”（乘除的整个因式）和“不能换”（加减中的某一项）。

## 二、核心公式与前置定理

**1. 常用等价无穷小**（$x\to 0$）

$$x\sim\sin x\sim\tan x\sim\arcsin x\sim\arctan x$$

$$1-\cos x\sim\frac{x^{2}}{2},\qquad e^{x}-1\sim x,\qquad a^{x}-1\sim x\ln a$$

$$\ln(1+x)\sim x,\qquad \log_a(1+x)\sim\frac{x}{\ln a},\qquad (1+x)^{\alpha}-1\sim\alpha x$$

最后一式的特例：$\sqrt{1+x}-1\sim\dfrac{x}{2}$，$\sqrt[n]{1+x}-1\sim\dfrac{x}{n}$。

**2. 复合推广**

把 $x$ 整体换成趋于 $0$ 的 $u(x)$ 即可。例如 $u(x)\to 0$ 时：$e^{u(x)}-1\sim u(x)$，$\ln[1+u(x)]\sim u(x)$，$1-\cos u(x)\sim\dfrac{u^{2}(x)}{2}$。

**3. 替换定理（乘除）**

设 $\alpha\sim\alpha'$，$\beta\sim\beta'$，且 $\lim\dfrac{\alpha'}{\beta'}$ 存在（或为无穷大），则

$$\lim\frac{\alpha}{\beta}=\lim\frac{\alpha'}{\beta'}$$

## 三、实战解题套路

**四步法**

1. 判型：确认是 $\dfrac{0}{0}$ 型（或 $0\cdot\infty$ 型）。
2. 化标准形：把每个因式凑成等价表中的样子（换元、提系数、有理化、通分）。
3. 替换：只换乘、除的**整个因式**。加减的两项，先用恒等变形（提公因式、通分、平方差）化成乘除结构再换。
4. 约分，得出结果。

**选填速解**

“数阶数、比系数”：把每个因式写成 $c\cdot x^{k}$，极限就等于分子各因式的系数之积除以分母各因式的系数之积（阶数相同时）。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　$\lim\limits_{x\to 0}\dfrac{\left(e^{x}-1\right)\sin 2x}{x\ln(1+3x)}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　$\dfrac{0}{0}$ 型。分子、分母都是乘积结构，每个因式整体替换：$e^{x}-1\sim x$，$\sin 2x\sim 2x$，$\ln(1+3x)\sim 3x$。

$$\lim_{x\to 0}\frac{\left(e^{x}-1\right)\sin 2x}{x\ln(1+3x)}=\lim_{x\to 0}\frac{x\cdot 2x}{x\cdot 3x}=\frac{2}{3}$$

</details>

**例 2**（难度：中 · 填空题）　$\lim\limits_{x\to 0}\dfrac{\sqrt{1+x^{2}}-1}{1-\cos x}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　式中的“方框”是 $x^{2}$ 而不是 $x$，要用复合推广的形式：$\sqrt{1+x^{2}}-1\sim\dfrac{x^{2}}{2}$，$1-\cos x\sim\dfrac{x^{2}}{2}$。

$$\lim_{x\to 0}\frac{\sqrt{1+x^{2}}-1}{1-\cos x}=\lim_{x\to 0}\frac{\dfrac{x^{2}}{2}}{\dfrac{x^{2}}{2}}=1$$

</details>

**例 3**（难度：高 · 计算题）　求 $\lim\limits_{x\to 0}\dfrac{\tan x-\sin x}{x^{3}}$。

<details>
<summary>点击展开：解析</summary>

**解析**

分子是减法，不能把 $\tan x$、$\sin x$ 各自换成 $x$（那样分子变成 $0$）。先恒等变形，化成乘积：

$$\tan x-\sin x=\tan x\,(1-\cos x)$$

此时是乘积结构，可以整体替换：$\tan x\sim x$，$1-\cos x\sim\dfrac{x^{2}}{2}$，所以

$$\lim_{x\to 0}\frac{\tan x-\sin x}{x^{3}}=\lim_{x\to 0}\frac{x\cdot\dfrac{x^{2}}{2}}{x^{3}}=\frac{1}{2}$$

</details>

**⚠ 高频失分点**

1. **加减法中乱替换**（例 3）。把 $\tan x-\sin x$ 写成 $x-x=0$，从而得出“极限为 $0$”的错误结论。记住：乘除可换，加减先变形。
2. **忽略“方框趋于 $0$”的前提**。趋势不是 $x\to 0$ 时，要先凑出新方框。例如 $x\to 1$ 时，$\ln x=\ln[1+(x-1)]\sim x-1$，而不是 $\sim x$。
3. **复合形式套错系数**（例 2）。$\sqrt{1+x^{2}}-1$ 中的方框是 $x^{2}$，等价于 $\dfrac{x^{2}}{2}$，而不是 $\dfrac{x}{2}$。

## 五、同类变式题

**变式题**　$\lim\limits_{x\to 1}\dfrac{\ln x}{x^{2}-1}=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：令 $t=x-1\to 0$，则 $\ln x\sim t$，$x^{2}-1=(x-1)(x+1)\sim 2t$。

**答案**：$\dfrac{1}{2}$。

</details>

---

**关联题型**：[1.6 无穷小的比较与阶的确定](./06-infinitesimal-order.md)　｜　[1.7 极限计算大题](./07-limit-computation.md)
