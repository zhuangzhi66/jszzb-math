---
description: 江苏专转本高数题型 5.1「数项级数的概念、性质与常用级数」：常见落点 选择题、填空题，常见分值 4 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 5.1 数项级数的概念、性质与常用级数

> ⭐⭐⭐ ｜ 常见落点：选择题、填空题 ｜ 常见分值：4 分

## 一、考情与题型特征

- **常考形式**：选择题“下列级数中收敛（发散）的是”“下列说法正确的是”；填空题“求收敛级数的和”。它也是 5.2～5.5 所有审敛题的第一步：先看通项是否趋于 $0$。
- **识别信号**：给出具体的通项，问敛散性或和；选项里出现 $\dfrac{1}{n}$、$\dfrac{1}{\sqrt{n}}$、$q^{n}$ 这些标准级数；问级数性质的命题真假。
- **本质**：级数收敛与否，看部分和数列有没有极限；有极限，极限就是级数的和。

## 二、核心公式与前置定理

**1. 级数、部分和与和**

把数列 $u_1,u_2,\dots,u_n,\dots$ 依次相加，得到的表达式

$$\sum\limits_{n=1}^{\infty}u_n=u_1+u_2+\cdots+u_n+\cdots$$

称为常数项级数（简称级数），$u_n$ 称为通项。前 $n$ 项之和

$$S_n=\sum\limits_{k=1}^{n}u_k=u_1+u_2+\cdots+u_n$$

称为部分和，$\{S_n\}$ 称为部分和数列。

- 若 $\lim\limits_{n\to\infty}S_n=S$ 存在，则称级数**收敛**，$S$ 称为级数的**和**，记作 $\sum\limits_{n=1}^{\infty}u_n=S$；
- 若 $\{S_n\}$ 没有极限，则称级数**发散**，发散的级数没有和。

级数与部分和数列一一对应：级数收敛当且仅当部分和数列收敛（数列极限见 [1.10](../ch01/10-sequence-limit.md)）。

**2. 级数的基本性质**

- **乘常数**：$k\ne 0$ 时，$\sum\limits_{n=1}^{\infty}ku_n$ 与 $\sum\limits_{n=1}^{\infty}u_n$ 的敛散性相同；若后者收敛且和为 $S$，则前者也收敛，且和为 $kS$。
- **逐项加减**：若 $\sum\limits_{n=1}^{\infty}u_n$、$\sum\limits_{n=1}^{\infty}v_n$ 都收敛，和分别为 $S$、$T$，则 $\sum\limits_{n=1}^{\infty}(u_n\pm v_n)$ 也收敛，且和为 $S\pm T$。由此可得：一个收敛级数与一个发散级数逐项相加或相减，结果必发散（见例 3）。
- **改变有限项**：去掉、加上或改变级数的前有限项，不改变级数的敛散性（收敛时，和一般会改变）。
- **加括号**：收敛级数按原顺序加括号后所成的级数仍收敛，且和不变。反过来不成立：加括号后收敛，原级数未必收敛，如 $1-1+1-1+\cdots$ 发散，但 $(1-1)+(1-1)+\cdots$ 收敛于 $0$。
- **收敛的必要条件**：若 $\sum\limits_{n=1}^{\infty}u_n$ 收敛，则

   $$\lim\limits_{n\to\infty}u_n=0$$

   逆否命题常用来判发散：通项不趋于 $0$（极限不是 $0$ 或不存在），级数必发散。注意它不是充分条件：通项趋于 $0$，级数未必收敛（反例是调和级数）。

**3. 三个常用级数（必须记住）**

| 名称 | 形式 | 敛散性 |
|---|---|---|
| 几何级数（等比级数） | $\sum\limits_{n=0}^{\infty}aq^{n}=a+aq+aq^{2}+\cdots$ | $\lvert q\rvert<1$ 时收敛，和为 $\dfrac{a}{1-q}$；$\lvert q\rvert\ge 1$ 时发散 |
| 调和级数 | $\sum\limits_{n=1}^{\infty}\dfrac{1}{n}=1+\dfrac{1}{2}+\dfrac{1}{3}+\cdots$ | 发散 |
| p-级数 | $\sum\limits_{n=1}^{\infty}\dfrac{1}{n^{p}}$ | $p>1$ 时收敛；$p\le 1$ 时发散 |

