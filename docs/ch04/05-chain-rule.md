---
description: 江苏专转本高数题型 4.5「多元复合函数的求导法则（链式法则）」：常见落点 计算题，常见分值 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 4.5 多元复合函数的求导法则（链式法则）

> ⭐⭐⭐ ｜ 常见落点：计算题 ｜ 常见分值：8 分

## 一、考情与题型特征

- **常考形式**：计算题，三种常见结构：给出 $z=f(u,v)$ 及 $u$、$v$ 关于 $x,y$ 的式子，求一阶偏导数；抽象函数 $z=f\left(x^{2}-y^{2},\ e^{xy}\right)$、$z=f(xy,\ x+y)$ 等，$f$ 具有二阶连续偏导数，求一阶、二阶偏导数；全导数 $\dfrac{\mathrm{d}z}{\mathrm{d}t}$。
- **识别信号**：函数通过中间变量 $u$、$v$ 依赖于 $x$、$y$；“设 $z=f(u,v)$，$u=\cdots$，$v=\cdots$”“其中 $f$ 具有二阶连续偏导数”。
- **本质**：几条路径到达，就加几项；每一条路径上的导数连乘。

## 二、核心公式与前置定理

**1. 链式法则（两个中间变量、两个自变量）**

设 $z=f(u,v)$，$u=u(x,y)$，$v=v(x,y)$，各偏导数存在，则

$$\frac{\partial z}{\partial x}=\frac{\partial z}{\partial u}\frac{\partial u}{\partial x}+\frac{\partial z}{\partial v}\frac{\partial v}{\partial x},\qquad \frac{\partial z}{\partial y}=\frac{\partial z}{\partial u}\frac{\partial u}{\partial y}+\frac{\partial z}{\partial v}\frac{\partial v}{\partial y}$$

画“树形图”帮助记忆：$z$ 分出两枝 $u$、$v$，$u$、$v$ 再各分出两枝 $x$、$y$。从 $z$ 到 $x$ 有两条路，$\dfrac{\partial z}{\partial x}$ 就是两条路上导数乘积之和。

**2. 全导数（只有一个自变量）**

设 $z=f(u,v)$，$u=u(t)$，$v=v(t)$，则 $z$ 是 $t$ 的一元函数，

$$\frac{\mathrm{d}z}{\mathrm{d}t}=\frac{\partial z}{\partial u}\frac{\mathrm{d}u}{\mathrm{d}t}+\frac{\partial z}{\partial v}\frac{\mathrm{d}v}{\mathrm{d}t}$$

若式子里还直接含有 $t$（如 $z=uv+\sin t$），再加一项 $\dfrac{\partial z}{\partial t}$。只有一个自变量时用 $\mathrm{d}$ 记号，不用 $\partial$。

**3. 只有一个中间变量**

$z=f(u)$，$u=u(x,y)$ 时，$\dfrac{\partial z}{\partial x}=f'(u)\dfrac{\partial u}{\partial x}$。这就是 4.2 里“复合的部分要乘上中间变量的导数”。

**4. 抽象函数的记号**

$f_{1}$ 表示 $f$ 对第一个中间变量的偏导数，$f_{2}$ 表示对第二个中间变量的偏导数；$f_{11}$、$f_{12}$、$f_{22}$ 是相应的二阶偏导数。例如 $z=f(xy,\ x+y)$：

$$\frac{\partial z}{\partial x}=y f_{1}+f_{2},\qquad \frac{\partial z}{\partial y}=x f_{1}+f_{2}$$

关键：$f_{1}$、$f_{2}$ 仍然是中间变量 $u$、$v$ 的函数，也就是仍然通过 $u$、$v$ 依赖于 $x$、$y$，再对它们求导时还要用链式法则：

$$\frac{\partial f_{1}}{\partial y}=x f_{11}+f_{12},\qquad \frac{\partial f_{2}}{\partial y}=x f_{12}+f_{22}$$

**5. 求二阶偏导数的规则**

