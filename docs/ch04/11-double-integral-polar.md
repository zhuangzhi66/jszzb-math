---
description: 江苏专转本高数题型 4.11「极坐标下计算二重积分」：常见落点 计算题，常见分值 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 4.11 极坐标下计算二重积分

> ⭐⭐⭐ ｜ 常见落点：计算题 ｜ 常见分值：8 分

## 一、考情与题型特征

- **常考形式**：计算题。区域是圆、圆环、扇形或它们的一部分（包括圆心不在原点的圆），被积函数含 $x^{2}+y^{2}$、$e^{x^{2}+y^{2}}$、$\sin\sqrt{x^{2}+y^{2}}$ 等；有时以直角坐标的二次积分形式给出，要自己识别出该用极坐标。
- **识别信号**：$D$ 的边界含 $x^{2}+y^{2}=R^{2}$、$x^{2}+y^{2}=2ax$；被积函数含 $x^{2}+y^{2}$ 或 $\sqrt{x^{2}+y^{2}}$；直角坐标下出现 $\int e^{-x^{2}}\,\mathrm{d}x$ 这类积不出来的积分。
- **本质**：换元 $x=r\cos\theta$，$y=r\sin\theta$，面积元素换成 $r\,\mathrm{d}r\,\mathrm{d}\theta$（千万别漏 $r$），再把 $r$、$\theta$ 的范围找对。

## 二、核心公式与前置定理

**1. 极坐标与面积元素**

$$x=r\cos\theta,\qquad y=r\sin\theta,\qquad x^{2}+y^{2}=r^{2}\qquad(r\ge0)$$

$$\iint_{D}f(x,y)\,\mathrm{d}\sigma=\iint_{D}f(r\cos\theta,\ r\sin\theta)\,r\,\mathrm{d}r\,\mathrm{d}\theta$$

**2. 常见区域的 $\theta$、$r$ 范围**

| 区域 $D$ | $\theta$ 的范围 | $r$ 的范围 |
|---|---|---|
| 圆盘 $x^{2}+y^{2}\le R^{2}$ | $0\le\theta\le2\pi$ | $0\le r\le R$ |
| 圆环 $r_{1}^{2}\le x^{2}+y^{2}\le r_{2}^{2}$ | $0\le\theta\le2\pi$ | $r_{1}\le r\le r_{2}$ |
| 扇形（半径 $R$，夹角 $\alpha\le\theta\le\beta$） | $\alpha\le\theta\le\beta$ | $0\le r\le R$ |
| 圆盘 $x^{2}+y^{2}\le2ax$（圆心 $(a,0)$，半径 $a$，$a>0$） | $-\dfrac{\pi}{2}\le\theta\le\dfrac{\pi}{2}$ | $0\le r\le2a\cos\theta$ |
| 圆盘 $x^{2}+y^{2}\le2ay$（圆心 $(0,a)$，半径 $a$，$a>0$） | $0\le\theta\le\pi$ | $0\le r\le2a\sin\theta$ |

后两行由边界方程 $x^{2}+y^{2}=2ax$ 代入极坐标得 $r^{2}=2ar\cos\theta$，即 $r=2a\cos\theta$（要求 $\cos\theta\ge0$）；另一行同理。

**3. 什么时候用极坐标**

区域是圆域、圆环、扇形及其部分，或者被积函数含 $x^{2}+y^{2}$、$\sqrt{x^{2}+y^{2}}$、$e^{\pm(x^{2}+y^{2})}$、$\ln\left(1+x^{2}+y^{2}\right)$、$\sin\sqrt{x^{2}+y^{2}}$ 等，两者具备其一就优先考虑极坐标；两者都具备时几乎必用。

**4. 由二次积分化为极坐标**

把 $x=r\cos\theta$、$y=r\sin\theta$ 代入被积函数和积分限，并把 $\mathrm{d}x\,\mathrm{d}y$ 换成 $r\,\mathrm{d}r\,\mathrm{d}\theta$。

## 三、实战解题套路

