---
description: 江苏专转本高数题型 4.3「全微分的计算」：常见落点 填空题、计算题，常见分值 填空 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 4.3 全微分的计算

> ⭐⭐⭐ ｜ 常见落点：填空题、计算题 ｜ 常见分值：填空 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题“设 $z=f(x,y)$，则 $\mathrm{d}z=$　　”“$\mathrm{d}z\big|_{(x_0,y_0)}=$　　”；计算题“求全微分”，式子稍复杂（指数与三角复合、分两层复合）。
- **识别信号**：记号 $\mathrm{d}z$、$\mathrm{d}u$；“全微分”“在点 $(x_0,y_0)$ 处的微分”。
- **本质**：先求两个偏导数，再写成 $z_x\,\mathrm{d}x+z_y\,\mathrm{d}y$；会了 4.2 就会了一大半。

## 二、核心公式与前置定理

**1. 全微分的概念**

设函数 $z=f(x,y)$ 在点 $(x,y)$ 的某邻域内有定义。若全增量

$$\Delta z=f(x+\Delta x,y+\Delta y)-f(x,y)$$

可以表示为

$$\Delta z=A\Delta x+B\Delta y+o(\rho),\qquad \rho=\sqrt{(\Delta x)^{2}+(\Delta y)^{2}}$$

其中 $A$、$B$ 只与 $x,y$ 有关而与 $\Delta x$、$\Delta y$ 无关，则称函数 $z=f(x,y)$ 在点 $(x,y)$ 处可微，并把线性主部 $A\Delta x+B\Delta y$ 称为函数在点 $(x,y)$ 处的全微分，记作 $\mathrm{d}z$。

**2. 可微与偏导数、连续的关系**

- 必要条件：可微 $\Rightarrow$ 偏导数存在，且 $A=\dfrac{\partial z}{\partial x}$，$B=\dfrac{\partial z}{\partial y}$；可微 $\Rightarrow$ 连续。
- 充分条件：偏导数存在且连续 $\Rightarrow$ 可微。
- 偏导数存在不能保证可微；连续也不能保证可微。

这几条关系的完整含义、反例与判定方法见 [4.4](./04-differentiable-continuous.md)。

**3. 全微分的计算公式**

$$\mathrm{d}z=\frac{\partial z}{\partial x}\mathrm{d}x+\frac{\partial z}{\partial y}\mathrm{d}y$$

三元函数同理：

$$\mathrm{d}u=\frac{\partial u}{\partial x}\mathrm{d}x+\frac{\partial u}{\partial y}\mathrm{d}y+\frac{\partial u}{\partial z}\mathrm{d}z$$

**4. 微分法则**（与一元函数相同，见 [2.6](../ch02/06-differential.md)）

$$\mathrm{d}(u\pm v)=\mathrm{d}u\pm\mathrm{d}v,\qquad \mathrm{d}(uv)=v\,\mathrm{d}u+u\,\mathrm{d}v,\qquad \mathrm{d}\left(\frac{u}{v}\right)=\frac{v\,\mathrm{d}u-u\,\mathrm{d}v}{v^{2}}\quad(v\ne0)$$

**5. 全微分形式的不变性**

$$\mathrm{d}\left[f(u,v)\right]=\frac{\partial f}{\partial u}\mathrm{d}u+\frac{\partial f}{\partial v}\mathrm{d}v$$

不论 $u$、$v$ 是自变量还是中间变量，公式的形式都一样。$u$、$v$ 是中间变量时，把 $\mathrm{d}u$、$\mathrm{d}v$ 再用自变量的微分展开。利用它可以“直接取微分”：从外往里一层层写，最后按 $\mathrm{d}x$、$\mathrm{d}y$ 合并同类项，一次得到 $z_x$ 和 $z_y$。

## 三、实战解题套路

**求 $\mathrm{d}z$（两步）**