对一阶偏导数再求一次偏导数，其中两类东西都要求导：一是中间变量对自变量的导数（如 $\dfrac{\partial}{\partial y}(xy)=x$），二是 $f_{1}$、$f_{2}$ 本身（用第 4 条的公式）。当 $f$ 具有二阶连续偏导数时，$f_{12}=f_{21}$。

## 三、实战解题套路

- **Step 1 分清结构**：列出中间变量和自变量，画出树形图；每条从 $z$ 到 $x$（或 $y$）的路径对应一项。（采分点：结构）
- **Step 2 求出各段导数**：$\dfrac{\partial z}{\partial u}$、$\dfrac{\partial z}{\partial v}$ 以及 $\dfrac{\partial u}{\partial x}$、$\dfrac{\partial v}{\partial x}$ 等；抽象函数用 $f_{1}$、$f_{2}$ 表示。（采分点：各段导数）
- **Step 3 按路径相乘再相加**：写出 $\dfrac{\partial z}{\partial x}$、$\dfrac{\partial z}{\partial y}$，代入整理。（采分点：一阶偏导数）
- **Step 4 求二阶偏导**：对一阶偏导数逐项求导，$f_{1}$、$f_{2}$ 仍按链式法则处理，最后合并 $f_{12}$、$f_{21}$。（采分点：二阶偏导数）

**选填速解**

- 具体函数可以先代入消去中间变量，再直接求偏导，用来检验链式法则的结果。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 计算题）　设 $z=e^{u}\sin v$，$u=xy$，$v=x+y$，求 $\dfrac{\partial z}{\partial x}$ 和 $\dfrac{\partial z}{\partial y}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 各段导数：$\dfrac{\partial z}{\partial u}=e^{u}\sin v$，$\dfrac{\partial z}{\partial v}=e^{u}\cos v$；$\dfrac{\partial u}{\partial x}=y$，$\dfrac{\partial v}{\partial x}=1$，$\dfrac{\partial u}{\partial y}=x$，$\dfrac{\partial v}{\partial y}=1$。
2. 按路径相乘再相加，并把 $u=xy$，$v=x+y$ 代回：

   $$\frac{\partial z}{\partial x}=e^{u}\sin v\cdot y+e^{u}\cos v\cdot 1=e^{xy}\left[y\sin(x+y)+\cos(x+y)\right]$$

   $$\frac{\partial z}{\partial y}=e^{u}\sin v\cdot x+e^{u}\cos v\cdot 1=e^{xy}\left[x\sin(x+y)+\cos(x+y)\right]$$

3. 检验：代入得 $z=e^{xy}\sin(x+y)$，直接对 $x$、$y$ 求偏导，结果相同。

</details>

**例 2**（难度：中 · 计算题）　设 $z=f\left(x^{2}-y^{2},\ e^{xy}\right)$，其中 $f$ 具有一阶连续偏导数，求 $\dfrac{\partial z}{\partial x}$ 和 $\dfrac{\partial z}{\partial y}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 记中间变量 $u=x^{2}-y^{2}$，$v=e^{xy}$；$f_{1}$、$f_{2}$ 分别是 $f$ 对第一、第二个中间变量的偏导数。
2. 各段导数：$u_x=2x$，$u_y=-2y$，$v_x=ye^{xy}$，$v_y=xe^{xy}$。
3. 链式法则（每项都是“对中间变量的导数 × 中间变量对自变量的导数”）：

   $$\frac{\partial z}{\partial x}=2x f_{1}+y e^{xy}f_{2},\qquad \frac{\partial z}{\partial y}=-2y f_{1}+x e^{xy}f_{2}$$

4. 检验（取 $f(u,v)=u+v$）：$z=x^{2}-y^{2}+e^{xy}$，直接求偏导得 $z_x=2x+ye^{xy}$，$z_y=-2y+xe^{xy}$，与上式一致。

</details>

**例 3**（难度：高 · 计算题）　设 $z=f(xy,\ x+y)$，其中 $f$ 具有二阶连续偏导数，求 $\dfrac{\partial z}{\partial x}$、$\dfrac{\partial z}{\partial y}$ 和 $\dfrac{\partial^{2}z}{\partial x\partial y}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 一阶偏导数：中间变量 $u=xy$，$v=x+y$，$u_x=y$，$u_y=x$，$v_x=v_y=1$：

   $$\frac{\partial z}{\partial x}=y f_{1}+f_{2},\qquad \frac{\partial z}{\partial y}=x f_{1}+f_{2}$$

