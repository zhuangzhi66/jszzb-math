---
description: 江苏专转本高数题型 4.2「偏导数的计算」：常见落点 填空题、计算题，常见分值 填空 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 4.2 偏导数的计算

> ⭐⭐⭐ ｜ 常见落点：填空题、计算题 ｜ 常见分值：填空 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题“设 $z=f(x,y)$，则 $\dfrac{\partial z}{\partial x}=$　　”“$\dfrac{\partial^{2}z}{\partial x\partial y}=$　　”；计算题“求函数的一阶、二阶偏导数”。它也是 4.3～4.8 每一道题的基础动作。
- **识别信号**：出现记号 $\dfrac{\partial z}{\partial x}$、$f_x$、$f_{xy}$，“偏导数”“二阶偏导数”；函数以显式 $z=f(x,y)$ 或 $u=f(x,y,z)$ 给出。
- **本质**：对哪个变量求导，就把其余变量统统看成常数，然后按一元函数的求导法则求导（见 [2.4](../ch02/04-derivative-rules-higher-order.md)）。

## 二、核心公式与前置定理

**1. 偏导数的定义**

$$\frac{\partial z}{\partial x}\Big|_{(x_0,y_0)}=\lim\limits_{\Delta x\to0}\frac{f(x_0+\Delta x,y_0)-f(x_0,y_0)}{\Delta x}$$

把 $y$ 固定在 $y_0$，只让 $x$ 变化，$z=f(x,y_0)$ 就是 $x$ 的一元函数，对它求导就是 $z$ 对 $x$ 的偏导数；对 $y$ 的偏导数同理。常用记号：$\dfrac{\partial z}{\partial x}$、$z_x$、$f_x(x,y)$。考试中直接“求导”即可，不需要用定义算极限。

**2. 求偏导数的操作**

对 $x$ 求偏导时把 $y$ 看成常数，对 $y$ 求偏导时把 $x$ 看成常数，一元函数的求导公式和法则（见 [2.4](../ch02/04-derivative-rules-higher-order.md)）全部照用，例如

$$\frac{\partial}{\partial x}\left(x^{a}y^{b}\right)=a x^{a-1}y^{b},\qquad \frac{\partial}{\partial x}\left(e^{xy}\right)=y e^{xy},\qquad \frac{\partial}{\partial x}\left(\sin(xy)\right)=y\cos(xy)$$

后两个式子里 $xy$ 是中间变量，要乘上它对 $x$ 的导数 $y$。三元函数 $u=f(x,y,z)$ 同理：对哪个变量求导，另外两个都看成常数。

**3. 二阶偏导数**

$$\frac{\partial^{2}z}{\partial x^{2}}=\frac{\partial}{\partial x}\left(\frac{\partial z}{\partial x}\right),\qquad \frac{\partial^{2}z}{\partial x\partial y}=\frac{\partial}{\partial y}\left(\frac{\partial z}{\partial x}\right),\qquad \frac{\partial^{2}z}{\partial y^{2}}=\frac{\partial}{\partial y}\left(\frac{\partial z}{\partial y}\right)$$

$\dfrac{\partial^{2}z}{\partial x\partial y}$（记作 $z_{xy}$、$f_{xy}$）是先对 $x$、再对 $y$ 求偏导，一共有四个二阶偏导数。当两个混合偏导数连续时，$z_{xy}=z_{yx}$。

求二阶偏导时，一阶偏导数里的 $x$、$y$ 仍然是变量：系数里含 $y$ 的项（如 $y x^{y-1}$ 中的因子 $y$）再对 $y$ 求导时要用乘积法则。

**4. 幂指函数 $x^{y}$**

对 $x$ 求偏导时 $y$ 是常数，$x^{y}$ 是幂函数：$\dfrac{\partial}{\partial x}x^{y}=y x^{y-1}$；对 $y$ 求偏导时 $x$ 是常数，$x^{y}$ 是指数函数：$\dfrac{\partial}{\partial y}x^{y}=x^{y}\ln x$。