1. 求 $z_x$、$z_y$（用 4.2 的方法）。
2. 写成 $\mathrm{d}z=z_x\,\mathrm{d}x+z_y\,\mathrm{d}y$。

**在一点的微分**：先求出 $\mathrm{d}z$ 的一般表达式，再把点的坐标代入两个偏导数中。

**用形式不变性直接取微分（式子较复杂时）**

1. 设出中间变量，从外层函数开始，按微分法则和基本公式写出含 $\mathrm{d}u$、$\mathrm{d}v$ 的式子。
2. 把 $\mathrm{d}u$、$\mathrm{d}v$ 继续展开成 $\mathrm{d}x$、$\mathrm{d}y$ 的组合。
3. 整理：合并 $\mathrm{d}x$、$\mathrm{d}y$ 的系数，$\mathrm{d}x$ 的系数就是 $z_x$，$\mathrm{d}y$ 的系数就是 $z_y$。

**选填速解**

- 答案必须带 $\mathrm{d}x$、$\mathrm{d}y$；只写两个偏导数不是全微分。
- 填空题只问 $\mathrm{d}z\big|_{(x_0,y_0)}$ 时，求出偏导数后直接代值。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　设 $z=x^{2}y^{3}$，则 $\mathrm{d}z=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　$z_x=2xy^{3}$，$z_y=3x^{2}y^{2}$，所以

$$\mathrm{d}z=2xy^{3}\,\mathrm{d}x+3x^{2}y^{2}\,\mathrm{d}y$$

</details>

**例 2**（难度：中 · 填空题）　设 $z=e^{x^{2}+y^{2}}$，则 $\mathrm{d}z\big|_{(1,1)}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　先求偏导数：$z_x=2xe^{x^{2}+y^{2}}$，$z_y=2ye^{x^{2}+y^{2}}$，所以

$$\mathrm{d}z=2e^{x^{2}+y^{2}}\left(x\,\mathrm{d}x+y\,\mathrm{d}y\right)$$

再代值 $x=1$，$y=1$：

$$\mathrm{d}z\big|_{(1,1)}=2e^{2}\left(\mathrm{d}x+\mathrm{d}y\right)$$

</details>

**例 3**（难度：高 · 计算题）　设 $z=\arctan\dfrac{x+y}{1-xy}$，求 $\mathrm{d}z$.

<details>
<summary>点击展开：解析</summary>

**解析**　设 $u=\dfrac{x+y}{1-xy}$。

**法一（用形式不变性直接取微分）**

1. 外层：$\mathrm{d}z=\dfrac{\mathrm{d}u}{1+u^{2}}$。
2. 内层用商的微分法则，其中 $\mathrm{d}(x+y)=\mathrm{d}x+\mathrm{d}y$，$\mathrm{d}(1-xy)=-(y\,\mathrm{d}x+x\,\mathrm{d}y)$：

   $$\mathrm{d}u=\frac{(1-xy)(\mathrm{d}x+\mathrm{d}y)+(x+y)(y\,\mathrm{d}x+x\,\mathrm{d}y)}{(1-xy)^{2}}$$

   分子按 $\mathrm{d}x$、$\mathrm{d}y$ 合并：

   $$\left[(1-xy)+y(x+y)\right]\mathrm{d}x+\left[(1-xy)+x(x+y)\right]\mathrm{d}y=(1+y^{2})\,\mathrm{d}x+(1+x^{2})\,\mathrm{d}y$$

3. 分母：$1+u^{2}=\dfrac{(1-xy)^{2}+(x+y)^{2}}{(1-xy)^{2}}=\dfrac{(1+x^{2})(1+y^{2})}{(1-xy)^{2}}$。
4. 相除：

   $$\mathrm{d}z=\frac{(1+y^{2})\,\mathrm{d}x+(1+x^{2})\,\mathrm{d}y}{(1+x^{2})(1+y^{2})}=\frac{\mathrm{d}x}{1+x^{2}}+\frac{\mathrm{d}y}{1+y^{2}}$$

