---
description: 江苏专转本高数题型 8.1「向量的线性组合与线性表示」：常见落点 选择题、填空题，常见分值 4 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 8.1 向量的线性组合与线性表示

> ⭐⭐ ｜ 常见落点：选择题、填空题 ｜ 常见分值：4 分

## 一、考情与题型特征

- **常考形式**：选择题辨析概念（“能表示”与“表示式唯一”的区别、零向量、单位向量组）；填空题给出 $\beta$ 和 $\alpha_{1},\alpha_{2},\alpha_{3}$，求表示式或其中的参数。它和 8.4 是同一件事的两种说法：“$\beta$ 能由 $\alpha_{1},\cdots,\alpha_{s}$ 线性表示”就是“方程组 $x_{1}\alpha_{1}+\cdots+x_{s}\alpha_{s}=\beta$ 有解”。
- **识别信号**：题干出现“线性表示”“线性组合”“能否由……表示”“表示式是否唯一”，并给出一组具体向量（常带参数）。
- **本质**：把系数当作未知数，解一个非齐次线性方程组；能表示且唯一、能表示但不唯一、不能表示，分别对应方程组有唯一解、有无穷多解、无解。

## 二、核心公式与前置定理

**1. 线性组合与线性表示**

$n$ 个数排成的有序数组称为 $n$ 维向量。本章把向量都写成列向量，以便把几个向量并排构成矩阵、作初等行变换。设 $\alpha_{1},\alpha_{2},\cdots,\alpha_{s}$ 是一组向量，$k_{1},k_{2},\cdots,k_{s}$ 是一组数，则

$$\beta=k_{1}\alpha_{1}+k_{2}\alpha_{2}+\cdots+k_{s}\alpha_{s}$$

称为这组向量的一个线性组合，此时称 $\beta$ 能由 $\alpha_{1},\alpha_{2},\cdots,\alpha_{s}$ 线性表示。系数可以全为零，也可以部分为零，没有“系数必须不为零”的限制。

**2. 两个必然成立的表示**

- 零向量能由任意向量组线性表示，系数全取 $0$。
- 任意 $n$ 维向量都能由 $n$ 维单位向量组 $\varepsilon_{1},\varepsilon_{2},\cdots,\varepsilon_{n}$ 线性表示：若向量 $\alpha$ 的分量是 $a_{1},a_{2},\cdots,a_{n}$，则 $\alpha=a_{1}\varepsilon_{1}+a_{2}\varepsilon_{2}+\cdots+a_{n}\varepsilon_{n}$。

**3. 判定定理（核心）**

设 $\beta=x_{1}\alpha_{1}+x_{2}\alpha_{2}+\cdots+x_{s}\alpha_{s}$，以 $\alpha_{1},\alpha_{2},\cdots,\alpha_{s}$ 为列构成矩阵 $A$，这就是以 $x_{1},x_{2},\cdots,x_{s}$ 为未知数的非齐次线性方程组 $Ax=\beta$。于是有

$\beta$ 能由 $\alpha_{1},\cdots,\alpha_{s}$ 线性表示 $\iff$ 方程组 $Ax=\beta$ 有解 $\iff r(A)=r(A\ \ \beta)$

其中 $s$ 是向量组中向量的个数，$r(A\ \ \beta)$ 是增广矩阵的秩（初等行变换、秩的求法见 [7.6](../ch07/06-elementary-operations.md)、[7.7](../ch07/07-rank.md)）。进一步：

| 秩的比较 | 结论 |
|---|---|
| $r(A)<r(A\ \ \beta)$ | $\beta$ 不能由 $\alpha_{1},\cdots,\alpha_{s}$ 线性表示 |
| $r(A)=r(A\ \ \beta)=s$ | 能表示，且表示式唯一 |
| $r(A)=r(A\ \ \beta)<s$ | 能表示，表示式有无穷多个 |

