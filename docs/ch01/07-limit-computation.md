---
description: 江苏专转本高数题型 1.7「极限计算大题」：常见落点 计算题，常见分值 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 1.7 极限计算大题

> ⭐⭐⭐ ｜ 常见落点：计算题 ｜ 常见分值：8 分

## 一、考情与题型特征

- **常考形式**：计算题，是极限部分的主力题，属于必拿分的题。
- **识别信号**：“求极限 $\lim\limits_{x\to\cdots}$”。常见未定式：$\dfrac{0}{0}$、$\dfrac{\infty}{\infty}$、$\infty-\infty$、$0\cdot\infty$、$1^{\infty}$。
- **本质**：先化简（等价无穷小、代数变形），再用洛必达法则；评分按步骤给分，中间步骤都有分。

## 二、核心公式与前置定理

**1. 极限四则运算法则**

当 $\lim f(x)$、$\lim g(x)$ 都存在（有限）时：

$$\lim\left[f(x)\pm g(x)\right]=\lim f(x)\pm\lim g(x),\qquad \lim\left[f(x)\,g(x)\right]=\lim f(x)\cdot\lim g(x)$$

$$\lim\frac{f(x)}{g(x)}=\frac{\lim f(x)}{\lim g(x)}\quad\left(\lim g(x)\ne 0\right)$$

**2. 未定式的转化路线**

| 未定式 | 转化手段 |
|---|---|
| $\dfrac{0}{0}$、$\dfrac{\infty}{\infty}$ | 先用等价无穷小化简乘除因式，再用洛必达法则（见 [2.7](../ch02/07-lhopital.md)） |
| $\infty-\infty$ | 通分或有理化，化为 $\dfrac{0}{0}$ 或 $\dfrac{\infty}{\infty}$ |
| $0\cdot\infty$ | 把其中一个因式取倒数移到分母，化为 $\dfrac{0}{0}$ 或 $\dfrac{\infty}{\infty}$ |
| $1^{\infty}$ | 用第二重要极限（见 [1.4](./04-two-important-limits.md)） |

**3. $x\to\infty$ 时的“抓最高次”**

$\dfrac{\infty}{\infty}$ 型的分式，分子、分母同除以最高次幂，低次项全部趋于 $0$。

**4. 换元**

趋势不是 $x\to 0$ 时，令 $t=x-x_0$，把问题化到 $t\to 0$，才能用等价无穷小和重要极限。

## 三、实战解题套路（计算题采分步骤）

- **Step 1 判型化简**：代入极限过程，判断未定式类型；能用等价无穷小替换的乘除因式先替换；能约分的先约分。（采分点：化简正确）
- **Step 2 变形**：不是 $\dfrac{0}{0}$、$\dfrac{\infty}{\infty}$ 型的，先转化（$\infty-\infty$ 通分或有理化，$0\cdot\infty$ 取倒数）。（采分点：类型转化）
- **Step 3 洛必达**：每次使用前确认仍是 $\dfrac{0}{0}$ 或 $\dfrac{\infty}{\infty}$；分子、分母**分别求导**。（采分点：求导正确）
- **Step 4 得出结果**：化简后代入；若出现“非零常数除以 $0$”，直接写无穷大，并注意分母的符号。（采分点：结论）

选填题速解见 [1.4](./04-two-important-limits.md)、[1.5](./05-equivalent-infinitesimal.md)：能用等价替换或重要极限一步出结果的，不要动用洛必达法则。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 计算题）　求 $\lim\limits_{x\to 0}\dfrac{1-\cos 2x}{x\sin x}$。

<details>
<summary>点击展开：解析</summary>

**解析**　代入 $x=0$，分子、分母都是 $0$，是 $\dfrac{0}{0}$ 型。分子、分母都是“整体”，直接等价替换：$1-\cos 2x\sim\dfrac{(2x)^{2}}{2}=2x^{2}$，$\sin x\sim x$。

