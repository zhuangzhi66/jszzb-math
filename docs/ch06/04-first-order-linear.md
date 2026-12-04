---
description: 江苏专转本高数题型 6.4「一阶线性微分方程」：常见落点 填空题、计算题，常见分值 填空 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 6.4 一阶线性微分方程

> ⭐⭐⭐ ｜ 常见落点：填空题、计算题 ｜ 常见分值：填空 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题“求通解”；计算题“求满足初始条件的特解”；6.5 的几何应用题、积分方程最后常化为这类方程。
- **识别信号**：$y$ 和 $y'$ 都是一次式，它们的系数只含 $x$，式中没有 $y^{2}$、$\sin y$、$yy'$ 之类。常见外形：$y'+P(x)y=Q(x)$、$xy'+y=\cdots$、$\left(x^{2}-1\right)y'+2xy=\cdots$；$y\,\mathrm{d}x+\left(x-y^{3}\right)\mathrm{d}y=0$ 这种要以 $y$ 为自变量才看得出是线性的。
- **本质**：方程两边同乘 $e^{\int P(x)\,\mathrm{d}x}$，左端就凑成一个积的导数 $\left[y\,e^{\int P(x)\mathrm{d}x}\right]'$，两边积分即可。

## 二、核心公式与前置定理

**1. 标准形式**

$$\frac{dy}{dx}+P(x)\,y=Q(x)$$

$Q(x)$ 不恒为 $0$ 时称为非齐次的；$Q(x)$ 恒为 $0$ 时称为齐次的，此时可直接分离变量（见 [6.2](./02-separable.md)）。

**2. 通解的结构**

$$y=Y+y^{\ast}$$

$Y$ 是对应齐次方程 $y'+P(x)y=0$ 的通解，$y^{\ast}$ 是非齐次方程的任意一个特解。

**3. 通解公式**

$$y=e^{-\int P(x)\,\mathrm{d}x}\left[\int Q(x)\,e^{\int P(x)\,\mathrm{d}x}\,\mathrm{d}x+C\right]$$

括号外的指数带负号，括号内的带正号；两处的 $\int P(x)\,\mathrm{d}x$ 取同一个原函数（不加常数）。

**4. 公式的来历：常数变易法**

先解对应的齐次方程 $y'+P(x)y=0$，分离变量得 $y=Ce^{-\int P(x)\,\mathrm{d}x}$；再把常数 $C$ 换成待定函数 $C(x)$，令

$$y=C(x)\,e^{-\int P(x)\,\mathrm{d}x}$$

代回非齐次方程，含 $C(x)$ 的两项正好消掉，只剩

$$C'(x)=Q(x)\,e^{\int P(x)\,\mathrm{d}x}$$

积分求出 $C(x)$，就是通解公式。

**5. 两边同乘 $e^{\int P(x)\,\mathrm{d}x}$**

把方程两边同乘 $e^{\int P(x)\,\mathrm{d}x}$，左端恰好成为积的导数：

$$\left[y\,e^{\int P(x)\,\mathrm{d}x}\right]'=Q(x)\,e^{\int P(x)\,\mathrm{d}x}$$

两边积分即可。常用的“凑积的导数”：$xy'+y=(xy)'$，$xy'-y=x^{2}\left(\dfrac{y}{x}\right)'$。

**6. 以 $y$ 为自变量**

若方程对 $y$ 不是一次的，而整理成

$$\frac{dx}{dy}+P(y)\,x=Q(y)$$

后对 $x$ 是一次的，就把 $x$ 看成 $y$ 的函数，公式中 $x$、$y$ 的角色互换即可。

## 三、实战解题套路

- **Step 1 化标准形**：把 $y'$ 的系数除掉，整理成 $y'+P(x)y=Q(x)$；看清 $P$ 的符号。（采分点：$P$、$Q$ 写对）
- **Step 2 求同乘的式子**：算出 $e^{\int P(x)\mathrm{d}x}$，对数结果化到最简，如 $e^{-\ln\lvert x\rvert}=\dfrac{1}{\lvert x\rvert}$。（采分点：该式正确）
- **Step 3 两边同乘并积分**：左端写成 $\left[y\,e^{\int P(x)\mathrm{d}x}\right]'$，右端是 $Q(x)e^{\int P(x)\mathrm{d}x}$ 的积分，加 $C$。（采分点：积分正确）
- **Step 4 解出 $y$**：两边除以 $e^{\int P(x)\mathrm{d}x}$，得通解。（采分点：通解）
- **Step 5 定常数**：代入初始条件解出 $C$。（采分点：特解）

**选填速解**

- $P(x)$ 为常数 $k$ 时公式直接心算：$y=e^{-kx}\left[\int Q(x)e^{kx}\,\mathrm{d}x+C\right]$。
- 左端能凑成积的导数（$xy'+y$、$xy'-y$ 等）时，直接用乘积法则，不必代公式。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　微分方程 $y'+y=e^{-x}$ 的通解为　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　$P(x)=1$，两边同乘 $e^{\int 1\,\mathrm{d}x}=e^{x}$：

$$e^{x}y'+e^{x}y=e^{x}e^{-x}=1\qquad\Rightarrow\qquad\left(e^{x}y\right)'=1$$

积分得 $e^{x}y=x+C$，所以通解为

$$y=\left(x+C\right)e^{-x}$$