- **Step 1 判断**：看区域（圆、圆环、扇形）和被积函数（含 $x^{2}+y^{2}$）。（采分点：选用极坐标）
- **Step 2 定范围**：把边界曲线换成极坐标方程，写出 $\alpha\le\theta\le\beta$，$r_{1}(\theta)\le r\le r_{2}(\theta)$；从原点引一条射线穿过 $D$，先碰到的是下限，后碰到的是上限。（采分点：$\theta$、$r$ 的范围）
- **Step 3 代公式**：被积函数换成 $r$、$\theta$ 的式子，乘上 $r$，写成“先对 $r$、后对 $\theta$”的二次积分。（采分点：二次积分）
- **Step 4 计算两次定积分**：对 $r$ 积分时 $\theta$ 当常数（往往要凑微分或分部积分，见 [3.2](../ch03/02-substitution-first.md)、[3.4](../ch03/04-integration-by-parts.md)），再对 $\theta$ 积分。（采分点：结果）

**选填速解**

- 圆心在原点的整圆、圆环上，$\theta$ 的范围都是 $0\le\theta\le2\pi$，这一步的积分只是乘 $2\pi$，可以留到最后。
- 半圆、四分之一圆：$\theta$ 的范围分别是长度为 $\pi$、$\dfrac{\pi}{2}$ 的区间。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 计算题）　计算 $\iint_{D}e^{-(x^{2}+y^{2})}\,\mathrm{d}\sigma$，其中 $D=\{(x,y)\mid x^{2}+y^{2}\le1\}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 极坐标：$D$ 为 $0\le\theta\le2\pi$，$0\le r\le1$；$e^{-(x^{2}+y^{2})}=e^{-r^{2}}$，$\mathrm{d}\sigma=r\,\mathrm{d}r\,\mathrm{d}\theta$。
2. 化为二次积分：

   $$\iint_{D}e^{-(x^{2}+y^{2})}\,\mathrm{d}\sigma=\int_{0}^{2\pi}\mathrm{d}\theta\int_{0}^{1}e^{-r^{2}}\cdot r\,\mathrm{d}r$$

3. 内层凑微分 $r\,\mathrm{d}r=\dfrac{1}{2}\mathrm{d}\left(r^{2}\right)$：

   $$\int_{0}^{1}r e^{-r^{2}}\,\mathrm{d}r=-\frac{1}{2}\left[e^{-r^{2}}\right]_{0}^{1}=\frac{1}{2}\left(1-\frac{1}{e}\right)$$

4. 外层：$\int_{0}^{2\pi}\dfrac{1}{2}\left(1-\dfrac{1}{e}\right)\mathrm{d}\theta=2\pi\times\dfrac{1}{2}\left(1-\dfrac{1}{e}\right)=\pi\left(1-\dfrac{1}{e}\right)$。

</details>

**例 2**（难度：中 · 计算题）　计算 $\iint_{D}\sqrt{x^{2}+y^{2}}\,\mathrm{d}\sigma$，其中 $D=\{(x,y)\mid x^{2}+y^{2}\le2x\}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 区域：$x^{2}+y^{2}=2x$ 即 $(x-1)^{2}+y^{2}=1$，是圆心在 $(1,0)$、半径为 $1$ 的圆，整个圆在 $x\ge0$ 的一侧。
2. 极坐标范围：把边界方程用 $x=r\cos\theta$，$y=r\sin\theta$ 代入，得 $r^{2}=2r\cos\theta$，即 $r=2\cos\theta$，要求 $\cos\theta\ge0$，所以 $-\dfrac{\pi}{2}\le\theta\le\dfrac{\pi}{2}$，$0\le r\le2\cos\theta$。
3. 化为二次积分（$\sqrt{x^{2}+y^{2}}=r$）：

   $$\iint_{D}\sqrt{x^{2}+y^{2}}\,\mathrm{d}\sigma=\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\mathrm{d}\theta\int_{0}^{2\cos\theta}r\cdot r\,\mathrm{d}r$$

4. 内层：$\int_{0}^{2\cos\theta}r^{2}\,\mathrm{d}r=\dfrac{8\cos^{3}\theta}{3}$。
5. 外层：$\cos^{3}\theta$ 是偶函数，$\int\cos^{3}\theta\,\mathrm{d}\theta=\int\left(1-\sin^{2}\theta\right)\mathrm{d}\left(\sin\theta\right)=\sin\theta-\dfrac{\sin^{3}\theta}{3}$，

   $$\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\frac{8}{3}\cos^{3}\theta\,\mathrm{d}\theta=\frac{8}{3}\times2\int_{0}^{\frac{\pi}{2}}\cos^{3}\theta\,\mathrm{d}\theta=\frac{16}{3}\left[\sin\theta-\frac{\sin^{3}\theta}{3}\right]_{0}^{\frac{\pi}{2}}=\frac{16}{3}\times\frac{2}{3}=\frac{32}{9}$$

