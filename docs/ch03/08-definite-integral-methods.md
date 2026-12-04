---
description: 江苏专转本高数题型 3.8「牛顿-莱布尼茨公式与定积分的换元、分部积分法」：常见落点 计算题，常见分值 计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 3.8 牛顿-莱布尼茨公式与定积分的换元、分部积分法

> ⭐⭐⭐ ｜ 常见落点：计算题 ｜ 常见分值：计算 8 分

## 一、考情与题型特征

- **常考形式**：计算题“计算定积分”；被积函数与不定积分类似（需要换元或分部），多一步“代入上下限”。
- **识别信号**：记号 $\int_{a}^{b}$；被积函数含根式、复合函数或乘积。
- **本质**：求出原函数（或用定积分的换元、分部），再代入上下限相减。定积分换元时，换元必换限。

## 二、核心公式与前置定理

**1. 牛顿-莱布尼茨公式**

设 $F(x)$ 是 $f(x)$ 在 $[a,b]$ 上的一个原函数，则

$$\int_{a}^{b}f(x)\,\mathrm{d}x=F(b)-F(a)$$

记号 $F(x)\Big|_{a}^{b}$ 表示 $F(b)-F(a)$。

**2. 定积分的换元法**

设 $x=\varphi(t)$ 满足 $\varphi(\alpha)=a$、$\varphi(\beta)=b$，且在对应区间上单调、有连续导数，则

$$\int_{a}^{b}f(x)\,\mathrm{d}x=\int_{\alpha}^{\beta}f[\varphi(t)]\varphi'(t)\,\mathrm{d}t$$

换元之后直接对新变量 $t$ 的上下限积分，不必换回 $x$。

**3. 定积分的分部积分法**

$$\int_{a}^{b}u\,\mathrm{d}v=\left[uv\right]_{a}^{b}-\int_{a}^{b}v\,\mathrm{d}u$$

## 三、实战解题套路

**计算定积分（四步）**

1. 化简被积函数（恒等变形、奇偶性，见 [3.6](./06-definite-integral-properties.md)）。
2. 选择方法：换元或分部（选 $u$ 的原则同 3.4）。
3. 若用换元 $x=\varphi(t)$：同时把上下限换成 $t$ 的上下限。
4. 用牛顿-莱布尼茨公式算出数值。

**换元法（三步）**

1. 设 $x=\varphi(t)$，求出对应的 $t$ 的上下限。
2. 写出新的被积表达式 $f[\varphi(t)]\varphi'(t)\,\mathrm{d}t$。
3. 对 $t$ 积分，代入新的上下限。

**选填速解**：能用几何意义、奇偶性直接得到结果的，不换元。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 计算题）　计算 $\int_{0}^{1}\left(x^{2}+e^{x}\right)\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**　原函数是 $\dfrac{x^{3}}{3}+e^{x}$，所以

$$\int_{0}^{1}\left(x^{2}+e^{x}\right)\mathrm{d}x=\left[\frac{x^{3}}{3}+e^{x}\right]_{0}^{1}=\left(\frac{1}{3}+e\right)-(0+1)=e-\frac{2}{3}$$

</details>

**例 2**（难度：中 · 计算题）　计算 $\int_{0}^{\pi}x\sin x\,\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**　被积函数是“幂 $\times$ 三角”，用分部积分法：取 $u=x$，$\mathrm{d}v=\sin x\,\mathrm{d}x$，则 $v=-\cos x$。

$$\int_{0}^{\pi}x\sin x\,\mathrm{d}x=\left[-x\cos x\right]_{0}^{\pi}+\int_{0}^{\pi}\cos x\,\mathrm{d}x=\left(-\pi\cos\pi-0\right)+\left[\sin x\right]_{0}^{\pi}=\pi+0=\pi$$

</details>

**例 3**（难度：高 · 计算题）　计算 $\int_{0}^{4}\dfrac{x}{1+\sqrt{x}}\,\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 换元去根号：令 $t=\sqrt{x}$，则 $x=t^{2}$，$\mathrm{d}x=2t\,\mathrm{d}t$。
2. 换限：$x=0$ 时 $t=0$；$x=4$ 时 $t=2$。
3. 代入：

   $$\int_{0}^{4}\frac{x}{1+\sqrt{x}}\,\mathrm{d}x=\int_{0}^{2}\frac{t^{2}}{1+t}\cdot 2t\,\mathrm{d}t=\int_{0}^{2}\frac{2t^{3}}{1+t}\,\mathrm{d}t$$

4. 把假分式化简：$\dfrac{2t^{3}}{1+t}=2\left(t^{2}-t+1\right)-\dfrac{2}{1+t}$，所以

   $$\int_{0}^{2}\left[2\left(t^{2}-t+1\right)-\frac{2}{1+t}\right]\mathrm{d}t=\left[\frac{2t^{3}}{3}-t^{2}+2t-2\ln(1+t)\right]_{0}^{2}=\frac{16}{3}-4+4-2\ln 3=\frac{16}{3}-2\ln 3$$

</details>

**⚠ 高频失分点**

1. **换元不换限**（例 3）。用 $x=\varphi(t)$ 换元后，上下限必须同时换成 $t$ 的值；仍用 $x$ 的上下限代入会得到错误结果。如果不换限，就必须换回原变量再代入。
2. **牛顿-莱布尼茨公式误写成“下减上”**。应当是 $F(b)-F(a)$，上限的值减下限的值，别写反。
3. **分部后漏掉边界项**（例 2）。定积分的分部积分公式是 $\left[uv\right]_{a}^{b}-\int_{a}^{b}v\,\mathrm{d}u$：先算出 $uv$ 在上下限的值，再算剩下的积分。

## 五、同类变式题

**变式题**　计算 $\int_{0}^{1}x e^{x}\,\mathrm{d}x$.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：分部积分得原函数 $(x-1)e^{x}$，代入上下限：$0-(-1)$。

**答案**：$1$。

</details>

---

**关联题型**：[3.3 第二类换元法：三角代换与根式代换](./03-substitution-second.md)　｜　[3.4 分部积分法](./04-integration-by-parts.md)　｜　[3.6 定积分的性质、几何意义与对称性简化](./06-definite-integral-properties.md)
