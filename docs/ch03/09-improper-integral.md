---
description: 江苏专转本高数题型 3.9「无穷限反常积分」：常见落点 选择题、填空题、计算题，常见分值 选填 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 3.9 无穷限反常积分

> ⭐⭐⭐ ｜ 常见落点：选择题、填空题、计算题 ｜ 常见分值：选填 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题“计算 $\int_{a}^{+\infty}$”“判断敛散性”；选择题考 $p$-积分的敛散条件。
- **识别信号**：积分限出现 $+\infty$ 或 $-\infty$。
- **本质**：反常积分是“定积分加极限”：先算变上限（或变下限）的定积分，再对上限（或下限）取极限。极限存在则收敛，否则发散。

## 二、核心公式与前置定理

**1. 定义**

$$\int_{a}^{+\infty}f(x)\,\mathrm{d}x=\lim_{b\to+\infty}\int_{a}^{b}f(x)\,\mathrm{d}x,\qquad \int_{-\infty}^{b}f(x)\,\mathrm{d}x=\lim_{a\to-\infty}\int_{a}^{b}f(x)\,\mathrm{d}x$$

极限存在叫收敛，极限值就是反常积分的值；极限不存在叫发散。

**2. 区间 $(-\infty,+\infty)$ 上的反常积分**

$$\int_{-\infty}^{+\infty}f(x)\,\mathrm{d}x=\int_{-\infty}^{c}f(x)\,\mathrm{d}x+\int_{c}^{+\infty}f(x)\,\mathrm{d}x$$

右边的两个反常积分都收敛时，左边才收敛；有一个发散，左边就发散。

**3. 两个重要结论**

- $p$-积分：$\int_{1}^{+\infty}\dfrac{\mathrm{d}x}{x^{p}}$ 当 $p>1$ 时收敛，当 $p\le 1$ 时发散。
- $\int_{0}^{+\infty}e^{-ax}\,\mathrm{d}x=\dfrac{1}{a}$（$a>0$）。

**4. 奇偶性要慎用**

对称区间 $(-\infty,+\infty)$ 上的反常积分，必须先拆成两半、各自收敛之后，才能用奇偶性。

## 三、实战解题套路

**计算无穷限反常积分（三步）**

1. 先算变上限的定积分 $F(b)-F(a)$（变下限同理）。
2. 对 $b\to+\infty$ 取极限。
3. 极限是有限数：收敛，写出积分值；极限是无穷大或不存在：发散。

**判断敛散性（选择、填空）**

- 能看出是 $p$-积分或 $e^{-ax}$ 型的，直接套结论。
- 判断区间 $(-\infty,+\infty)$ 上的积分：任取一点 $c$（通常取 $0$）拆成两半，分别判断。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　$\int_{1}^{+\infty}\dfrac{\mathrm{d}x}{x^{2}}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**

$$\int_{1}^{+\infty}\frac{\mathrm{d}x}{x^{2}}=\lim_{b\to+\infty}\int_{1}^{b}\frac{\mathrm{d}x}{x^{2}}=\lim_{b\to+\infty}\left[-\frac{1}{x}\right]_{1}^{b}=\lim_{b\to+\infty}\left(1-\frac{1}{b}\right)=1$$

</details>

**例 2**（难度：中 · 计算题）　计算 $\int_{0}^{+\infty}x e^{-x}\,\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 先算变上限的定积分，用分部积分法（取 $u=x$，$\mathrm{d}v=e^{-x}\mathrm{d}x$）：

   $$\int_{0}^{b}x e^{-x}\,\mathrm{d}x=\left[-x e^{-x}\right]_{0}^{b}+\int_{0}^{b}e^{-x}\,\mathrm{d}x=-b e^{-b}+\left[-e^{-x}\right]_{0}^{b}=1-b e^{-b}-e^{-b}$$

2. 取极限：$b\to+\infty$ 时 $b e^{-b}\to 0$，$e^{-b}\to 0$，所以

   $$\int_{0}^{+\infty}x e^{-x}\,\mathrm{d}x=\lim_{b\to+\infty}\left(1-b e^{-b}-e^{-b}\right)=1$$

</details>

**例 3**（难度：高 · 填空题）　反常积分 $\int_{-\infty}^{+\infty}\dfrac{2x}{1+x^{2}}\,\mathrm{d}x$　　　（填“收敛”或“发散”）.

<details>
<summary>点击展开：解析</summary>

**解析**　被积函数是奇函数，但积分区间是无穷区间，不能直接写 $0$。以 $0$ 为分点拆成两半：

$$\int_{0}^{+\infty}\frac{2x}{1+x^{2}}\,\mathrm{d}x=\lim_{b\to+\infty}\left[\ln\left(1+x^{2}\right)\right]_{0}^{b}=\lim_{b\to+\infty}\ln\left(1+b^{2}\right)=+\infty$$

右半部分发散，所以原反常积分发散。

</details>

**⚠ 高频失分点**

1. **在无穷区间上直接用奇偶性**（例 3）。看到被积函数是奇函数就写 $0$，是反常积分中最常见的错误；必须拆成两半，都收敛才能合并。
2. **忘记取极限**。反常积分的值是变上限积分的极限；写出变上限积分的结果就停笔，还没有完成。
3. **$p$-积分的临界值记错**。$\int_{1}^{+\infty}\dfrac{\mathrm{d}x}{x^{p}}$ 在 $p>1$ 时收敛，$p\le 1$ 时发散；$p=1$ 时 $\int_{1}^{b}\dfrac{\mathrm{d}x}{x}=\ln b\to+\infty$，发散。

## 五、同类变式题

**变式题**　$\int_{0}^{+\infty}\dfrac{\mathrm{d}x}{1+x^{2}}=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：$\left[\arctan x\right]_{0}^{b}=\arctan b$，令 $b\to+\infty$ 取极限。

**答案**：$\dfrac{\pi}{2}$。

</details>

---

**关联题型**：[3.4 分部积分法](./04-integration-by-parts.md)　｜　[3.8 牛顿-莱布尼茨公式与定积分的换元、分部积分法](./08-definite-integral-methods.md)
