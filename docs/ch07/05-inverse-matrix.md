---
description: 江苏专转本高数题型 7.5「逆矩阵与解矩阵方程」：常见落点 填空题、计算题，常见分值 填空 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 7.5 逆矩阵与解矩阵方程

> ⭐⭐⭐ ｜ 常见落点：填空题、计算题 ｜ 常见分值：填空 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题求二阶矩阵的逆矩阵，或利用 $\lvert A\rvert$ 与 $\lvert A^{-1}\rvert$ 的关系求值；计算题求三阶矩阵的逆矩阵，或解矩阵方程 $AX=B$、$XA=B$、$AXB=C$。
- **识别信号**：“求 $A^{-1}$”“$A$ 是否可逆”“解矩阵方程”，或式子中出现 $A^{-1}$。
- **本质**：先看 $\lvert A\rvert$ 是否为零；求逆有两条路（伴随矩阵法、初等行变换法）；解方程就是两边左乘或右乘逆矩阵，顺序不能错。

## 二、核心公式与前置定理

**1. 逆矩阵的定义**

设 $A$ 为 $n$ 阶方阵，若存在 $n$ 阶方阵 $B$ 使得 $AB=BA=E$，则称 $A$ 可逆，$B$ 是 $A$ 的逆矩阵，记作 $A^{-1}$。逆矩阵唯一。

**2. 可逆的充分必要条件**

$n$ 阶方阵 $A$ 可逆 $\iff\lvert A\rvert\ne0$。此时

$$A^{-1}=\frac{1}{\lvert A\rvert}A^{\ast}$$

其中 $A^{\ast}$ 是 $A$ 的伴随矩阵：把各元素的代数余子式 $A_{ij}$ 按下式排列（第 $i$ 行元素的代数余子式放在第 $i$ 列），它满足 $AA^{\ast}=A^{\ast}A=\lvert A\rvert E$。

$$A^{\ast}=\begin{pmatrix}A_{11}&A_{21}&\cdots&A_{n1}\\A_{12}&A_{22}&\cdots&A_{n2}\\\vdots&\vdots&&\vdots\\A_{1n}&A_{2n}&\cdots&A_{nn}\end{pmatrix}$$

$\lvert A\rvert=0$ 时 $A$ 不可逆。由 $\lvert AB\rvert=\lvert A\rvert\lvert B\rvert$ 还可得到一个常用的判定法：若方阵 $A$、$B$ 满足 $AB=E$，则 $\lvert A\rvert\ne0$，$A$ 可逆，且 $B=A^{-1}$。

**3. 逆矩阵的性质**

设 $A$、$B$ 是同阶可逆矩阵，$k\ne0$：

$$(A^{-1})^{-1}=A,\qquad (kA)^{-1}=\frac{1}{k}A^{-1},\qquad (AB)^{-1}=B^{-1}A^{-1},\qquad (A^{T})^{-1}=(A^{-1})^{T},\qquad \lvert A^{-1}\rvert=\frac{1}{\lvert A\rvert}$$

**4. 二阶矩阵的逆矩阵公式**

$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$

口诀：主对角线互换，副对角线变号，再除以行列式。

**5. 初等行变换法求逆**

把 $A$ 与 $E$ 左右并排写成一个大矩阵，对它只作初等行变换；左半边变成 $E$ 时，右半边就是 $A^{-1}$：

$$(A\mid E)\longrightarrow(E\mid A^{-1})$$

只能作行变换，不能作列变换。左半边出现零行时 $A$ 不可逆。

**6. 解矩阵方程**

$$AX=B\Rightarrow X=A^{-1}B,\qquad XA=B\Rightarrow X=BA^{-1},\qquad AXB=C\Rightarrow X=A^{-1}CB^{-1}$$

左乘 $A^{-1}$ 要写在整个方程的左边，右乘 $B^{-1}$ 要写在整个方程的右边。

## 三、实战解题套路

**求 $A^{-1}$（计算题，三步）**

- **Step 1 判可逆**：计算 $\lvert A\rvert$，不为零才可逆。（采分点：$\lvert A\rvert$ 的值）
- **Step 2 求逆**：用初等行变换法作到 $(E\mid A^{-1})$，或用伴随矩阵法算出 $A^{\ast}$ 再除以 $\lvert A\rvert$；每一步行变换都写出来。（采分点：变换过程或 $A^{\ast}$）
- **Step 3 作答**：写出 $A^{-1}$，可乘一下 $AA^{-1}$ 检查。（采分点：最终结果）

**解矩阵方程（四步）**