表示式唯一，等价于 $\alpha_{1},\alpha_{2},\cdots,\alpha_{s}$ 线性无关（见 [8.2](./02-linear-dependence.md)）。

**4. 换成相关性来判**

把 $\beta$ 添到向量组后面，$r(A)$ 没有变大就是“能表示”。所以

$\beta$ 能由 $\alpha_{1},\cdots,\alpha_{s}$ 线性表示 $\iff$ 向量组 $\alpha_{1},\cdots,\alpha_{s},\beta$ 线性相关

**5. 向量组的等价**

两个向量组能互相线性表示，就称它们等价。设两组向量构成的矩阵分别为 $A$、$B$，则两组等价 $\iff r(A)=r(B)=r(A\ \ B)$。

## 三、实战解题套路

**“判断能否线性表示并求表示式”（四步）**

- **Step 1 设表示式、列增广矩阵**：设 $\beta=x_{1}\alpha_{1}+\cdots+x_{s}\alpha_{s}$，以 $\alpha_{1},\cdots,\alpha_{s}$ 为列写出 $A$ 和增广矩阵 $(A\ \ \beta)$。（采分点：增广矩阵正确）
- **Step 2 化行阶梯形**：对增广矩阵作初等行变换。有参数时不要用含参数的式子作除数，把它留到最后一行的主元位置。（采分点：阶梯形正确）
- **Step 3 比较秩**：$r(A)<r(A\ \ \beta)$，不能表示；$r(A)=r(A\ \ \beta)$，能表示，再与向量个数 $s$ 比较：等于 $s$ 表示式唯一，小于 $s$ 表示式不唯一。（采分点：三种情况的判定）
- **Step 4 求表示式**：继续化成行最简形读出系数；不唯一时保留自由未知量，写出全部表示式。（采分点：表示式）

**选填速解**

- $\alpha_{1},\alpha_{2}$ 的前两个分量分别是 $1,0$ 和 $0,1$ 时，$\beta$ 的前两个分量就是系数，再用其余分量检验。
- 零向量能由任何向量组表示；向量组中的每个向量都能由该向量组自身表示。
- 判断“能否表示”只看 $r(A)$ 与 $r(A\ \ \beta)$ 是否相等；“是否唯一”才需要再与向量个数比较。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 选择题）　下列结论中正确的是（　）

A. 若 $\beta$ 可由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示，则表示式唯一

B. 零向量不能由非零向量组线性表示

C. 任何 $n$ 维向量都可由 $n$ 维单位向量组线性表示

D. 若 $\beta$ 不能由 $\alpha_{1},\alpha_{2}$ 线性表示，则 $\beta$ 也不能由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示

<details>
<summary>点击展开：解析</summary>

**解析**　逐项判断：

- A 错。能表示不等于表示式唯一，只有 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性无关时表示式才唯一。例如取

   $$\alpha_{1}=\begin{pmatrix}1\\0\end{pmatrix},\qquad\alpha_{2}=\begin{pmatrix}2\\0\end{pmatrix},\qquad\alpha_{3}=\begin{pmatrix}0\\1\end{pmatrix},\qquad\beta=\begin{pmatrix}3\\1\end{pmatrix}$$

   则 $\beta=\alpha_{1}+\alpha_{2}+\alpha_{3}=3\alpha_{1}+\alpha_{3}$，两个表示式都成立（$\alpha_{2}=2\alpha_{1}$，三个向量线性相关）。