## 三、实战解题套路

**求一阶偏导数（两步）**

1. 认准对谁求导：对 $x$ 求导时把 $y$ 当常数，对 $y$ 求导时把 $x$ 当常数。
2. 按一元函数法则求导：四则运算、复合函数法则照用，复合的部分要乘上中间变量的导数。

**求二阶偏导数（三步）**

1. 先求出全部一阶偏导数 $z_x$、$z_y$。
2. 对 $z_x$ 再求导得 $z_{xx}$、$z_{xy}$，对 $z_y$ 再求导得 $z_{yx}$、$z_{yy}$。
3. 求二阶偏导时，一阶偏导数里的 $x$、$y$ 仍是变量，含 $y$ 的系数要用乘积法则处理。

**在某点求值**：先求出偏导函数，再代入点的坐标；不要先代入再求导。

**选填速解**

- 填空题只问某一个偏导数时，只算那一个，不必把其余的都求出来。
- 在一点的偏导数值：先把偏导函数化简，再代值。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　设 $z=x^{3}y^{2}-xy+y^{3}$，则 $\dfrac{\partial z}{\partial x}=$　　　，$\dfrac{\partial z}{\partial y}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　对 $x$ 求偏导，$y$ 看成常数：$x^{3}y^{2}$、$-xy$ 对 $x$ 的导数分别是 $3x^{2}y^{2}$、$-y$，$y^{3}$ 是常数，导数为 $0$：

$$\frac{\partial z}{\partial x}=3x^{2}y^{2}-y$$

对 $y$ 求偏导，$x$ 看成常数：$x^{3}y^{2}$、$-xy$、$y^{3}$ 对 $y$ 的导数分别是 $2x^{3}y$、$-x$、$3y^{2}$：

$$\frac{\partial z}{\partial y}=2x^{3}y-x+3y^{2}$$

</details>

**例 2**（难度：中 · 填空题）　设 $z=\arctan\dfrac{y}{x}$，则 $\dfrac{\partial z}{\partial x}=$　　　，$\dfrac{\partial z}{\partial y}=$　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　外层 $\arctan u$ 的导数是 $\dfrac{1}{1+u^{2}}$，再乘上内层 $u=\dfrac{y}{x}$ 对相应变量的导数（见 [2.4](../ch02/04-derivative-rules-higher-order.md)）。

对 $x$ 求偏导：$\dfrac{\partial}{\partial x}\left(\dfrac{y}{x}\right)=-\dfrac{y}{x^{2}}$，

$$\frac{\partial z}{\partial x}=\frac{1}{1+\left(\dfrac{y}{x}\right)^{2}}\cdot\left(-\frac{y}{x^{2}}\right)=-\frac{y}{x^{2}+y^{2}}$$

对 $y$ 求偏导：$\dfrac{\partial}{\partial y}\left(\dfrac{y}{x}\right)=\dfrac{1}{x}$，

$$\frac{\partial z}{\partial y}=\frac{1}{1+\left(\dfrac{y}{x}\right)^{2}}\cdot\frac{1}{x}=\frac{x}{x^{2}+y^{2}}$$

两步化简都用 $1+\left(\dfrac{y}{x}\right)^{2}=\dfrac{x^{2}+y^{2}}{x^{2}}$。

</details>

**例 3**（难度：高 · 计算题）　设 $z=x^{y}$（$x>0$），求 $z$ 的全部一阶、二阶偏导数，并求 $\dfrac{\partial^{2}z}{\partial x\partial y}\Big|_{(e,2)}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 一阶偏导数。对 $x$ 求偏导时 $y$ 是常数，$x^{y}$ 是幂函数；对 $y$ 求偏导时 $x$ 是常数，$x^{y}$ 是指数函数：

   $$\frac{\partial z}{\partial x}=y x^{y-1},\qquad \frac{\partial z}{\partial y}=x^{y}\ln x$$