</details>

**例 2**（难度：中 · 计算题）　求微分方程 $y'-\dfrac{y}{x}=x\sin x$ 满足初始条件 $y\big\vert_{x=\pi}=\pi$ 的特解。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 标准形式已就位：$P(x)=-\dfrac{1}{x}$，$Q(x)=x\sin x$。
2. 求同乘的式子：

   $$e^{\int-\frac{1}{x}\,\mathrm{d}x}=e^{-\ln\lvert x\rvert}=\frac{1}{\lvert x\rvert}$$

   初始点 $\pi>0$，在 $x>0$ 上取 $\dfrac{1}{x}$。
3. 两边同乘 $\dfrac{1}{x}$，左端凑成积的导数：

   $$\frac{xy'-y}{x^{2}}=\sin x\qquad\Rightarrow\qquad\left(\frac{y}{x}\right)'=\sin x$$

4. 积分得通解

   $$\frac{y}{x}=-\cos x+C$$

5. 定常数：代入 $x=\pi$、$y=\pi$，左边为 $1$，右边为 $-\cos\pi+C=1+C$，所以 $C=0$。

所求特解为 $y=-x\cos x$。

</details>

**例 3**（难度：高 · 计算题）　求微分方程 $y\,\mathrm{d}x+\left(x-y^{3}\right)\mathrm{d}y=0$ 的通解。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 化标准形：把 $\mathrm{d}y$ 除出来（$y\ne 0$）：

   $$y\frac{dx}{dy}+x=y^{3}$$

   式中 $y$ 带三次方，对 $y$ 不是一次的；但 $x$ 和 $\dfrac{dx}{dy}$ 都是一次式，把 $x$ 看成 $y$ 的函数，它就是一阶线性方程。两边除以 $y$ 得标准形式

   $$\frac{dx}{dy}+\frac{1}{y}\,x=y^{2}$$

2. 以 $y$ 为自变量：$P(y)=\dfrac{1}{y}$，同乘的式子为 $e^{\int\frac{1}{y}\mathrm{d}y}=e^{\ln\lvert y\rvert}=\lvert y\rvert$；乘 $y$ 与乘 $\lvert y\rvert$ 只差一个正负号，两边同乘不会改变方程，取 $y$。
3. 两边同乘 $y$，左端凑成积的导数（对 $y$ 求导）：

   $$y\frac{dx}{dy}+x=y^{3}\qquad\Rightarrow\qquad\frac{\mathrm{d}(xy)}{\mathrm{d}y}=y^{3}$$

4. 积分得通解

   $$xy=\frac{y^{4}}{4}+C$$

   也可解出 $x=\dfrac{y^{3}}{4}+\dfrac{C}{y}$。

</details>

**⚠ 高频失分点**

1. **同乘的式子只乘了左端**（例 1）。$y'+y=e^{-x}$ 两边同乘 $e^{x}$ 时右端也要乘：$e^{x}\cdot e^{-x}=1$，所以是 $\left(e^{x}y\right)'=1$。若右端漏乘而写成 $\left(e^{x}y\right)'=e^{-x}$，会得到 $y=Ce^{-x}-e^{-2x}$，代入方程左端是 $e^{-2x}$，并不等于 $e^{-x}$。
2. **没化成标准形式就取 $P$，符号弄反**（例 2）。$y'-\dfrac{y}{x}=x\sin x$ 中 $P(x)=-\dfrac{1}{x}$，两边同乘 $\dfrac{1}{x}$ 后左端凑成 $\left(\dfrac{y}{x}\right)'$；若把 $P$ 当成 $\dfrac{1}{x}$、两边同乘 $x$，左端是 $xy'-y$，并不是 $(xy)'$，两者相差 $-2y$，越乘越乱。
3. **认不出“以 $y$ 为自变量”的线性方程**（例 3）。判别办法：看未知函数及其导数是否都是一次式。例 3 整理成 $\dfrac{dy}{dx}=-\dfrac{y}{x-y^{3}}$ 时对 $y$ 不是一次式，而 $y\dfrac{dx}{dy}+x=y^{3}$ 对 $x$ 是一次式，所以应把 $x$ 看成 $y$ 的函数、以 $y$ 为自变量去套公式，求出的通解是 $x$ 关于 $y$ 的函数，不必再解出 $y$。

## 五、同类变式题

**变式题**　求微分方程 $\left(x^{2}-1\right)y'+2xy=\cos x$ 满足初始条件 $y\big\vert_{x=0}=1$ 的特解。

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：两边同除以 $x^{2}-1$ 化为标准形式，$P(x)=\dfrac{2x}{x^{2}-1}$，由 $\int P(x)\,\mathrm{d}x=\ln\lvert x^{2}-1\rvert$，两边同乘 $x^{2}-1$（差一个正负号不影响），左端凑成 $\left[\left(x^{2}-1\right)y\right]'$，积分后代入初始条件定 $C$。

**答案**：$y=\dfrac{\sin x-1}{x^{2}-1}$。

</details>

---

**关联题型**：[6.2 可分离变量的微分方程](./02-separable.md)　｜　[6.7 二阶常系数非齐次线性微分方程](./07-second-order-nonhomogeneous.md)　｜　换元积分法、分部积分法详见 [3.2](../ch03/02-substitution-first.md)～[3.4](../ch03/04-integration-by-parts.md)