$$\lim_{x\to 0}\frac{1-\cos 2x}{x\sin x}=\lim_{x\to 0}\frac{2x^{2}}{x\cdot x}=2$$

</details>

**例 2**（难度：中 · 计算题）　求 $\lim\limits_{x\to 0}\dfrac{x-\sin x}{x^{2}\ln(1+x)}$。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 判型：代入 $x=0$，分子、分母都是 $0$，是 $\dfrac{0}{0}$ 型。
2. 化简分母：$x^{2}\ln(1+x)$ 是乘积结构，$\ln(1+x)\sim x$，故 $x^{2}\ln(1+x)\sim x^{3}$，于是原式化为

   $$\lim_{x\to 0}\frac{x-\sin x}{x^{3}}$$

3. 分子是减法，不能替换（把 $\sin x$ 换成 $x$ 会让分子变成 $0$）。用洛必达法则：

   $$\lim_{x\to 0}\frac{x-\sin x}{x^{3}}=\lim_{x\to 0}\frac{1-\cos x}{3x^{2}}$$

4. 再化简：$1-\cos x\sim\dfrac{x^{2}}{2}$，所以

   $$\lim_{x\to 0}\frac{1-\cos x}{3x^{2}}=\lim_{x\to 0}\frac{\dfrac{x^{2}}{2}}{3x^{2}}=\frac{1}{6}$$

</details>

**例 3**（难度：高 · 计算题）　求 $\lim\limits_{x\to 0}\left(\dfrac{1}{x}-\dfrac{1}{e^{x}-1}\right)$。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 判型：$x\to 0$ 时两项都趋于无穷大，是 $\infty-\infty$ 型。两项各自的极限都不存在，不能分开算，先通分化为 $\dfrac{0}{0}$ 型：

   $$\frac{1}{x}-\frac{1}{e^{x}-1}=\frac{e^{x}-1-x}{x\left(e^{x}-1\right)}$$

2. 化简分母：$e^{x}-1\sim x$，所以 $x\left(e^{x}-1\right)\sim x^{2}$，原式化为

   $$\lim_{x\to 0}\frac{e^{x}-1-x}{x^{2}}$$

3. 分子是加减结构，不能替换（把 $e^{x}-1$ 换成 $x$ 会让分子变成 $0$）。用洛必达法则：

   $$\lim_{x\to 0}\frac{e^{x}-1-x}{x^{2}}=\lim_{x\to 0}\frac{e^{x}-1}{2x}=\lim_{x\to 0}\frac{x}{2x}=\frac{1}{2}$$

</details>

**⚠ 高频失分点**

1. **对加减项用等价替换**（例 2、例 3）。把 $\sin x$ 换成 $x$、把 $e^{x}-1$ 换成 $x$，分子得 $0$，就以为极限是 $0$。例 2 的正确答案是 $\dfrac{1}{6}$，例 3 是 $\dfrac{1}{2}$。
2. **洛必达法则用错**。没验证类型就使用；把“分子、分母分别求导”错算成“商的导数”；求导后不化简就继续求导，计算量翻倍还容易错。
3. **$\infty-\infty$ 型直接拆开分别求极限**（例 3）。极限四则运算法则要求各部分的极限都存在，而 $\lim\dfrac{1}{x}$、$\lim\dfrac{1}{e^{x}-1}$ 都不存在，必须先通分。

## 五、同类变式题

**变式题**　求 $\lim\limits_{x\to+\infty}\left(\sqrt{x^{2}+3x}-x\right)$。

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：$\infty-\infty$ 型，分子有理化，得 $\dfrac{3x}{\sqrt{x^{2}+3x}+x}$，分子、分母同除以 $x$。

**答案**：$\dfrac{3}{2}$。

</details>

---

**关联题型**：[1.4 两个重要极限](./04-two-important-limits.md)　｜　[1.5 等价无穷小替换求极限](./05-equivalent-infinitesimal.md)　｜　洛必达法则详见 [2.7](../ch02/07-lhopital.md)