2. $z_{xx}$：对 $y x^{y-1}$ 再对 $x$ 求导，$y$、$y-1$ 都是常数：

   $$\frac{\partial^{2}z}{\partial x^{2}}=y(y-1)x^{y-2}$$

3. $z_{xy}$：对 $y x^{y-1}$ 再对 $y$ 求导，因子 $y$ 和 $x^{y-1}$ 都含 $y$，要用乘积法则，其中 $\dfrac{\partial}{\partial y}x^{y-1}=x^{y-1}\ln x$：

   $$\frac{\partial^{2}z}{\partial x\partial y}=x^{y-1}+y\cdot x^{y-1}\ln x=x^{y-1}\left(1+y\ln x\right)$$

4. $z_{yy}$：对 $x^{y}\ln x$ 再对 $y$ 求导，$\ln x$ 是常数：

   $$\frac{\partial^{2}z}{\partial y^{2}}=x^{y}\ln^{2}x$$

   另一个混合偏导数 $z_{yx}$ 与 $z_{xy}$ 相同。

5. 代入 $(e,2)$：$x=e$ 时 $\ln x=1$，$e^{2-1}=e$，

   $$\frac{\partial^{2}z}{\partial x\partial y}\Big|_{(e,2)}=e^{1}\times(1+2\times1)=3e$$

</details>

**⚠ 高频失分点**

1. **对 $x$ 求偏导时把 $y$ 也当变量**（例 1）。$\dfrac{\partial}{\partial x}\left(x^{3}y^{2}\right)=3x^{2}y^{2}$，不是 $3x^{2}y^{2}+2x^{3}y$；若多出这一项，在点 $(1,2)$ 处会得到 $z_x=14$，而正确值是 $3\times1\times4-2=10$。
2. **复合函数漏乘内层导数**（例 2）。$\arctan\dfrac{y}{x}$ 对 $x$ 求偏导，不能只写 $\dfrac{1}{1+\left(\frac{y}{x}\right)^{2}}$：在点 $(1,1)$ 处它等于 $\dfrac{1}{2}$，而正确值是 $\dfrac{1}{2}\times\left(-\dfrac{1}{1}\right)=-\dfrac{1}{2}$，漏掉的正是内层导数 $-\dfrac{y}{x^{2}}$。
3. **幂指函数套错求导公式，或求二阶偏导时漏乘积法则**（例 3）。对 $y$ 求偏导时 $x^{y}$ 是指数函数，$\dfrac{\partial z}{\partial y}=x^{y}\ln x$；套幂函数公式得到的 $yx^{y-1}$ 在 $(e,2)$ 处是 $2e$，正确值是 $e^{2}$。求 $z_{xy}$ 时 $yx^{y-1}$ 的两个因子都含 $y$，只写成 $x^{y-1}$ 在 $(e,2)$ 处是 $e$，正确值是 $3e$。

## 五、同类变式题

**变式题**　设 $u=x^{yz}$（$x>0$），则 $\dfrac{\partial u}{\partial y}=$　　　，$\dfrac{\partial u}{\partial z}=$　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：三元函数同理，对 $y$ 求偏导时 $x$、$z$ 看成常数，$x^{yz}$ 是指数函数，导数为 $x^{yz}\ln x$ 再乘指数 $yz$ 对 $y$ 的导数；对 $z$ 求偏导同理。

**答案**：$\dfrac{\partial u}{\partial y}=zx^{yz}\ln x$，$\dfrac{\partial u}{\partial z}=yx^{yz}\ln x$。

</details>

---

**关联题型**：[4.3 全微分的计算](./03-total-differential.md)　｜　[4.4 可微、偏导数存在、连续的关系](./04-differentiable-continuous.md)　｜　[4.5 多元复合函数的求导法则（链式法则）](./05-chain-rule.md)　｜　一元函数的求导法则见 [2.4](../ch02/04-derivative-rules-higher-order.md)
