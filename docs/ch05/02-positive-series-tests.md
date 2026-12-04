---
description: 江苏专转本高数题型 5.2「正项级数的审敛法：比较审敛法与比值审敛法」：常见落点 选择题、填空题，常见分值 4 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 5.2 正项级数的审敛法：比较审敛法与比值审敛法

> ⭐⭐⭐ ｜ 常见落点：选择题、填空题 ｜ 常见分值：4 分

## 一、考情与题型特征

- **常考形式**：选择题“下列级数中收敛（发散）的是”；填空题“判断级数的敛散性”“级数收敛时参数的取值范围”。5.4 判绝对收敛时，判绝对值级数用的也是本页的方法。
- **识别信号**：通项在 $n\ge 1$ 时恒非负，如 $\dfrac{1}{n^{p}}$、$\dfrac{n+1}{n^{3}+n}$、$\sin\dfrac{1}{n}$、$\dfrac{n!}{2^{n}}$、$\dfrac{a^{n}}{n^{2}}$；问“敛散性”。
- **本质**：正项级数的部分和单调递增，有上界就收敛、无上界就发散。审敛法就是拿它和 p-级数、几何级数比大小（比较法），或者看相邻两项比值的极限（比值法）。

## 二、核心公式与前置定理

**1. 正项级数**

各项非负（$u_n\ge 0$）的级数称为正项级数。它的部分和数列单调递增，所以部分和有上界时收敛，无上界时发散（发散时 $S_n\to+\infty$）。这是两个审敛法的依据。

**2. 比较审敛法**

设 $\sum\limits_{n=1}^{\infty}u_n$、$\sum\limits_{n=1}^{\infty}v_n$ 都是正项级数，且从某一项起 $u_n\le v_n$，那么

- 若 $\sum\limits_{n=1}^{\infty}v_n$ 收敛，则 $\sum\limits_{n=1}^{\infty}u_n$ 收敛；
- 若 $\sum\limits_{n=1}^{\infty}u_n$ 发散，则 $\sum\limits_{n=1}^{\infty}v_n$ 发散。

记法：要证收敛，找一个收敛的“大级数”压住它；要证发散，找一个发散的“小级数”垫底。方向别用反：大级数发散、小级数收敛，都说明不了问题。

**比较审敛法的极限形式（更常用）**：设 $u_n\ge 0$、$v_n>0$，若

$$\lim\limits_{n\to\infty}\dfrac{u_n}{v_n}=l$$

则当 $0<l<+\infty$ 时，两个级数敛散性相同；当 $l=0$ 且 $\sum\limits_{n=1}^{\infty}v_n$ 收敛时，$\sum\limits_{n=1}^{\infty}u_n$ 收敛；当 $l=+\infty$ 且 $\sum\limits_{n=1}^{\infty}v_n$ 发散时，$\sum\limits_{n=1}^{\infty}u_n$ 发散。

实战中取 $v_n=\dfrac{1}{n^{p}}$：算 $\lim\limits_{n\to\infty}\dfrac{u_n}{\dfrac{1}{n^{p}}}$，结果是非零有限数，$\sum\limits_{n=1}^{\infty}u_n$ 就与 p-级数 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n^{p}}$ 同敛散。

**3. 常用的比较标尺**（$n\to\infty$ 时的等价关系，见 [1.5](../ch01/05-equivalent-infinitesimal.md)）

| 通项 $u_n$ | 与之同阶的 $\dfrac{c}{n^{p}}$ | $\sum\limits_{n=1}^{\infty}u_n$ 的敛散性 |
|---|---|---|
| $\sin\dfrac{1}{n}$、$\tan\dfrac{1}{n}$、$\ln\left(1+\dfrac{1}{n}\right)$ | $\dfrac{1}{n}$ | 发散 |
| $\dfrac{1}{\sqrt{n(n+1)}}$ | $\dfrac{1}{n}$ | 发散 |
| $\sqrt{n+1}-\sqrt{n}$ | $\dfrac{1}{2\sqrt{n}}$ | 发散 |
| $\dfrac{1}{n\sqrt{n+1}}$ | $\dfrac{1}{n^{3/2}}$ | 收敛 |
| $1-\cos\dfrac{1}{n}$ | $\dfrac{1}{2n^{2}}$ | 收敛 |

**4. 分子、分母都是 $n$ 的幂（或根式）时看次数**

$\dfrac{n^{\alpha}}{n^{\beta}+c}$（$\beta>\alpha\ge 0$，$c>0$）与 $\dfrac{1}{n^{\beta-\alpha}}$ 同阶，所以 $\beta-\alpha>1$ 时收敛，$\beta-\alpha\le 1$ 时发散。即：**分母的次数减去分子的次数大于 $1$ 就收敛，否则发散**。根式按分数次幂算，如 $\sqrt{n(n+1)}$、$\sqrt{n^{2}+1}$ 都与 $n$ 同阶，$\sqrt{n^{3}+1}$ 与 $n^{3/2}$ 同阶。

