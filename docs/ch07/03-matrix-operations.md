---
description: 江苏专转本高数题型 7.3「矩阵的线性运算、乘法、转置与方阵的幂」：常见落点 选择题、填空题、计算题，常见分值 填空 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 7.3 矩阵的线性运算、乘法、转置与方阵的幂

> ⭐⭐⭐ ｜ 常见落点：选择题、填空题、计算题 ｜ 常见分值：填空 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题算一个乘积或转置；计算题给出两个具体矩阵，要求 $AB$、$BA$、$A^{T}B^{T}$，或求 $A^{n}$；选择题考运算律（交换律、消去律是否成立）。
- **识别信号**：出现两个矩阵相乘、转置记号 $T$、$A^{n}$、“求 $A^{n}$”。
- **本质**：乘法是“左矩阵的行乘右矩阵的列”；乘法不满足交换律和消去律，转置、幂的公式都受这个约束。

## 二、核心公式与前置定理

**1. 线性运算**

加法与数乘满足交换律、结合律和分配律；$A+O=A$，$1A=A$。只有同型矩阵才能相加。

**2. 矩阵乘法**

设 $A$ 是 $m\times s$ 矩阵，$B$ 是 $s\times n$ 矩阵，则 $AB$ 是 $m\times n$ 矩阵，它的第 $i$ 行第 $j$ 列元素为

$$c_{ij}=a_{i1}b_{1j}+a_{i2}b_{2j}+\cdots+a_{is}b_{sj}$$

即 $A$ 的第 $i$ 行与 $B$ 的第 $j$ 列对应元素乘积之和。左矩阵的列数必须等于右矩阵的行数。

成立的运算律：$(AB)C=A(BC)$，$A(B+C)=AB+AC$，$(A+B)C=AC+BC$，$k(AB)=(kA)B=A(kB)$，$AE=A=EA$。

不成立的运算律：

- 交换律：一般 $AB\ne BA$；
- 消去律：$AB=O$ 推不出 $A=O$ 或 $B=O$，$AB=AC$ 推不出 $B=C$；
- 幂的拆分：一般 $(AB)^{k}\ne A^{k}B^{k}$，$(A+B)^{2}\ne A^{2}+2AB+B^{2}$。

例如下面两个非零矩阵的乘积是零矩阵：

$$\begin{pmatrix}1&1\\1&1\end{pmatrix}\begin{pmatrix}1&1\\-1&-1\end{pmatrix}=\begin{pmatrix}0&0\\0&0\end{pmatrix}$$

**3. 转置**

$$(A^{T})^{T}=A,\qquad (A+B)^{T}=A^{T}+B^{T},\qquad (kA)^{T}=kA^{T},\qquad (AB)^{T}=B^{T}A^{T}$$

**4. 方阵的幂**

$A^{k}A^{l}=A^{k+l}$，$(A^{k})^{l}=A^{kl}$，$A^{0}=E$。方阵的行列式满足 $\lvert A^{k}\rvert=\lvert A\rvert^{k}$（见 [7.1](./01-determinant-properties.md)）。

**5. 求 $A^{n}$ 的常见情形**

对角矩阵的幂：主对角线元素各自乘 $n$ 次方。

$A=E+B$ 且 $B^{2}=O$：因为 $EB=BE$，乘开时 $B$ 的二次及以上项全为零，得 $A^{n}=E+nB$。

列向量乘行向量型：若 $A=\alpha\beta^{T}$（$\alpha$、$\beta$ 都是列向量），则由结合律 $A^{n}=(\beta^{T}\alpha)^{n-1}A$，其中 $\beta^{T}\alpha$ 是一个数。例如

$$\alpha=\begin{pmatrix}1\\2\\3\end{pmatrix},\qquad A=\alpha\alpha^{T}=\begin{pmatrix}1&2&3\\2&4&6\\3&6&9\end{pmatrix},\qquad \alpha^{T}\alpha=14$$

$$A^{n}=14^{n-1}A$$

## 三、实战解题套路

**矩阵乘法（三步）**

- **Step 1 核对行数、列数**：左矩阵的列数等于右矩阵的行数；结果的行数取自左矩阵，列数取自右矩阵。（采分点：行数、列数正确）
- **Step 2 行乘列**：结果的第 $i$ 行第 $j$ 列元素等于左矩阵第 $i$ 行乘右矩阵第 $j$ 列。（采分点：逐元素算对）
- **Step 3 含转置先化简**：用 $(AB)^{T}=B^{T}A^{T}$ 化到能直接相乘的形式再算。（采分点：顺序正确）

**求 $A^{n}$（三步）**

- **Step 1 算低次幂**：算出 $A^{2}$、$A^{3}$，观察元素随次数变化的规律。
- **Step 2 写出通式**：把规律写成关于 $n$ 的表达式。
- **Step 3 验证递推**：假设 $A^{k}$ 符合通式，验证 $A^{k}A$ 也符合（次数变成 $k+1$）。（采分点：通式及其依据）

**选填速解**

- 转置要反序：$(AB)^{T}=B^{T}A^{T}$，不是 $A^{T}B^{T}$。
- 形如 $A=E+B$、$B^{2}=O$ 的矩阵，$A^{n}=E+nB$。
- 逐个元素乘方不是 $A^{n}$：$A^{2}=A\cdot A$ 要按乘法算。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　设

$$A=\begin{pmatrix}1&2\\3&4\end{pmatrix},\qquad B=\begin{pmatrix}2&0\\1&1\end{pmatrix}$$