几何级数的结论来自部分和：$\sum\limits_{k=0}^{n}q^{k}=\dfrac{1-q^{n+1}}{1-q}$（$q\ne 1$），当 $\lvert q\rvert<1$ 时 $q^{n+1}\to 0$，部分和趋于 $\dfrac{1}{1-q}$；当 $\lvert q\rvert\ge 1$ 时（$a\ne 0$）通项 $aq^{n}$ 不趋于 $0$。p-级数的结论直接记忆，它是比较审敛法的标尺（见 [5.2](./02-positive-series-tests.md)）。

**4. 求和的两个常用手段**

- 裂项相消：把通项拆成相邻两项之差，部分和只剩首尾两项，如 $\dfrac{1}{n(n+1)}=\dfrac{1}{n}-\dfrac{1}{n+1}$。
- 等比数列求和：$\sum\limits_{k=0}^{n}q^{k}=\dfrac{1-q^{n+1}}{1-q}$（$q\ne 1$）。

## 三、实战解题套路

**判断敛散性（三步）**

1. 先看通项：$\lim\limits_{n\to\infty}u_n$ 不是 $0$ 或不存在，直接判发散。选择题先用这一步排除选项。
2. 对照常用级数：几何级数看 $\lvert q\rvert$，p-级数看 $p$ 与 $1$ 的大小，调和级数发散。
3. 都不是，再按类型选审敛法：正项级数用比较、比值审敛法（见 [5.2](./02-positive-series-tests.md)），交错级数用莱布尼茨审敛法（见 [5.3](./03-alternating-series.md)），一般任意项级数见 [5.4](./04-absolute-conditional.md)。

**求级数的和（两步）**

1. 求部分和 $S_n$：能裂项就裂项相消，是等比就套求和公式。
2. 取极限：$S=\lim\limits_{n\to\infty}S_n$。

**选填速解**

- 通项是“常数 × $q^{n}$”：$\lvert q\rvert<1$ 时收敛，和为 $\dfrac{a}{1-q}$（$a$ 为第一项）；$\lvert q\rvert\ge 1$ 时发散。
- 通项是 $\dfrac{1}{n^{p}}$ 或能化成这种形式：$p>1$ 收敛，$p\le 1$ 发散。$\dfrac{1}{n}$、$\dfrac{1}{\sqrt{n}}$ 都是发散的。
- 遇到“收敛 ± 发散”，结果必发散；“收敛 ± 收敛”，必收敛。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 选择题）　下列级数中收敛的是（　）

A. $\sum\limits_{n=1}^{\infty}\left(\dfrac{3}{2}\right)^{n}$　　B. $\sum\limits_{n=1}^{\infty}\dfrac{n}{n+1}$　　C. $\sum\limits_{n=1}^{\infty}\left(\dfrac{2}{3}\right)^{n}$　　D. $\sum\limits_{n=1}^{\infty}\dfrac{1}{n}$

<details>
<summary>点击展开：解析</summary>

**解析**　逐项对照常用级数：

- A 是几何级数，$\lvert q\rvert=\dfrac{3}{2}>1$，发散；
- B 的通项 $\lim\limits_{n\to\infty}\dfrac{n}{n+1}=1\ne 0$，由收敛的必要条件知发散；
- C 是几何级数，$\lvert q\rvert=\dfrac{2}{3}<1$，收敛，且和为 $\dfrac{a}{1-q}=\dfrac{\frac{2}{3}}{1-\frac{2}{3}}=2$；
- D 是调和级数，发散。

故选 **C**。

</details>

**例 2**（难度：中 · 填空题）　级数 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n(n+1)}$ 的和为　　　.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 裂项：$\dfrac{1}{n(n+1)}=\dfrac{1}{n}-\dfrac{1}{n+1}$。
2. 求部分和，中间各项相消：

   $$S_n=\sum\limits_{k=1}^{n}\left(\dfrac{1}{k}-\dfrac{1}{k+1}\right)=1-\dfrac{1}{n+1}$$

