---
description: 江苏专转本高数题型 6.3「齐次方程」：常见落点 填空题、计算题，常见分值 填空 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 6.3 齐次方程

> ⭐⭐ ｜ 常见落点：填空题、计算题 ｜ 常见分值：填空 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题、计算题“求通解”或“求满足初始条件的特解”，常以 $xy'=y+\cdots$、$\left(x^{2}+y^{2}\right)\mathrm{d}x=xy\,\mathrm{d}y$ 这类外形出现。
- **识别信号**：解出 $y'$ 后，右端每一项都能写成 $\dfrac{y}{x}$ 的函数，例如 $\dfrac{y}{x}+\tan\dfrac{y}{x}$、$\dfrac{x^{2}+y^{2}}{xy}$、$\dfrac{x+y}{x-y}$；检验办法是 $x$、$y$ 同乘一个数后右端不变。
- **本质**：令 $u=\dfrac{y}{x}$，把方程变成关于 $u$ 与 $x$ 的可分离变量方程（6.2）。

## 二、核心公式与前置定理

**1. 标准形式**

$$\frac{dy}{dx}=\varphi\left(\frac{y}{x}\right)$$

右端只通过 $\dfrac{y}{x}$ 出现的方程称为齐次方程。这里的“齐次”指“右端可写成 $\dfrac{y}{x}$ 的函数”，与 6.6 中“齐次线性方程”（右端为 $0$）不是一回事。

**2. 代换**

令 $u=\dfrac{y}{x}$，即 $y=ux$。注意 $u$ 仍是 $x$ 的函数，由乘积求导法则

$$\frac{dy}{dx}=u+x\frac{du}{dx}$$

**3. 化为可分离变量方程**

代入 $u+x\dfrac{du}{dx}=\varphi(u)$，移项得

$$\frac{du}{\varphi(u)-u}=\frac{dx}{x}$$

积分后把 $u$ 换回 $\dfrac{y}{x}$，就是通解。

## 三、实战解题套路

- **Step 1 化标准形并识别**：解出 $y'$，确认右端只通过 $\dfrac{y}{x}$ 出现。（采分点：类型识别）
- **Step 2 换元**：令 $u=\dfrac{y}{x}$，代入 $y=ux$、$y'=u+xu'$，消去两边的 $u$。（采分点：$y'=u+xu'$ 写对）
- **Step 3 分离变量、积分**：$u$ 移到一边、$x$ 移到另一边，两边积分。（采分点：积分正确）
- **Step 4 回代**：把 $u$ 换成 $\dfrac{y}{x}$，得通解。（采分点：通解）
- **Step 5 定常数**：有初始条件时代入定 $C$。（采分点：特解）

**选填速解**

- 看到 $\dfrac{y}{x}$、$\tan\dfrac{y}{x}$、$\ln\dfrac{y}{x}$、$\dfrac{x^{2}+y^{2}}{xy}$，直接令 $u=\dfrac{y}{x}$。
- 换元后先检查一件事：$y'$ 写的是 $u+xu'$，不是 $u$。这是本题型最主要的丢分点。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　微分方程 $y'=\dfrac{y}{x}+\tan\dfrac{y}{x}$ 的通解为　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　右端是 $\dfrac{y}{x}$ 的函数，是齐次方程。令 $u=\dfrac{y}{x}$，则 $y'=u+x\dfrac{du}{dx}$，代入得

$$u+x\frac{du}{dx}=u+\tan u$$

消去两边的 $u$，分离变量：

$$\frac{\mathrm{d}u}{\tan u}=\frac{\mathrm{d}x}{x}$$

两边积分，其中 $\int\dfrac{\mathrm{d}u}{\tan u}=\int\cot u\,\mathrm{d}u=\ln\lvert\sin u\rvert$，得

$$\ln\lvert\sin u\rvert=\ln\lvert x\rvert+C_1\qquad\Rightarrow\qquad\sin u=Cx$$

把 $u=\dfrac{y}{x}$ 代回，通解为

$$\sin\frac{y}{x}=Cx$$

</details>

**例 2**（难度：中 · 计算题）　求微分方程 $xy'=y\left(1+\ln\dfrac{y}{x}\right)$ 满足初始条件 $y\big\vert_{x=1}=e^{2}$ 的特解。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 化标准形：两边除以 $x$，得 $y'=\dfrac{y}{x}\left(1+\ln\dfrac{y}{x}\right)$，是齐次方程。令 $u=\dfrac{y}{x}$，$y'=u+x\dfrac{du}{dx}$：

   $$u+x\frac{du}{dx}=u(1+\ln u)$$

2. 消去两边的 $u$，分离变量：

   $$x\frac{du}{dx}=u\ln u\qquad\Rightarrow\qquad\frac{\mathrm{d}u}{u\ln u}=\frac{\mathrm{d}x}{x}$$

