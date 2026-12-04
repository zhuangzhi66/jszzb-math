---
description: 江苏专转本高数题型 7.1「行列式的概念与性质」：常见落点 选择题、填空题，常见分值 4 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 7.1 行列式的概念与性质

> ⭐⭐⭐ ｜ 常见落点：选择题、填空题 ｜ 常见分值：4 分

## 一、考情与题型特征

- **常考形式**：选择题给出 $\lvert A\rvert$ 的值，问 $\lvert kA\rvert$、$\lvert A^{T}\rvert$、$\lvert AB\rvert$，或问“对行列式作了某些变换后值是多少”；填空题多为元素用字母表示、只告诉原行列式值的抽象行列式求值。具体数字行列式的计算见 [7.2](./02-determinant-computation.md)。
- **识别信号**：出现 $\lvert kA\rvert$、$\lvert A^{2}\rvert$、$\lvert AB\rvert$，或“交换两行”“某行乘 $k$”“把某行的倍数加到另一行”这类描述，问行列式的值。
- **本质**：行列式是一个数；性质告诉你对这个数“作了什么操作，它跟着怎么变”。

## 二、核心公式与前置定理

**1. 行列式是一个数**

由 $n$ 阶方阵 $A$ 的元素按确定规则算出的一个数，称为 $A$ 的行列式，记作 $\lvert A\rvert$。二阶、三阶行列式用对角线法则计算（见 [7.2](./02-determinant-computation.md)），例如

$$\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc$$

**2. 行列式的性质**

下面对“行”叙述的性质，对“列”同样成立。

| 序号 | 性质 |
|---|---|
| 1 | 行列式与它的转置行列式相等，即 $\lvert A^{T}\rvert=\lvert A\rvert$ |
| 2 | 互换行列式的两行（列），行列式变号 |
| 3 | 行列式某一行（列）所有元素的公因子可以提到行列式记号外面 |
| 4 | 两行（列）相同或成比例的行列式为零 |
| 5 | 某一行（列）的元素都是两个数之和时，行列式等于两个行列式之和（该行（列）各取一组数，其余行（列）不变） |
| 6 | 把某一行（列）元素的 $k$ 倍加到另一行（列）上，行列式不变 |

性质 4 是性质 2、3 的推论；性质 6 是化简行列式最常用的工具。

**3. 方阵行列式的运算规律**

设 $A$、$B$ 均为 $n$ 阶方阵，$k$ 为数，$m$ 为正整数：

$$\lvert A^{T}\rvert=\lvert A\rvert,\qquad \lvert kA\rvert=k^{n}\lvert A\rvert,\qquad \lvert AB\rvert=\lvert A\rvert\,\lvert B\rvert,\qquad \lvert A^{m}\rvert=\lvert A\rvert^{m}$$

$\lvert kA\rvert$ 中是 $k^{n}$ 而不是 $k$：$kA$ 的每一列都有公因子 $k$，$n$ 列共提出 $n$ 个 $k$。

加法不能拆开：一般 $\lvert A+B\rvert\ne\lvert A\rvert+\lvert B\rvert$，例如 $A$、$B$ 都取二阶单位矩阵时，左边是 $4$，右边是 $2$。

## 三、实战解题套路

**抽象行列式求值（三步）**

1. 认清阶数 $n$，看清目标行列式可以由已知行列式经过哪些变换得到。
2. 逐条套性质：换了多少次行（列）、每行提出了什么公因子、哪些步骤不改变值。
3. 写出结果：换行奇数次要变号，每提出一个公因子就乘一次；结果应是一个数。

**选填速解**

- 见 $\lvert kA\rvert$：先数阶数 $n$，答案带 $k^{n}$；特别地 $\lvert -A\rvert=(-1)^{n}\lvert A\rvert$。
- 见 $\lvert A^{T}\rvert$、$\lvert AB\rvert$、$\lvert A^{2}\rvert$：转置不变，乘积拆成乘积，幂变成幂。
- 见 $\lvert A+B\rvert$：不能拆成 $\lvert A\rvert+\lvert B\rvert$。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 选择题）　设 $A$ 为三阶方阵，$\lvert A\rvert=2$，则 $\lvert 3A\rvert=$（　）

A. $6$　　B. $18$　　C. $54$　　D. $162$

<details>
<summary>点击展开：解析</summary>

**解析**　$A$ 是三阶方阵，由 $\lvert kA\rvert=k^{3}\lvert A\rvert$ 得

$$\lvert 3A\rvert=3^{3}\times2=54$$

选 **C**。A 对应只乘一个 $3$ 的错误，B 对应把阶数当成 $2$ 的错误，D 对应多乘一个 $3$ 的错误。

</details>