- B 错。零向量能由任何向量组线性表示，例如 $0\cdot\alpha_{1}+0\cdot\alpha_{2}=\mathbf{0}$，系数全为零也是线性表示。
- C 对。任何 $n$ 维向量都等于它的各分量与单位向量的线性组合 $a_{1}\varepsilon_{1}+a_{2}\varepsilon_{2}+\cdots+a_{n}\varepsilon_{n}$。
- D 错。$\beta$ 不能由 $\alpha_{1},\alpha_{2}$ 表示，不代表不能由 $\alpha_{3}$ 表示。例如取

   $$\alpha_{1}=\begin{pmatrix}1\\0\\0\end{pmatrix},\qquad\alpha_{2}=\begin{pmatrix}0\\1\\0\end{pmatrix},\qquad\alpha_{3}=\begin{pmatrix}1\\1\\1\end{pmatrix},\qquad\beta=\begin{pmatrix}1\\1\\1\end{pmatrix}$$

   $\beta$ 的第三个分量是 $1$，不能由 $\alpha_{1},\alpha_{2}$ 线性表示；但 $\beta=0\cdot\alpha_{1}+0\cdot\alpha_{2}+1\cdot\alpha_{3}$。

所以选 **C**。

</details>

**例 2**（难度：中 · 填空题）　设向量

$$\alpha_{1}=\begin{pmatrix}1\\1\\1\end{pmatrix},\qquad\alpha_{2}=\begin{pmatrix}1\\1\\0\end{pmatrix},\qquad\alpha_{3}=\begin{pmatrix}1\\0\\0\end{pmatrix},\qquad\beta=\begin{pmatrix}2\\3\\4\end{pmatrix}$$

则 $\beta$ 由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示的表示式为　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　设 $\beta=x_{1}\alpha_{1}+x_{2}\alpha_{2}+x_{3}\alpha_{3}$，按分量比较：

$$\begin{cases}x_{1}+x_{2}+x_{3}=2\\ x_{1}+x_{2}=3\\ x_{1}=4\end{cases}$$

从最后一个方程往上回代：$x_{1}=4$；$x_{2}=3-4=-1$；$x_{3}=2-4-(-1)=-1$。所以

$$\beta=4\alpha_{1}-\alpha_{2}-\alpha_{3}$$

系数矩阵的行列式等于 $-1\ne0$，方程组有唯一解，所以表示式唯一。

</details>

**例 3**（难度：高 · 计算题）　设向量

$$\alpha_{1}=\begin{pmatrix}1\\1\\0\end{pmatrix},\qquad\alpha_{2}=\begin{pmatrix}1\\0\\1\end{pmatrix},\qquad\alpha_{3}=\begin{pmatrix}0\\1\\a\end{pmatrix},\qquad\beta=\begin{pmatrix}2\\3\\b\end{pmatrix}$$

讨论 $a,b$ 取何值时：(1) $\beta$ 可由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示，且表示式唯一；(2) $\beta$ 不能由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示；(3) $\beta$ 可由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示，但表示式不唯一，并求出全部表示式.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 设 $\beta=x_{1}\alpha_{1}+x_{2}\alpha_{2}+x_{3}\alpha_{3}$，写出增广矩阵：

   $$(A\ \ \beta)=\begin{pmatrix}1&1&0&2\\1&0&1&3\\0&1&a&b\end{pmatrix}$$

2. 作 $r_{2}-r_{1}$，再作 $r_{3}+r_{2}$（这里的 $r_{2}$ 指变换后的第 2 行）：

   $$\begin{pmatrix}1&1&0&2\\0&-1&1&1\\0&0&a+1&b+1\end{pmatrix}$$

3. 最后一行对应方程 $(a+1)x_{3}=b+1$，对 $a$ 分情况：

   - 当 $a\ne-1$ 时：$x_{3}=\dfrac{b+1}{a+1}$，$r(A)=r(A\ \ \beta)=3$，等于向量个数，表示式唯一（回代得 $x_{2}=x_{3}-1$，$x_{1}=3-x_{3}$）；
   - 当 $a=-1$，$b\ne-1$ 时：出现 $0=b+1\ne0$，$r(A)=2<r(A\ \ \beta)=3$，不能表示；
   - 当 $a=-1$，$b=-1$ 时：最后一行全为 $0$，$r(A)=r(A\ \ \beta)=2<3$，能表示，但表示式不唯一。