- **Step 1 认清形式**：把方程整理成 $AX=B$、$XA=B$ 或 $AXB=C$。
- **Step 2 判可逆**：算出系数矩阵的行列式，确认不为零。
- **Step 3 解出 $X$**：两边左乘或右乘逆矩阵，写出 $X$ 的表达式。（采分点：乘法顺序）
- **Step 4 计算并验算**：求逆矩阵、作乘法，最后代回原方程检查。（采分点：$X$）

**选填速解**

- 二阶矩阵直接套公式；对角矩阵的逆矩阵只需把主对角线元素换成倒数。
- $(AB)^{-1}=B^{-1}A^{-1}$，顺序要反。
- 判断不可逆：$\lvert A\rvert=0$，例如有两行（列）成比例。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　设

$$A=\begin{pmatrix}1&2\\3&5\end{pmatrix}$$

则 $A^{-1}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　$\lvert A\rvert=1\times5-2\times3=-1\ne0$，$A$ 可逆。主对角线互换得 $5$、$1$，副对角线变号得 $-2$、$-3$，再除以行列式：

$$A^{-1}=\frac{1}{-1}\begin{pmatrix}5&-2\\-3&1\end{pmatrix}=\begin{pmatrix}-5&2\\3&-1\end{pmatrix}$$

</details>

**例 2**（难度：中 · 计算题）　设

$$A=\begin{pmatrix}1&1&1\\0&1&1\\1&0&1\end{pmatrix}$$

求 $A^{-1}$。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 判可逆。按第 $1$ 列展开：

   $$\lvert A\rvert=1\times\begin{vmatrix}1&1\\0&1\end{vmatrix}+1\times(-1)^{3+1}\begin{vmatrix}1&1\\1&1\end{vmatrix}=1+0=1\ne0$$

2. 方法一（初等行变换法）。把 $A$ 与 $E$ 并排，只作初等行变换：

   $$\left(\begin{array}{ccc|ccc}1&1&1&1&0&0\\0&1&1&0&1&0\\1&0&1&0&0&1\end{array}\right)$$

   作 $r_{3}-r_{1}$：

   $$\left(\begin{array}{ccc|ccc}1&1&1&1&0&0\\0&1&1&0&1&0\\0&-1&0&-1&0&1\end{array}\right)$$

   作 $r_{3}+r_{2}$：

   $$\left(\begin{array}{ccc|ccc}1&1&1&1&0&0\\0&1&1&0&1&0\\0&0&1&-1&1&1\end{array}\right)$$

   作 $r_{2}-r_{3}$、$r_{1}-r_{3}$：

   $$\left(\begin{array}{ccc|ccc}1&1&0&2&-1&-1\\0&1&0&1&0&-1\\0&0&1&-1&1&1\end{array}\right)$$

   作 $r_{1}-r_{2}$：

   $$\left(\begin{array}{ccc|ccc}1&0&0&1&-1&0\\0&1&0&1&0&-1\\0&0&1&-1&1&1\end{array}\right)$$

   左半边已是 $E$，右半边就是逆矩阵：

   $$A^{-1}=\begin{pmatrix}1&-1&0\\1&0&-1\\-1&1&1\end{pmatrix}$$

3. 方法二（伴随矩阵法）。逐个算出 $9$ 个代数余子式，按原位置排成矩阵：

   $$\begin{pmatrix}1&1&-1\\-1&0&1\\0&-1&1\end{pmatrix}$$

   转置得到伴随矩阵

   $$A^{\ast}=\begin{pmatrix}1&-1&0\\1&0&-1\\-1&1&1\end{pmatrix}$$

   $\lvert A\rvert=1$，所以 $A^{-1}=\dfrac{1}{\lvert A\rvert}A^{\ast}=A^{\ast}$，与方法一的结果一致。

</details>

**例 3**（难度：高 · 计算题）　设

$$A=\begin{pmatrix}1&1&0\\0&1&1\\1&1&1\end{pmatrix},\qquad B=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad C=\begin{pmatrix}5&4\\3&2\\7&5\end{pmatrix}$$

求满足 $AXB=C$ 的矩阵 $X$。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 判可逆。按第 $1$ 列展开算 $\lvert A\rvert$：

   $$\lvert A\rvert=1\times\begin{vmatrix}1&1\\1&1\end{vmatrix}+1\times(-1)^{3+1}\begin{vmatrix}1&0\\1&1\end{vmatrix}=0+1=1,\qquad \lvert B\rvert=2\times1-1\times1=1$$