3. 两边积分，左边凑微分 $\dfrac{\mathrm{d}u}{u}=\mathrm{d}(\ln u)$：

   $$\ln\lvert\ln u\rvert=\ln\lvert x\rvert+C_1\qquad\Rightarrow\qquad\ln u=Cx$$

4. 回代：$\dfrac{y}{x}=e^{Cx}$，通解为 $y=xe^{Cx}$。
5. 定常数：代入 $x=1$、$y=e^{2}$，得 $e^{2}=e^{C}$，所以 $C=2$。

所求特解为 $y=xe^{2x}$。

</details>

**例 3**（难度：高 · 计算题）　求微分方程 $\left(x^{2}+y^{2}\right)\mathrm{d}x-xy\,\mathrm{d}y=0$ 满足初始条件 $y\big\vert_{x=1}=2$ 的特解。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 化标准形：移项，两边同除以 $x\,\mathrm{d}x$（$x\ne 0$）：

   $$\frac{dy}{dx}=\frac{x^{2}+y^{2}}{xy}=\frac{x}{y}+\frac{y}{x}$$

   右端只通过 $\dfrac{y}{x}$ 出现，是齐次方程。

2. 换元：令 $u=\dfrac{y}{x}$，$y'=u+x\dfrac{du}{dx}$：

   $$u+x\frac{du}{dx}=\frac{1}{u}+u$$

3. 消去 $u$，分离变量并积分：

   $$u\,\mathrm{d}u=\frac{\mathrm{d}x}{x}\qquad\Rightarrow\qquad\frac{u^{2}}{2}=\ln\lvert x\rvert+C$$

4. 回代 $u=\dfrac{y}{x}$，得通解

   $$\frac{y^{2}}{2x^{2}}=\ln\lvert x\rvert+C$$

5. 定常数：代入 $x=1$、$y=2$，左边为 $\dfrac{4}{2}=2$，右边为 $C$，所以 $C=2$。

所求特解为

$$\frac{y^{2}}{2x^{2}}=\ln\lvert x\rvert+2$$

即 $y^{2}=2x^{2}\left(\ln\lvert x\rvert+2\right)$。初始点 $x=1$ 在 $x>0$ 一侧，$\lvert x\rvert=x$；又因 $y\big\vert_{x=1}=2>0$ 取正支，也可写成 $y=x\sqrt{2\ln x+4}$。

</details>

**⚠ 高频失分点**

1. **把 $y'=u+xu'$ 写成 $y'=u$**（例 1、例 3）。$u=\dfrac{y}{x}$ 仍是 $x$ 的函数，求导必须用乘积法则。例 1 中若令 $y'=u$，方程变成 $\tan u=0$，只剩 $y=k\pi x$ 这类特解，通解全部丢失；例 3 中则变成 $u=\dfrac{1}{u}+u$，即 $\dfrac{1}{u}=0$，无解。
2. **对微分形式直接“两边积分”**（例 3）。$\left(x^{2}+y^{2}\right)\mathrm{d}x=xy\,\mathrm{d}y$ 不能积成 $\int\left(x^{2}+y^{2}\right)\mathrm{d}x=\int xy\,\mathrm{d}y$ 后把 $y$、$x$ 分别当常数，因为 $y$ 是 $x$ 的函数。按这种错法会得到 $\dfrac{x^{3}}{3}+xy^{2}=\dfrac{xy^{2}}{2}+C$，即 $\dfrac{x^{3}}{3}+\dfrac{xy^{2}}{2}=C$；而把例 3 的特解代入左端得 $x^{3}\left(\ln x+\dfrac{7}{3}\right)$，并不是常数。
3. **化简对数时丢掉一层 $\ln$**（例 2）。$\ln\lvert\ln u\rvert=\ln\lvert x\rvert+C_1$ 取指数得 $\ln u=Cx$，再取一次才是 $u=e^{Cx}$；若直接写成 $u=Cx$，得到 $y=Cx^{2}$，代入方程左端为 $2Cx^{2}$、右端为 $Cx^{2}\left(1+\ln Cx\right)$，并不相等。

## 五、同类变式题

**变式题**　求微分方程 $y'=\dfrac{x+y}{x-y}$ 的通解。

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：令 $u=\dfrac{y}{x}$，得 $x\dfrac{du}{dx}=\dfrac{1+u^{2}}{1-u}$，分离成 $\left(\dfrac{1}{1+u^{2}}-\dfrac{u}{1+u^{2}}\right)\mathrm{d}u=\dfrac{\mathrm{d}x}{x}$，积分后把 $u$ 换回 $\dfrac{y}{x}$。

**答案**：$\arctan\dfrac{y}{x}-\dfrac{1}{2}\ln\left(x^{2}+y^{2}\right)=C$。

</details>

---

**关联题型**：[6.2 可分离变量的微分方程](./02-separable.md)　｜　[6.4 一阶线性微分方程](./04-first-order-linear.md)