</details>

**例 3**（难度：高 · 计算题）　计算 $\iint_{D}\sin\sqrt{x^{2}+y^{2}}\,\mathrm{d}\sigma$，其中 $D=\{(x,y)\mid\pi^{2}\le x^{2}+y^{2}\le4\pi^{2}\}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 极坐标：$D$ 是圆环 $\pi\le r\le2\pi$，$0\le\theta\le2\pi$；$\sin\sqrt{x^{2}+y^{2}}=\sin r$。
2. 化为二次积分：

   $$\iint_{D}\sin\sqrt{x^{2}+y^{2}}\,\mathrm{d}\sigma=\int_{0}^{2\pi}\mathrm{d}\theta\int_{\pi}^{2\pi}r\sin r\,\mathrm{d}r$$

3. 内层用分部积分（见 [3.4](../ch03/04-integration-by-parts.md)）：取 $u=r$，$\mathrm{d}v=\sin r\,\mathrm{d}r$，则 $v=-\cos r$，

   $$\int_{\pi}^{2\pi}r\sin r\,\mathrm{d}r=\left[-r\cos r+\sin r\right]_{\pi}^{2\pi}=(-2\pi)-\pi=-3\pi$$

   其中 $-r\cos r$ 在 $r=2\pi$ 处是 $-2\pi$，在 $r=\pi$ 处是 $-\pi\cdot(-1)=\pi$。
4. 外层：$2\pi\times(-3\pi)=-6\pi^{2}$。结果为负，是因为在 $[\pi,2\pi]$ 上 $\sin r<0$。

</details>

**⚠ 高频失分点**

1. **漏乘 $r$**（例 1）。极坐标下 $\mathrm{d}\sigma=r\,\mathrm{d}r\,\mathrm{d}\theta$，被积函数整体要再乘一个 $r$。例 1 漏乘后变成 $\int_{0}^{1}e^{-r^{2}}\,\mathrm{d}r$，根本积不出来；即使能积，结果也是错的：单位圆盘上 $\iint_{D}\left(x^{2}+y^{2}\right)\mathrm{d}\sigma$ 的正确值是 $\int_{0}^{2\pi}\mathrm{d}\theta\int_{0}^{1}r^{3}\,\mathrm{d}r=\dfrac{\pi}{2}$，漏乘 $r$ 会得 $\dfrac{2\pi}{3}$。
2. **圆心不在原点的圆，$\theta$ 范围写错**（例 2）。$r=2\cos\theta$ 要求 $\cos\theta\ge0$，即 $\theta\in\left[-\dfrac{\pi}{2},\dfrac{\pi}{2}\right]$。若习惯性地写成 $0\le\theta\le\pi$，则在 $\dfrac{\pi}{2}<\theta\le\pi$ 这一段 $\cos\theta<0$，$r$ 没有正解，照算下去会多出负的部分：$\int_{0}^{\pi}\cos^{3}\theta\,\mathrm{d}\theta=0$，于是错得 $0$，正确值是 $\dfrac{32}{9}$。
3. **分部积分后代入端点的符号出错**（例 3）。$\left[-r\cos r\right]_{\pi}^{2\pi}$：$r=\pi$ 时 $-\pi\cos\pi=+\pi$，若误算成 $-\pi$，内层会得 $-2\pi+\pi=-\pi$，最终错成 $-2\pi^{2}$；正确的是 $(-2\pi)-\pi=-3\pi$，最终 $-6\pi^{2}$。

## 五、同类变式题

**变式题**　计算 $\iint_{D}\left(x^{2}+y^{2}\right)\mathrm{d}\sigma$，其中 $D=\{(x,y)\mid 1\le x^{2}+y^{2}\le4\}$.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：圆环 $1\le r\le2$，$0\le\theta\le2\pi$，被积函数乘上 $r$ 之后是 $r^{3}$。

**答案**：$\dfrac{15\pi}{2}$。

</details>

---

**关联题型**：[4.10 直角坐标下计算二重积分](./10-double-integral-cartesian.md)　｜　[4.9 二重积分的概念、性质与交换积分次序](./09-double-integral-concept.md)　｜　凑微分与分部积分见 [3.2](../ch03/02-substitution-first.md)、[3.4](../ch03/04-integration-by-parts.md)
