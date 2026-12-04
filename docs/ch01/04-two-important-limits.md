---
description: 江苏专转本高数题型 1.4「两个重要极限」：常见落点 选择题、填空题；也常作为计算题中的一步，常见分值 4 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 1.4 两个重要极限

> ⭐⭐⭐ ｜ 常见落点：选择题、填空题；也常作为计算题中的一步 ｜ 常见分值：4 分

## 一、考情与题型特征

- **常考形式**：填空题直接求一个极限；选择题判断极限值；计算题中作为化简的一步。
- **识别信号**：
  - 第一重要极限：$x\to 0$ 的 $\dfrac{0}{0}$ 型，式中出现 $\sin$、$\tan$、$\arcsin$ 与自变量的一次式。
  - 第二重要极限：幂指函数 $[u(x)]^{v(x)}$，底数趋于 $1$、指数趋于 $\infty$（即 $1^{\infty}$ 型）。
- **本质**：认准结构“$\dfrac{\sin\square}{\square}$”和“$(1+\square)^{\frac{1}{\square}}$”，把题目往结构上凑。

## 二、核心公式与前置定理

**1. 第一重要极限**

$$\lim_{x\to 0}\frac{\sin x}{x}=1$$

推广形式（方框代表同一个无穷小量）：

$$\lim_{\square\to 0}\frac{\sin\square}{\square}=1$$

由它可得到：$\lim\limits_{x\to 0}\dfrac{\tan x}{x}=1$，$\lim\limits_{x\to 0}\dfrac{\arcsin x}{x}=1$，$\lim\limits_{x\to 0}\dfrac{1-\cos x}{x^{2}}=\dfrac{1}{2}$。

**2. 第二重要极限**

$$\lim_{x\to\infty}\left(1+\frac{1}{x}\right)^{x}=e,\qquad \lim_{x\to 0}(1+x)^{\frac{1}{x}}=e,\qquad \lim_{n\to\infty}\left(1+\frac{1}{n}\right)^{n}=e$$

**3. $1^{\infty}$ 型速算公式**

若 $\alpha(x)\to 0$，$\beta(x)\to\infty$，且 $\alpha(x)\beta(x)\to A$，则

$$\lim\left[1+\alpha(x)\right]^{\beta(x)}=e^{A}$$

依据：$[1+\alpha(x)]^{\beta(x)}=e^{\beta(x)\ln[1+\alpha(x)]}$，而 $\ln[1+\alpha(x)]\sim\alpha(x)$（等价无穷小，见 [1.5](./05-equivalent-infinitesimal.md)）。

## 三、实战解题套路

**第一重要极限（凑方框）**

1. 确认是 $\dfrac{0}{0}$ 型，且“方框”趋于 $0$。若 $x$ 不趋于 $0$（如 $x\to\pi$），先换元 $t=x-x_0$。
2. 把分子、分母凑成同一个方框：$\dfrac{\sin\square}{\square}$ 或 $\dfrac{\square}{\sin\square}$。
3. 多出来的系数提出来，单独相乘除。

**$1^{\infty}$ 型（三步出 $e^{A}$）**

1. 判型：底数趋于 $1$、指数趋于 $\infty$，两者缺一不可。
2. 把底数写成 $1+\alpha(x)$，即 $\alpha(x)=$ 底数 $-1$。
3. 求 $A=\lim\alpha(x)\cdot\beta(x)$（$\beta$ 为指数），答案写 $e^{A}$。

**选填速解**

- 口诀“底数减 $1$，乘以指数”。
- 现成结论：$\lim\limits_{x\to\infty}\left(\dfrac{x+a}{x+b}\right)^{x}=e^{a-b}$。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　$\lim\limits_{x\to 0}\dfrac{\sin 3x}{\tan 2x}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　$\dfrac{0}{0}$ 型。分子、分母各自凑成“方框一致”的形式：

$$\lim_{x\to 0}\frac{\sin 3x}{\tan 2x}=\lim_{x\to 0}\frac{\dfrac{\sin 3x}{3x}\cdot 3x}{\dfrac{\tan 2x}{2x}\cdot 2x}=\frac{3}{2}$$

</details>

**例 2**（难度：中 · 填空题）　$\lim\limits_{x\to\infty}\left(\dfrac{x+2}{x-1}\right)^{x}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 判型：底数 $\dfrac{x+2}{x-1}\to 1$，指数 $x\to\infty$，是 $1^{\infty}$ 型。
2. 底数减 $1$：

   $$\frac{x+2}{x-1}-1=\frac{3}{x-1}$$

3. 乘以指数：

   $$\frac{3}{x-1}\cdot x=\frac{3x}{x-1}\to 3$$

4. 所以原式 $=e^{3}$。

需要写过程时，用第二重要极限的规范写法：

$$\lim_{x\to\infty}\left(\frac{x+2}{x-1}\right)^{x}=\lim_{x\to\infty}\left[\left(1+\frac{3}{x-1}\right)^{\frac{x-1}{3}}\right]^{\frac{3x}{x-1}}=e^{3}$$

</details>

**例 3**（难度：高 · 填空题）　已知 $\lim\limits_{x\to\infty}\left(\dfrac{x+c}{x-c}\right)^{x}=4$，则 $c=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　反向题：先用 $c$ 表示左边的极限（$1^{\infty}$ 型），再解方程。

1. 底数减 $1$：

   $$\frac{x+c}{x-c}-1=\frac{2c}{x-c}$$

2. 乘以指数：

   $$\frac{2c}{x-c}\cdot x=\frac{2cx}{x-c}\to 2c$$

3. 所以左边 $=e^{2c}$。
4. 由 $e^{2c}=4$ 得 $2c=\ln 4$，所以 $c=\dfrac{\ln 4}{2}=\ln 2$。

</details>

**⚠ 高频失分点**

1. **忽略第一重要极限的前提**。$\lim\limits_{x\to 0}\dfrac{\sin x}{x}=1$ 要求 $x\to 0$；当 $x\to\infty$ 时 $\dfrac{\sin x}{x}$ 是“有界函数 $\times$ 无穷小”，极限是 $0$，不是 $1$。
2. **$1^{\infty}$ 型的符号出错**。“底数减 $1$”时分子的符号不能丢：$\left(\dfrac{x-2}{x+1}\right)^{x}$ 的“底数减 $1$”是 $-\dfrac{3}{x+1}$，乘以 $x$ 得 $-3$，结果是 $e^{-3}$，不是 $e^{3}$。
3. **反向题丢掉指数上的系数**（例 3）。$e^{2c}=4$ 应解得 $c=\ln 2$；把 $2c$ 当成 $c$，就会错写成 $\ln 4$。

## 五、同类变式题

**变式题**　$\lim\limits_{x\to\pi}\dfrac{\sin x}{x-\pi}=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：这里 $x\to\pi$ 而不是 $0$，令 $t=x-\pi$，则 $\sin x=-\sin t$，再凑第一重要极限。

**答案**：$-1$。$\lim\limits_{t\to 0}\dfrac{-\sin t}{t}=-1$。

</details>

---

**关联题型**：[1.5 等价无穷小替换求极限](./05-equivalent-infinitesimal.md)　｜　[1.7 极限计算大题](./07-limit-computation.md)