**例 2**（难度：中 · 填空题）　设 $A$ 为三阶方阵，$\lvert A\rvert=2$，则 $\left\lvert\left(\dfrac{1}{2}A\right)^{2}\right\rvert=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 把 $\dfrac{1}{2}A$ 看成一个整体，由 $\lvert A^{2}\rvert=\lvert A\rvert\lvert A\rvert=\lvert A\rvert^{2}$ 得

   $$\left\lvert\left(\frac{1}{2}A\right)^{2}\right\rvert=\left\lvert\frac{1}{2}A\right\rvert^{2}$$

2. 再由 $\lvert kA\rvert=k^{3}\lvert A\rvert$：

   $$\left\lvert\frac{1}{2}A\right\rvert=\left(\frac{1}{2}\right)^{3}\lvert A\rvert=\frac{1}{8}\times2=\frac{1}{4}$$

3. 所以原式等于 $\left(\dfrac{1}{4}\right)^{2}=\dfrac{1}{16}$。

</details>

**例 3**（难度：高 · 选择题）　已知三阶行列式

$$D_{1}=\begin{vmatrix}a_{1}&a_{2}&a_{3}\\ b_{1}&b_{2}&b_{3}\\ c_{1}&c_{2}&c_{3}\end{vmatrix}=2$$

则

$$D_{2}=\begin{vmatrix}3c_{1}&3c_{2}&3c_{3}\\ b_{1}+2a_{1}&b_{2}+2a_{2}&b_{3}+2a_{3}\\ a_{1}&a_{2}&a_{3}\end{vmatrix}=$$

A. $6$　　B. $-6$　　C. $-2$　　D. $2$

<details>
<summary>点击展开：解析</summary>

**解析**　从 $D_{1}$ 出发，一步一步变成 $D_{2}$，同时记下行列式的值。

1. 把第 $1$ 行的 $2$ 倍加到第 $2$ 行，行列式不变：

   $$\begin{vmatrix}a_{1}&a_{2}&a_{3}\\ b_{1}+2a_{1}&b_{2}+2a_{2}&b_{3}+2a_{3}\\ c_{1}&c_{2}&c_{3}\end{vmatrix}=2$$

2. 第 $3$ 行乘 $3$，行列式的值也乘 $3$：

   $$\begin{vmatrix}a_{1}&a_{2}&a_{3}\\ b_{1}+2a_{1}&b_{2}+2a_{2}&b_{3}+2a_{3}\\ 3c_{1}&3c_{2}&3c_{3}\end{vmatrix}=3\times2=6$$

3. 交换第 $1$、$3$ 行，行列式变号，得到的正是 $D_{2}$：

   $$D_{2}=-6$$

选 **B**。

</details>

**⚠ 高频失分点**

1. **$\lvert kA\rvert$ 只乘一个 $k$**（例 1）。$3A$ 的每个元素都带因子 $3$，每一列都能提出一个 $3$，一共提出 $3^{3}$ 个，所以 $\lvert 3A\rvert=3^{3}\lvert A\rvert=54$；写成 $3\lvert A\rvert=6$ 就错选 A。阶数是几，指数就是几。
2. **平方与 $k^{n}$ 的指数混在一起**（例 2）。$\left(\dfrac{1}{2}\right)^{3}$ 的指数 $3$ 来自阶数，外面的平方来自 $\lvert A^{2}\rvert=\lvert A\rvert^{2}$，两者不能互相顶替：把指数写成 $2$，得 $\left(\dfrac{1}{2}\right)^{2}\lvert A\rvert^{2}=1$；忘了 $\lvert A\rvert$ 也要平方，得 $\left(\dfrac{1}{2}\right)^{3}\lvert A\rvert=\dfrac{1}{4}$。正确答案是 $\dfrac{1}{16}$。
3. **交换行后忘记变号**（例 3）。第 $3$ 步交换第 $1$、$3$ 行，值必须由 $6$ 变成 $-6$；漏掉负号会错选 A，漏掉第 $2$ 步的因子 $3$ 会错选 C。

## 五、同类变式题

**变式题**　设 $A$、$B$ 均为四阶方阵，$\lvert A\rvert=2$，$\lvert B\rvert=1$，则 $\left\lvert\,\dfrac{1}{2}A^{2}B^{T}\,\right\rvert=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：$\dfrac{1}{2}$ 是对四阶矩阵提出的公因子，要提 $\left(\dfrac{1}{2}\right)^{4}$；再用 $\lvert A^{2}\rvert=\lvert A\rvert^{2}$ 和 $\lvert B^{T}\rvert=\lvert B\rvert$。

**答案**：$\left(\dfrac{1}{2}\right)^{4}\times2^{2}\times1=\dfrac{1}{4}$。

</details>

---

**关联题型**：[7.2 行列式的计算：二、三阶与四阶](./02-determinant-computation.md)　｜　[7.3 矩阵的线性运算、乘法、转置与方阵的幂](./03-matrix-operations.md)