**5. 比值审敛法**

设 $\sum\limits_{n=1}^{\infty}u_n$ 是正项级数，若

$$\lim\limits_{n\to\infty}\dfrac{u_{n+1}}{u_n}=\rho$$

则 $\rho<1$ 时收敛；$\rho>1$ 或 $\rho=+\infty$ 时发散（此时 $u_n$ 不趋于 $0$）；$\rho=1$ 时失效，要改用比较审敛法（或必要条件）。

适用范围：通项含 $n!$、$a^{n}$、连乘积或 $n$ 的幂。$\dfrac{1}{n^{p}}$、$\dfrac{1}{n^{2}+1}$ 这类纯幂次的通项，相邻两项之比趋于 $1$，比值审敛法判不出来。

## 三、实战解题套路

**正项级数审敛（三步）**

1. 看通项类型：含 $n!$、$a^{n}$、连乘积的，用比值审敛法；其余的（分式、根式、$\sin\dfrac{1}{n}$ 这类），用比较审敛法。
2. 比值法：算 $\lim\limits_{n\to\infty}\dfrac{u_{n+1}}{u_n}=\rho$，$\rho<1$ 收敛，$\rho>1$ 发散，$\rho=1$ 转第 3 步。
3. 比较法：找出与 $u_n$ 同阶的 $\dfrac{1}{n^{p}}$，$p>1$ 收敛，$p\le 1$ 发散。

**含参数 $a$ 的正项级数（三步）**

1. 用比值法：比值极限通常就是 $a$（或 $a$ 的幂）。
2. 按 $\rho<1$、$\rho>1$ 写出对应的参数范围。
3. 单独讨论使 $\rho=1$ 的临界值：比值法失效，把它代回原级数，用比较法判定。

**选填速解**

- 分式通项先看“分母次数 − 分子次数”：大于 $1$ 收敛，不超过 $1$ 发散。根式按分数次幂算，$\sqrt{n(n+1)}$、$\sqrt{n^{2}+1}$ 都只相当于 $n$ 的一次。
- 含 $n!$：相邻两项相除后阶乘、乘方都约掉，剩 $\dfrac{a}{n+1}$（极限 $0$，收敛）或 $\dfrac{n+1}{a}$（极限 $+\infty$，发散）。
- 记不清不等式方向，就用极限形式：$\lim\limits_{n\to\infty}\dfrac{u_n}{v_n}$ 为非零有限数即同敛散，不必操心谁大谁小。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 选择题）　下列级数中收敛的是（　）

A. $\sum\limits_{n=1}^{\infty}\dfrac{2^{n}}{n!}$　　B. $\sum\limits_{n=1}^{\infty}\dfrac{3^{n}}{n^{2}}$　　C. $\sum\limits_{n=1}^{\infty}\dfrac{n!}{2^{n}}$　　D. $\sum\limits_{n=1}^{\infty}\dfrac{n+1}{n^{2}}$

<details>
<summary>点击展开：解析</summary>

**解析**　前三项含 $n!$ 或 $a^{n}$，用比值审敛法：

- A：$\rho=\lim\limits_{n\to\infty}\dfrac{2^{n+1}}{(n+1)!}\cdot\dfrac{n!}{2^{n}}=\lim\limits_{n\to\infty}\dfrac{2}{n+1}=0<1$，收敛；
- B：$\rho=\lim\limits_{n\to\infty}\dfrac{3^{n+1}}{(n+1)^{2}}\cdot\dfrac{n^{2}}{3^{n}}=\lim\limits_{n\to\infty}3\left(\dfrac{n}{n+1}\right)^{2}=3>1$，发散；
- C：$\rho=\lim\limits_{n\to\infty}\dfrac{(n+1)!}{2^{n+1}}\cdot\dfrac{2^{n}}{n!}=\lim\limits_{n\to\infty}\dfrac{n+1}{2}=+\infty$，发散；
- D：$\rho=\lim\limits_{n\to\infty}\dfrac{n+2}{(n+1)^{2}}\cdot\dfrac{n^{2}}{n+1}=1$，比值审敛法失效。改用比较审敛法：$\dfrac{n+1}{n^{2}}>\dfrac{n}{n^{2}}=\dfrac{1}{n}$，而 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n}$ 发散，所以 D 发散。

故选 **A**。

</details>

**例 2**（难度：中 · 选择题）　下列级数中收敛的是（　）