4. 第 (3) 种情形：由第 2 行 $-x_{2}+x_{3}=1$ 得 $x_{2}=x_{3}-1$，由第 1 行 $x_{1}+x_{2}=2$ 得 $x_{1}=3-x_{3}$。令 $x_{3}=t$（$t$ 为任意常数），全部表示式为

   $$\beta=(3-t)\alpha_{1}+(t-1)\alpha_{2}+t\alpha_{3}$$

   此时 $\alpha_{3}=\alpha_{1}-\alpha_{2}$，三个向量线性相关，这正是表示式不唯一的原因。

**结论**：(1) $a\ne-1$；(2) $a=-1$ 且 $b\ne-1$；(3) $a=b=-1$，全部表示式如上。

</details>

**⚠ 高频失分点**

1. **把“能表示”当成“表示式唯一”，或以为“系数全为零不算”**（例 1）。A 错在：在能线性表示的前提下，$\alpha_{1},\alpha_{2},\alpha_{3}$ 线性相关时表示式有无穷多个、不唯一（例 3 第 (3) 问就是这种情况）；若根本不能表示，谈不上唯一不唯一。B 错在：$0\cdot\alpha_{1}+0\cdot\alpha_{2}=\mathbf{0}$ 是合法的线性表示，零向量能由任何向量组表示。
2. **系数与向量对应错位**（例 2）。解出 $x_{1}=4$、$x_{2}=x_{3}=-1$ 后，要按 $\alpha_{1},\alpha_{2},\alpha_{3}$ 的顺序写回。若错写成 $\beta=-\alpha_{1}-\alpha_{2}+4\alpha_{3}$，右端是

   $$\begin{pmatrix}2\\-2\\-1\end{pmatrix}$$

   而不是 $\beta$，三个分量中两个对不上。
3. **约去含参数的式子不做讨论**（例 3）。得到 $(a+1)x_{3}=b+1$ 后直接除以 $a+1$，会漏掉 $a=-1$：这时若 $b=-1$，$\beta$ 仍可表示（且有无穷多种表示法），如 $\beta=3\alpha_{1}-\alpha_{2}=2\alpha_{1}+\alpha_{3}$；只有 $b\ne-1$ 时才是“不能表示”。另外，第 (3) 问只写一个表示式（如 $\beta=3\alpha_{1}-\alpha_{2}$）不完整，必须带任意常数 $t$ 写出全部。

## 五、同类变式题

**变式题**　设向量

$$\alpha_{1}=\begin{pmatrix}1\\0\\1\end{pmatrix},\qquad\alpha_{2}=\begin{pmatrix}0\\1\\1\end{pmatrix},\qquad\alpha_{3}=\begin{pmatrix}1\\1\\\lambda\end{pmatrix},\qquad\beta=\begin{pmatrix}3\\4\\7\end{pmatrix}$$

问：(1) $\lambda$ 取何值时，$\beta$ 由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示的表示式唯一？并求出这个表示式；(2) 当 $\lambda=2$ 时，表示式是否唯一？

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：对增广矩阵作 $r_{3}-r_{1}$，再减去第 2 行，最后一行对应方程 $(\lambda-2)x_{3}=0$：$\lambda\ne2$ 时 $r(A)=r(A\ \ \beta)=3$，表示式唯一；$\lambda=2$ 时两个秩都是 $2$，不唯一。

**答案**：(1) $\lambda\ne2$ 时表示式唯一，$\beta=3\alpha_{1}+4\alpha_{2}$；(2) $\lambda=2$ 时不唯一，例如 $\beta=3\alpha_{1}+4\alpha_{2}=2\alpha_{1}+3\alpha_{2}+\alpha_{3}$。

</details>

---

**关联题型**：[8.2 向量组线性相关与线性无关的判定](./02-linear-dependence.md)　｜　[8.3 极大线性无关组与向量组的秩](./03-maximal-independent-set.md)　｜　[8.4 线性方程组解的判定（含参数讨论）](./04-solvability.md)