**法二（先求偏导数）**

$$\frac{\partial u}{\partial x}=\frac{(1-xy)+(x+y)y}{(1-xy)^{2}}=\frac{1+y^{2}}{(1-xy)^{2}},\qquad \frac{\partial u}{\partial y}=\frac{1+x^{2}}{(1-xy)^{2}}$$

$$\frac{\partial z}{\partial x}=\frac{1}{1+u^{2}}\cdot\frac{\partial u}{\partial x}=\frac{(1-xy)^{2}}{(1+x^{2})(1+y^{2})}\cdot\frac{1+y^{2}}{(1-xy)^{2}}=\frac{1}{1+x^{2}}$$

同理 $\dfrac{\partial z}{\partial y}=\dfrac{1}{1+y^{2}}$，于是 $\mathrm{d}z=\dfrac{\mathrm{d}x}{1+x^{2}}+\dfrac{\mathrm{d}y}{1+y^{2}}$，两种方法结果一致。

</details>

**⚠ 高频失分点**

1. **微分漏写 $\mathrm{d}x$、$\mathrm{d}y$**（例 1）。$\mathrm{d}z=2xy^{3}\,\mathrm{d}x+3x^{2}y^{2}\,\mathrm{d}y$；只写 $2xy^{3}+3x^{2}y^{2}$，既不是偏导数也不是全微分。
2. **求某点的微分时代值太早**（例 2）。若先把 $x=1$、$y=1$ 代入 $z=e^{x^{2}+y^{2}}$，得到常数 $e^{2}$，它的微分是 $0$，这就错了。必须先求出 $\mathrm{d}z=2e^{x^{2}+y^{2}}\left(x\,\mathrm{d}x+y\,\mathrm{d}y\right)$，再代值得 $2e^{2}\left(\mathrm{d}x+\mathrm{d}y\right)$。
3. **用形式不变性时把中间变量的一部分当成常数**（例 3）。$\mathrm{d}\left(\dfrac{x+y}{1-xy}\right)$ 的分母 $1-xy$ 也含 $x$、$y$，必须用商的微分法则。若把 $1-xy$ 当成常数，写成 $\mathrm{d}u=\dfrac{\mathrm{d}x+\mathrm{d}y}{1-xy}$，会得到 $\mathrm{d}z=\dfrac{\mathrm{d}x+\mathrm{d}y}{(1-xy)^{2}+(x+y)^{2}}$，在点 $(1,1)$ 处 $\mathrm{d}x$ 的系数是 $\dfrac{1}{4}$，而正确的 $z_x=\dfrac{1}{1+x^{2}}$ 在该点是 $\dfrac{1}{2}$。

## 五、同类变式题

**变式题**　设 $u=\ln\left(x^{2}+y^{2}+z^{2}\right)$，则 $\mathrm{d}u=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：三元函数 $\mathrm{d}u=u_x\,\mathrm{d}x+u_y\,\mathrm{d}y+u_z\,\mathrm{d}z$，其中 $u_x=\dfrac{2x}{x^{2}+y^{2}+z^{2}}$，其余两个同理。

**答案**：$\mathrm{d}u=\dfrac{2}{x^{2}+y^{2}+z^{2}}\left(x\,\mathrm{d}x+y\,\mathrm{d}y+z\,\mathrm{d}z\right)$。

</details>

---

**关联题型**：[4.2 偏导数的计算](./02-partial-derivatives.md)　｜　[4.4 可微、偏导数存在、连续的关系](./04-differentiable-continuous.md)　｜　[4.5 多元复合函数的求导法则（链式法则）](./05-chain-rule.md)　｜　[4.6 由一个方程确定的隐函数的求导](./06-implicit-function.md)　｜　一元函数的微分见 [2.6](../ch02/06-differential.md)