2. 解出 $X$。两边左乘 $A^{-1}$，得 $XB=A^{-1}C$；再两边右乘 $B^{-1}$，得

   $$X=A^{-1}CB^{-1}$$

3. 用初等行变换求 $A^{-1}$：

   $$\left(\begin{array}{ccc|ccc}1&1&0&1&0&0\\0&1&1&0&1&0\\1&1&1&0&0&1\end{array}\right)\xrightarrow{r_{3}-r_{1}}\left(\begin{array}{ccc|ccc}1&1&0&1&0&0\\0&1&1&0&1&0\\0&0&1&-1&0&1\end{array}\right)$$

   $$\xrightarrow{r_{2}-r_{3}}\left(\begin{array}{ccc|ccc}1&1&0&1&0&0\\0&1&0&1&1&-1\\0&0&1&-1&0&1\end{array}\right)\xrightarrow{r_{1}-r_{2}}\left(\begin{array}{ccc|ccc}1&0&0&0&-1&1\\0&1&0&1&1&-1\\0&0&1&-1&0&1\end{array}\right)$$

   所以

   $$A^{-1}=\begin{pmatrix}0&-1&1\\1&1&-1\\-1&0&1\end{pmatrix},\qquad B^{-1}=\frac{1}{1}\begin{pmatrix}1&-1\\-1&2\end{pmatrix}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$$

4. 作乘法：

   $$A^{-1}C=\begin{pmatrix}0&-1&1\\1&1&-1\\-1&0&1\end{pmatrix}\begin{pmatrix}5&4\\3&2\\7&5\end{pmatrix}=\begin{pmatrix}4&3\\1&1\\2&1\end{pmatrix}$$

   $$X=(A^{-1}C)B^{-1}=\begin{pmatrix}4&3\\1&1\\2&1\end{pmatrix}\begin{pmatrix}1&-1\\-1&2\end{pmatrix}=\begin{pmatrix}1&2\\0&1\\1&0\end{pmatrix}$$

5. 验算：代回原方程，$AXB=C$ 成立。

</details>

**⚠ 高频失分点**

1. **求逆公式忘记除以行列式**（例 1）。只做“主对角线互换、副对角线变号”而不除以行列式，得到的只是 $A^{\ast}$；例 1 中 $\lvert A\rvert=-1$，此时 $AA^{\ast}=\lvert A\rvert E=-E$，与 $A^{-1}$ 正好相差一个符号。
2. **伴随矩阵“按行求、按列放”写反**（例 2）。$A^{\ast}$ 的第 $i$ 列是 $A$ 的第 $i$ 行元素的代数余子式，即代数余子式矩阵的转置。例 2 中若直接把代数余子式矩阵

   $$\begin{pmatrix}1&1&-1\\-1&0&1\\0&-1&1\end{pmatrix}$$

   当作 $A^{\ast}$，用它去乘 $A$，乘积的第 $1$ 行第 $1$ 列元素是 $1-1+0=0$ 而不是 $1$。用初等行变换法时同理要对并排的大矩阵作初等**行**变换，作列变换是错的。
3. **左乘、右乘的顺序弄反**（例 3）。由 $AXB=C$ 左乘 $A^{-1}$ 时必须写在左边，得 $XB=A^{-1}C$；若错写成 $XB=CA^{-1}$，这里的 $C$ 是 $3\times2$ 矩阵、$A^{-1}$ 是 $3$ 阶方阵，根本不能相乘。最终结果是 $X=A^{-1}CB^{-1}$，写成 $B^{-1}CA^{-1}$ 时 $B^{-1}$（$2$ 阶）乘 $C$（$3\times2$）也无法相乘。

## 五、同类变式题

**变式题**　设

$$A=\begin{pmatrix}2&1&0\\1&1&1\\0&1&1\end{pmatrix},\qquad B=\begin{pmatrix}1&1&1\\0&1&2\\1&0&1\end{pmatrix}$$

求满足 $XA=B$ 的矩阵 $X$。

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：方程两边右乘 $A^{-1}$，得 $X=BA^{-1}$（$B$ 在左），用初等行变换或伴随矩阵法求出 $A^{-1}$ 再相乘。

**答案**：

$$X=\begin{pmatrix}0&1&0\\-1&2&0\\-1&3&-2\end{pmatrix}$$

</details>

---

**关联题型**：[7.2 行列式的计算：二、三阶与四阶](./02-determinant-computation.md)　｜　[7.6 初等变换与初等矩阵](./06-elementary-operations.md)　｜　[7.7 矩阵的秩](./07-rank.md)