3. 取极限：

   $$\lim\limits_{n\to\infty}S_n=\lim\limits_{n\to\infty}\left(1-\dfrac{1}{n+1}\right)=1$$

所以该级数收敛，和为 $1$。

</details>

**例 3**（难度：高 · 选择题）　若级数 $\sum\limits_{n=1}^{\infty}u_n$ 收敛，而级数 $\sum\limits_{n=1}^{\infty}v_n$ 发散，则下列级数中必定收敛的是（　）

A. $\sum\limits_{n=1}^{\infty}(u_n+v_n)$　　B. $\sum\limits_{n=1}^{\infty}(u_n-v_n)$　　C. $\sum\limits_{n=1}^{\infty}u_nv_n$　　D. $\sum\limits_{n=1}^{\infty}\left(u_n+\dfrac{1}{2^{n}}\right)$

<details>
<summary>点击展开：解析</summary>

**解析**　逐项判断：

- A 错。反证：若 $\sum\limits_{n=1}^{\infty}(u_n+v_n)$ 收敛，则 $v_n=(u_n+v_n)-u_n$，由性质“乘常数”“逐项加减”知 $\sum\limits_{n=1}^{\infty}v_n$ 也收敛，与题设矛盾，所以 A 发散。
- B 错。同理，$\sum\limits_{n=1}^{\infty}(u_n-v_n)$ 也必发散。
- C 错。$\sum\limits_{n=1}^{\infty}u_nv_n$ 不一定收敛：取 $u_n=\dfrac{1}{2^{n}}$、$v_n=n$，得 $\sum\limits_{n=1}^{\infty}\dfrac{n}{2^{n}}$，收敛（比值审敛法，见 [5.2](./02-positive-series-tests.md)）；取 $u_n=\dfrac{1}{2^{n}}$、$v_n=2^{n}$，得 $\sum\limits_{n=1}^{\infty}1$，发散。
- D 对。$\sum\limits_{n=1}^{\infty}\dfrac{1}{2^{n}}$ 是收敛的几何级数（和为 $1$），两个收敛级数逐项相加仍收敛。

故选 **D**。

</details>

**⚠ 高频失分点**

1. **把“通项趋于 0”当成收敛**（例 1）。D 的通项 $\dfrac{1}{n}\to 0$，调和级数却发散。必要条件只能反着用：通项不趋于 $0$ 必发散；通项趋于 $0$ 时不能下任何结论。
2. **把“和”当成“通项的极限”**（例 2）。例 2 中通项的极限是 $0$，级数的和却是 $1$。和是部分和数列的极限 $\lim\limits_{n\to\infty}S_n$，必须先求出 $S_n$ 再取极限。
3. **把和、差的结论照搬到乘积上**（例 3）。“收敛 ± 发散必发散”有反证法依据；但 $\sum\limits_{n=1}^{\infty}u_nv_n$ 没有确定结论，例 3 的 C 中两个具体取法一个收敛、一个发散。这类选项只能举反例排除，不能凭感觉选。

## 五、同类变式题

**变式题**　级数 $\sum\limits_{n=1}^{\infty}\dfrac{1}{(2n-1)(2n+1)}$ 的和为　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：裂项 $\dfrac{1}{(2n-1)(2n+1)}=\dfrac{1}{2}\left(\dfrac{1}{2n-1}-\dfrac{1}{2n+1}\right)$，部分和 $S_n=\dfrac{1}{2}\left(1-\dfrac{1}{2n+1}\right)$，再取极限。

**答案**：$\dfrac{1}{2}$。

</details>

---

**关联题型**：[5.2 正项级数的审敛法：比较审敛法与比值审敛法](./02-positive-series-tests.md)　｜　[5.3 交错级数与莱布尼茨审敛法](./03-alternating-series.md)　｜　数列极限的求法见 [1.10](../ch01/10-sequence-limit.md)