A. $\sum\limits_{n=1}^{\infty}\sin\dfrac{1}{n}$　　B. $\sum\limits_{n=1}^{\infty}\dfrac{1}{\sqrt{n(n+1)}}$　　C. $\sum\limits_{n=1}^{\infty}\dfrac{n+1}{n^{3}+n}$　　D. $\sum\limits_{n=1}^{\infty}\ln\left(1+\dfrac{1}{n}\right)$

<details>
<summary>点击展开：解析</summary>

**解析**　四项都不含 $n!$、$a^{n}$，用比较审敛法的极限形式，标尺取 p-级数：

- A：$\lim\limits_{n\to\infty}\dfrac{\sin\dfrac{1}{n}}{\dfrac{1}{n}}=1$，与 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n}$ 同敛散，发散；
- B：$\lim\limits_{n\to\infty}\dfrac{\dfrac{1}{\sqrt{n(n+1)}}}{\dfrac{1}{n}}=\lim\limits_{n\to\infty}\sqrt{\dfrac{n}{n+1}}=1$，与调和级数同敛散，发散；
- C：$\lim\limits_{n\to\infty}\dfrac{\dfrac{n+1}{n^{3}+n}}{\dfrac{1}{n^{2}}}=\lim\limits_{n\to\infty}\dfrac{n^{3}+n^{2}}{n^{3}+n}=1$，与 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n^{2}}$ 同敛散，收敛；
- D：$\lim\limits_{n\to\infty}\dfrac{\ln\left(1+\dfrac{1}{n}\right)}{\dfrac{1}{n}}=1$，与调和级数同敛散，发散。

故选 **C**。（C 也可用不等式形式：分子 $n+1\le 2n$、分母 $n^{3}+n>n^{3}$，所以 $\dfrac{n+1}{n^{3}+n}<\dfrac{2n}{n^{3}}=\dfrac{2}{n^{2}}$，而 $\sum\limits_{n=1}^{\infty}\dfrac{2}{n^{2}}$ 收敛。）

</details>

**例 3**（难度：高 · 填空题）　若级数 $\sum\limits_{n=1}^{\infty}\dfrac{a^{n}}{n^{2}}$（$a>0$）收敛，则 $a$ 的取值范围是　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　这是含参数的正项级数，用比值审敛法：

1. 求比值极限：

   $$\rho=\lim\limits_{n\to\infty}\dfrac{u_{n+1}}{u_n}=\lim\limits_{n\to\infty}\dfrac{a^{n+1}}{(n+1)^{2}}\cdot\dfrac{n^{2}}{a^{n}}=\lim\limits_{n\to\infty}a\left(\dfrac{n}{n+1}\right)^{2}=a$$

2. $a<1$ 时 $\rho<1$，收敛；$a>1$ 时 $\rho>1$，发散。
3. $a=1$ 时 $\rho=1$，比值审敛法失效。代回原级数得 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n^{2}}$，是 $p=2>1$ 的 p-级数，收敛。

综上，级数收敛当且仅当 $0<a\le 1$，即 $a$ 的取值范围是 $(0,1]$。

</details>

**⚠ 高频失分点**

1. **相邻两项的比值写反**（例 1）。比值审敛法用的是 $\dfrac{u_{n+1}}{u_n}$。以 A 为例，若写成 $\lim\limits_{n\to\infty}\dfrac{u_n}{u_{n+1}}=\lim\limits_{n\to\infty}\dfrac{n+1}{2}=+\infty$，再按“$\rho>1$ 发散”判断，就会把收敛的 A 错判成发散。
2. **比较时不等式方向用反**（例 2）。A 中 $\sin\dfrac{1}{n}<\dfrac{1}{n}$，而 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n}$ 发散，这属于“大级数发散”，推不出“小级数发散”，这个不等式说明不了任何问题。正确做法是用极限形式，由极限为 $1$ 得到同敛散。
3. **$\rho=1$ 时硬下结论**（例 3）。$a=1$ 时比值极限是 $1$，比值审敛法失效，不能判为发散；此时级数是 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n^{2}}$，收敛。临界值必须代回原级数另外判断。

## 五、同类变式题

**变式题**　若级数 $\sum\limits_{n=1}^{\infty}\dfrac{b^{n}}{n}$（$b>0$）收敛，则 $b$ 的取值范围是　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：比值极限 $\rho=b$，$0<b<1$ 时收敛，$b>1$ 时发散；$b=1$ 时比值审敛法失效，级数是调和级数 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n}$，发散。

**答案**：$0<b<1$，即 $(0,1)$。

</details>

---

**关联题型**：[5.1 数项级数的概念、性质与常用级数](./01-series-concept.md)　｜　[5.4 绝对收敛与条件收敛](./04-absolute-conditional.md)　｜　等价无穷小见 [1.5](../ch01/05-equivalent-infinitesimal.md)
