---
description: 江苏专转本高数题型 4.6「由一个方程确定的隐函数的求导」：常见落点 填空题、计算题，常见分值 填空 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 4.6 由一个方程确定的隐函数的求导

> ⭐⭐⭐ ｜ 常见落点：填空题、计算题 ｜ 常见分值：填空 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题“设 $z=z(x,y)$ 由方程……确定，则 $\dfrac{\partial z}{\partial x}=$　　”“$y'\big|_{x=0}=$　　”；计算题“求 $\dfrac{\partial z}{\partial x}$、$\dfrac{\partial z}{\partial y}$ 及 $\dfrac{\partial^{2}z}{\partial x^{2}}$”。所给方程往往解不出 $z$（如 $e^{z}=xyz$），或者解出来很麻烦。
- **识别信号**：“由方程 $F(x,y,z)=0$ 所确定”“确定 $z=z(x,y)$”“确定 $y=y(x)$”；一元隐函数求导（见 [2.5](../ch02/05-implicit-parametric.md)）是它的特例。
- **本质**：$z$ 是 $x$、$y$ 的函数，方程两边求偏导时含 $z$ 的项要乘上 $z_x$（或 $z_y$），然后解出来；公式法把这个结果固定成 $-\dfrac{F_x}{F_z}$。

## 二、核心公式与前置定理

**1. 隐函数求导公式**

设方程 $F(x,y,z)=0$ 确定隐函数 $z=z(x,y)$，$F$ 具有连续偏导数且 $F_z\ne0$，则

$$\frac{\partial z}{\partial x}=-\frac{F_{x}}{F_{z}},\qquad \frac{\partial z}{\partial y}=-\frac{F_{y}}{F_{z}}$$

一元隐函数 $F(x,y)=0$ 确定 $y=y(x)$ 时（见 [2.5](../ch02/05-implicit-parametric.md)）：

$$\frac{\mathrm{d}y}{\mathrm{d}x}=-\frac{F_{x}}{F_{y}}$$

用公式法时，先把方程写成右边为 $0$ 的形式 $F=0$；求 $F_x$、$F_y$、$F_z$ 时，$x$、$y$、$z$ 都当作互相独立的变量，不去管 $z$ 对 $x$、$y$ 的依赖关系。

**2. 直接求导法（方程两边求偏导）**

把 $z$ 看成 $x$、$y$ 的函数，方程两边分别对 $x$、对 $y$ 求偏导数，含 $z$ 的项按复合函数处理，乘上 $z_x$ 或 $z_y$，然后解出 $z_x$、$z_y$。两种方法结果相同：公式法更机械，直接法不容易丢负号。

**3. 求二阶偏导数**

对解出的 $z_x$ 再求一次偏导数，其中 $z$ 仍是 $x$、$y$ 的函数：对 $g(x,y,z)$ 有 $\dfrac{\partial g}{\partial x}=g_x+g_z\cdot z_x$，最后把已有的 $z_x$ 代入。计算过程中可以利用原方程化简（如 $e^{z}=xyz$ 时 $e^{z}-xy=xy(z-1)$）。

## 三、实战解题套路

**公式法（四步）**

- **Step 1 写标准形**：把方程化为 $F(x,y,z)=0$，明确 $F$。（采分点：$F$）
- **Step 2 求三个偏导数**：$F_x$、$F_y$、$F_z$，其中 $x$、$y$、$z$ 都看作独立变量。（采分点：$F_x$、$F_y$、$F_z$）
- **Step 3 代公式**：$z_x=-\dfrac{F_x}{F_z}$，$z_y=-\dfrac{F_y}{F_z}$，注意负号；能用原方程化简时先化简。（采分点：一阶偏导数）
- **Step 4 求二阶偏导**：对 $z_x$ 再求偏导，$z$ 仍是 $x$、$y$ 的函数，代入 $z_x$ 的表达式；在某点求值时，先由方程求出 $z_0$ 再代入。（采分点：二阶偏导数）

**选填速解**

- 填空题只问某个偏导数：直接套 $z_x=-\dfrac{F_x}{F_z}$，一步到位。
- 在某点求值：先把点的坐标代入方程求出 $z_0$（或 $y_0$），再把坐标代入导数表达式。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　设 $z=z(x,y)$ 由方程 $x^{2}+y^{2}+z^{2}=4z$ 确定，则 $\dfrac{\partial z}{\partial x}=$　　　，$\dfrac{\partial z}{\partial y}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　写成 $F=x^{2}+y^{2}+z^{2}-4z=0$，则 $F_x=2x$，$F_y=2y$，$F_z=2z-4$。

$$\frac{\partial z}{\partial x}=-\frac{2x}{2z-4}=\frac{x}{2-z},\qquad \frac{\partial z}{\partial y}=-\frac{2y}{2z-4}=\frac{y}{2-z}$$

（直接求导法：两边对 $x$ 求偏导，$2x+2zz_x=4z_x$，同样解得 $z_x=\dfrac{x}{2-z}$。）