则 $AB=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　$AB$ 的第 $i$ 行第 $j$ 列元素是 $A$ 的第 $i$ 行乘 $B$ 的第 $j$ 列。第 $1$ 行 $(1,2)$ 乘 $B$ 的两列，得 $1\times2+2\times1=4$，$1\times0+2\times1=2$；第 $2$ 行 $(3,4)$ 乘 $B$ 的两列，得 $3\times2+4\times1=10$，$3\times0+4\times1=4$。所以

$$AB=\begin{pmatrix}4&2\\10&4\end{pmatrix}$$

</details>

**例 2**（难度：中 · 计算题）　设

$$A=\begin{pmatrix}1&2&0\\-1&1&1\end{pmatrix},\qquad B=\begin{pmatrix}1&0\\1&1\\0&-1\end{pmatrix}$$

求 $AB$、$BA$ 和 $A^{T}B^{T}$。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 核对行数、列数：$A$ 是 $2\times3$ 矩阵，$B$ 是 $3\times2$ 矩阵，所以 $AB$ 是 $2$ 阶方阵，$BA$ 是 $3$ 阶方阵。

2. $AB$：

   $$AB=\begin{pmatrix}1\times1+2\times1+0\times0&1\times0+2\times1+0\times(-1)\\(-1)\times1+1\times1+1\times0&(-1)\times0+1\times1+1\times(-1)\end{pmatrix}=\begin{pmatrix}3&2\\0&0\end{pmatrix}$$

3. $BA$：$B$ 的第 $1$、$2$、$3$ 行依次是 $(1,0)$、$(1,1)$、$(0,-1)$，各元素分别乘 $A$ 的第 $1$、$2$ 行再相加，得 $BA$ 的三行依次是 $(1,2,0)$、$(0,3,1)$、$(1,-1,-1)$，即

   $$BA=\begin{pmatrix}1&2&0\\0&3&1\\1&-1&-1\end{pmatrix}$$

4. $A^{T}B^{T}$：先化简再算。由 $(BA)^{T}=A^{T}B^{T}$，把第 $3$ 步的 $BA$ 转置，得

   $$A^{T}B^{T}=(BA)^{T}=\begin{pmatrix}1&0&1\\2&3&-1\\0&1&-1\end{pmatrix}$$

</details>

**例 3**（难度：高 · 计算题）　设

$$A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

求 $A^{n}$（$n$ 为正整数）。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 算低次幂找规律：

   $$A^{2}=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad A^{3}=A^{2}A=\begin{pmatrix}1&2\\0&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}=\begin{pmatrix}1&3\\0&1\end{pmatrix}$$

   右上角的元素依次是 $1$、$2$、$3$，猜想 $A^{n}$ 的右上角元素是 $n$，其余元素不变。

2. 验证递推：设

   $$A^{k}=\begin{pmatrix}1&k\\0&1\end{pmatrix}$$

   则

   $$A^{k+1}=A^{k}A=\begin{pmatrix}1&k\\0&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}=\begin{pmatrix}1&k+1\\0&1\end{pmatrix}$$

   右上角元素变成 $k+1$，规律对一切正整数成立，所以

   $$A^{n}=\begin{pmatrix}1&n\\0&1\end{pmatrix}$$

   另法：记 $B=A-E$，则

   $$B=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad B^{2}=O$$

   $E$ 与 $B$ 可交换，所以 $A^{n}=(E+B)^{n}=E+nB$，结果相同。

</details>

**⚠ 高频失分点**

1. **把 $AB$ 算成 $BA$**（例 1）。乘法不满足交换律。例 1 中把顺序反过来，$BA$ 的第 $1$ 行是 $A$ 第 $1$ 行的 $2$ 倍 $(2,4)$，与 $AB$ 的第 $1$ 行 $(4,2)$ 完全不同；算乘积时必须“左矩阵的行乘右矩阵的列”。
2. **转置的顺序不反**（例 2）。$(AB)^{T}=B^{T}A^{T}$，所以求 $A^{T}B^{T}$ 要先转成 $(BA)^{T}$ 来算，结果是 $3$ 阶方阵；若顺手写成 $B^{T}A^{T}=(AB)^{T}$，得到的是 $2$ 阶方阵（第 $1$ 行为 $(3,0)$、第 $2$ 行为 $(2,0)$），与要求的矩阵连阶数都不同。
3. **把 $A^{n}$ 当成每个元素各自乘 $n$ 次方**（例 3）。$A$ 的元素都是 $0$ 或 $1$，逐个乘方永远是 $A$ 本身；但 $A^{2}=A\cdot A$ 的右上角元素是 $1\times1+1\times1=2$，已经不是 $A$。求 $A^{n}$ 必须按乘法算低次幂、找规律。

## 五、同类变式题

**变式题**　设

$$A=\begin{pmatrix}1&0&2\\0&1&0\\0&0&1\end{pmatrix}$$

求 $A^{n}$（$n$ 为正整数）。

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：$A=E+B$，其中 $B$ 只有 $(1,3)$ 位置的元素 $2$ 非零，$B^{2}=O$，所以 $A^{n}=E+nB$。

**答案**：

$$A^{n}=\begin{pmatrix}1&0&2n\\0&1&0\\0&0&1\end{pmatrix}$$

</details>

---

**关联题型**：[7.1 行列式的概念与性质](./01-determinant-properties.md)　｜　[7.4 特殊矩阵](./04-special-matrices.md)　｜　[7.5 逆矩阵与解矩阵方程](./05-inverse-matrix.md)