2. $f_{1}$、$f_{2}$ 对 $y$ 求导，仍用链式法则：

   $$\frac{\partial f_{1}}{\partial y}=f_{11}\cdot u_{y}+f_{12}\cdot v_{y}=xf_{11}+f_{12},\qquad \frac{\partial f_{2}}{\partial y}=xf_{21}+f_{22}$$

3. 对 $z_x=yf_{1}+f_{2}$ 再对 $y$ 求导，因子 $y$ 也要求导：

   $$\frac{\partial^{2}z}{\partial x\partial y}=f_{1}+y\frac{\partial f_{1}}{\partial y}+\frac{\partial f_{2}}{\partial y}=f_{1}+y\left(xf_{11}+f_{12}\right)+xf_{21}+f_{22}$$

4. $f$ 具有二阶连续偏导数，$f_{12}=f_{21}$，合并同类项：

   $$\frac{\partial^{2}z}{\partial x\partial y}=f_{1}+xy f_{11}+(x+y)f_{12}+f_{22}$$

</details>

**⚠ 高频失分点**

1. **漏路径（少加一项）**（例 1）。$z$ 通过 $u$、$v$ 两条路径依赖 $x$，$\dfrac{\partial z}{\partial x}$ 必须是两项之和。只写 $e^{u}\sin v\cdot y$ 一项，在点 $(0,0)$ 处得 $0$，而正确值是 $e^{0}\left[0+\cos 0\right]=1$。
2. **中间变量对自变量的偏导数算错（漏因子、符号错）**（例 2）。$u=x^{2}-y^{2}$ 对 $y$ 的偏导数是 $-2y$，$v=e^{xy}$ 对 $x$ 的偏导数是 $ye^{xy}$。若把 $u_y$ 写成 $2y$，用 $f(u,v)=u+v$ 检验：正确的 $z_y=-2y+xe^{xy}$ 在 $(0,1)$ 处为 $-2$，错误的式子 $2y+xe^{xy}$ 给出 $2$。
3. **求二阶偏导时把 $f_{1}$、$f_{2}$ 当成常数**（例 3）。$f_{1}$、$f_{2}$ 仍是中间变量的函数，再求导必须继续用链式法则，系数 $y$ 也要求导。若写成 $z_{xy}=f_{1}$，用 $f(u,v)=uv$ 检验（此时 $z=x^{2}y+xy^{2}$，$z_{xy}=2x+2y$）：在 $(1,2)$ 处正确值是 $6$，而 $f_{1}=v=x+y$ 给出 $3$。

## 五、同类变式题

**变式题**　设 $z=uv+\sin t$，$u=e^{t}$，$v=\cos t$，求 $\dfrac{\mathrm{d}z}{\mathrm{d}t}$.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：全导数 $\dfrac{\mathrm{d}z}{\mathrm{d}t}=\dfrac{\partial z}{\partial u}\dfrac{\mathrm{d}u}{\mathrm{d}t}+\dfrac{\partial z}{\partial v}\dfrac{\mathrm{d}v}{\mathrm{d}t}+\dfrac{\partial z}{\partial t}=v e^{t}-u\sin t+\cos t$，再代入 $u=e^{t}$，$v=\cos t$。

**答案**：$\dfrac{\mathrm{d}z}{\mathrm{d}t}=e^{t}\cos t-e^{t}\sin t+\cos t$。

</details>

---

**关联题型**：[4.2 偏导数的计算](./02-partial-derivatives.md)　｜　[4.3 全微分的计算](./03-total-differential.md)　｜　[4.4 可微、偏导数存在、连续的关系](./04-differentiable-continuous.md)　｜　[4.6 由一个方程确定的隐函数的求导](./06-implicit-function.md)　｜　一元复合函数的链式法则见 [2.4](../ch02/04-derivative-rules-higher-order.md)