</details>

**例 2**（难度：中 · 填空题）　设 $y=y(x)$ 由方程 $xy-e^{x}+e^{y}=0$ 确定，则 $y'\big|_{x=0}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 先求 $y_0$：令 $x=0$，方程化为 $e^{y}=1$，所以 $y_0=y(0)=0$。
2. 套公式：$F=xy-e^{x}+e^{y}$，$F_x=y-e^{x}$，$F_y=x+e^{y}$，

   $$y'=-\frac{F_x}{F_y}=\frac{e^{x}-y}{x+e^{y}}$$

3. 代入 $(0,0)$：$y'\big|_{x=0}=\dfrac{1-0}{0+1}=1$。

</details>

**例 3**（难度：高 · 计算题）　设 $z=z(x,y)$ 由方程 $e^{z}=xyz$ 确定，求 $\dfrac{\partial z}{\partial x}$、$\dfrac{\partial z}{\partial y}$ 和 $\dfrac{\partial^{2}z}{\partial x^{2}}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 写标准形：$F=e^{z}-xyz$，则 $F_x=-yz$，$F_y=-xz$，$F_z=e^{z}-xy$。
2. 一阶偏导数：

   $$\frac{\partial z}{\partial x}=\frac{yz}{e^{z}-xy},\qquad \frac{\partial z}{\partial y}=\frac{xz}{e^{z}-xy}$$

3. 用原方程化简 $z_x$：由 $e^{z}=xyz$ 得 $e^{z}-xy=xy(z-1)$（$z\ne1$），所以

   $$\frac{\partial z}{\partial x}=\frac{yz}{xy(z-1)}=\frac{z}{x(z-1)}$$

4. 对 $x$ 再求偏导，$z$ 是 $x$ 的函数，用商的求导法则：

   $$\frac{\partial^{2}z}{\partial x^{2}}=\frac{z_{x}\cdot x(z-1)-z\left[(z-1)+x z_{x}\right]}{x^{2}(z-1)^{2}}$$

   其中 $xz_{x}=\dfrac{z}{z-1}$，于是分子为

   $$(z-1)\cdot\frac{z}{z-1}-z\cdot\frac{z}{z-1}-z(z-1)=-\frac{z\left[1+(z-1)^{2}\right]}{z-1}$$

   所以

   $$\frac{\partial^{2}z}{\partial x^{2}}=-\frac{z\left[1+(z-1)^{2}\right]}{x^{2}(z-1)^{3}}=-\frac{z\left(z^{2}-2z+2\right)}{x^{2}(z-1)^{3}}$$

</details>

**⚠ 高频失分点**

1. **公式法的负号丢了**（例 1、例 2）。公式是 $z_x=-\dfrac{F_x}{F_z}$。例 1 若写成 $-\dfrac{x}{2-z}$，在曲面上的点 $\left(\sqrt{3},0,1\right)$ 处得 $-\sqrt{3}$，而正确值是 $\sqrt{3}$；例 2 若写成 $\dfrac{y-e^{x}}{x+e^{y}}$，得 $y'\big|_{x=0}=-1$，正确值是 $1$。
2. **直接求导法把右边的 $z$ 当成常数**（例 1）。对 $x$ 求偏导时 $4z$ 的导数是 $4z_x$，不是 $0$。若写成 $2x+2zz_x=4$，会得 $z_x=\dfrac{4-2x}{2z}$，在点 $\left(\sqrt{3},0,1\right)$ 处是 $2-\sqrt{3}$，而正确值是 $\sqrt{3}$。
3. **求二阶偏导时又把 $z$ 当成常数**（例 3）。对 $\dfrac{z}{x(z-1)}$ 再求偏导时，$z$ 仍是 $x$ 的函数。若只对 $x$ 求导写成 $-\dfrac{z}{x^{2}(z-1)}$，在满足方程的点 $\left(1,\dfrac{e^{2}}{2},2\right)$ 处得 $-2$，而正确值是 $-4$。

## 五、同类变式题

**变式题**　设 $z=z(x,y)$ 由方程 $x^{2}+y^{2}+z^{2}=1$ 确定，则 $\dfrac{\partial^{2}z}{\partial x\partial y}=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：$z_x=-\dfrac{x}{z}$，对 $y$ 再求偏导时 $z$ 仍是 $y$ 的函数，得 $z_{xy}=\dfrac{xz_y}{z^{2}}$，再代入 $z_y=-\dfrac{y}{z}$。

**答案**：$\dfrac{\partial^{2}z}{\partial x\partial y}=-\dfrac{xy}{z^{3}}$。

</details>

---

**关联题型**：[4.2 偏导数的计算](./02-partial-derivatives.md)　｜　[4.3 全微分的计算](./03-total-differential.md)　｜　[4.5 多元复合函数的求导法则（链式法则）](./05-chain-rule.md)　｜　一元隐函数求导见 [2.5](../ch02/05-implicit-parametric.md)
