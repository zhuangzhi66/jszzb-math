---
description: 江苏专转本高数题型 3.2「第一类换元法（凑微分）」：常见落点 计算题，常见分值 计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 3.2 第一类换元法（凑微分）

> ⭐⭐⭐ ｜ 常见落点：计算题 ｜ 常见分值：计算 8 分

## 一、考情与题型特征

- **常考形式**：计算题“求 $\int f(x)\,\mathrm{d}x$”；它也是几乎所有不定积分计算的第一步。
- **识别信号**：被积函数是“复合函数乘内层导数”的结构，如 $x e^{x^{2}}$、$\dfrac{\ln x}{x}$、$\cos 3x$；或者稍作变形后能凑出这种结构。
- **本质**：把被积函数的一部分“收进”微分号，凑成 $\int f[\varphi(x)]\,\mathrm{d}[\varphi(x)]$，再套基本积分公式。

## 二、核心公式与前置定理

**1. 第一类换元法（凑微分）**

$$\int f[\varphi(x)]\varphi'(x)\,\mathrm{d}x=\int f[\varphi(x)]\,\mathrm{d}\left[\varphi(x)\right]$$

令 $u=\varphi(x)$，就化为 $\int f(u)\,\mathrm{d}u$。

**2. 常用凑微分式**

| 把谁凑进微分号 | 凑法 |
|---|---|
| 常数 | $\mathrm{d}x=\dfrac{1}{a}\mathrm{d}(ax+b)$ |
| $x\,\mathrm{d}x$ | $x\,\mathrm{d}x=\dfrac{1}{2}\mathrm{d}(x^{2})$ |
| $\dfrac{\mathrm{d}x}{x^{2}}$ | $\dfrac{\mathrm{d}x}{x^{2}}=-\mathrm{d}\left(\dfrac{1}{x}\right)$ |
| $\dfrac{\mathrm{d}x}{\sqrt{x}}$ | $\dfrac{\mathrm{d}x}{\sqrt{x}}=2\,\mathrm{d}(\sqrt{x})$ |
| $\dfrac{\mathrm{d}x}{x}$ | $\dfrac{\mathrm{d}x}{x}=\mathrm{d}(\ln\lvert x\rvert)$ |
| $e^{x}\,\mathrm{d}x$ | $e^{x}\,\mathrm{d}x=\mathrm{d}(e^{x})$ |
| $\cos x\,\mathrm{d}x$、$\sin x\,\mathrm{d}x$ | $\cos x\,\mathrm{d}x=\mathrm{d}(\sin x)$，$\sin x\,\mathrm{d}x=-\mathrm{d}(\cos x)$ |
| $\sec^{2}x\,\mathrm{d}x$ | $\sec^{2}x\,\mathrm{d}x=\mathrm{d}(\tan x)$ |
| $\dfrac{\mathrm{d}x}{1+x^{2}}$ | $\dfrac{\mathrm{d}x}{1+x^{2}}=\mathrm{d}(\arctan x)$ |

**3. 常用的扩展积分公式**

$$\int\frac{\mathrm{d}u}{a^{2}+u^{2}}=\frac{1}{a}\arctan\frac{u}{a}+C$$

## 三、实战解题套路

**凑微分（四步）**

1. **找复合部分**：被积函数中哪一部分是复合的（如 $e^{x^{2}}$、$\ln x$、$\sin 3x$），把它看作 $f(u)$，内层就是 $u=\varphi(x)$。
2. **看剩余部分**：剩下的因子是不是 $\varphi'(x)$，或者差一个常数倍。是常数倍就乘除补偿。
3. **凑微分并换元**：把 $\varphi'(x)\,\mathrm{d}x$ 写成 $\mathrm{d}u$，化为 $\int f(u)\,\mathrm{d}u$，用基本积分公式。
4. **回代**：把 $u$ 换回 $x$ 的表达式，结果带 $C$。

**先变形再凑**

被积函数不能直接凑时，先恒等变形：分子分母同乘除一个因子、配方、三角恒等式、多项式除法。

**选填速解**：检验的办法是对结果求导。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 计算题）　求 $\int(2x+1)^{10}\,\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**　把 $2x+1$ 看作 $u$，则 $\mathrm{d}u=2\,\mathrm{d}x$，即 $\mathrm{d}x=\dfrac{1}{2}\mathrm{d}u$：

$$\int(2x+1)^{10}\,\mathrm{d}x=\frac{1}{2}\int(2x+1)^{10}\,\mathrm{d}(2x+1)=\frac{1}{2}\cdot\frac{(2x+1)^{11}}{11}+C=\frac{(2x+1)^{11}}{22}+C$$

</details>

**例 2**（难度：中 · 计算题）　求 $\int x\sqrt{1+x^{2}}\,\mathrm{d}x$.

<details>
<summary>点击展开：解析</summary>

**解析**　复合部分是 $\sqrt{1+x^{2}}$，内层 $u=1+x^{2}$，$\mathrm{d}u=2x\,\mathrm{d}x$，剩余因子 $x\,\mathrm{d}x=\dfrac{1}{2}\mathrm{d}u$：

$$\int x\sqrt{1+x^{2}}\,\mathrm{d}x=\frac{1}{2}\int\sqrt{1+x^{2}}\,\mathrm{d}(1+x^{2})=\frac{1}{2}\cdot\frac{2}{3}\left(1+x^{2}\right)^{\frac{3}{2}}+C=\frac{1}{3}\left(1+x^{2}\right)^{\frac{3}{2}}+C$$

</details>

**例 3**（难度：高 · 计算题）　求 $\int\dfrac{\mathrm{d}x}{x^{2}+2x+5}$.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 分母的判别式 $4-20<0$，不能在实数范围内因式分解，先配方：

   $$x^{2}+2x+5=(x+1)^{2}+4$$

2. 把 $x+1$ 看作 $u$，则 $\mathrm{d}x=\mathrm{d}(x+1)$：

   $$\int\frac{\mathrm{d}x}{(x+1)^{2}+4}=\int\frac{\mathrm{d}(x+1)}{(x+1)^{2}+2^{2}}=\frac{1}{2}\arctan\frac{x+1}{2}+C$$

   用的是扩展公式 $\int\dfrac{\mathrm{d}u}{a^{2}+u^{2}}=\dfrac{1}{a}\arctan\dfrac{u}{a}+C$，其中 $a=2$。

</details>

**⚠ 高频失分点**

1. **系数补偿出错**（例 1）。$\mathrm{d}(2x+1)=2\,\mathrm{d}x$，换元后前面要乘 $\dfrac{1}{2}$；只换被积表达式、不补系数，是最常见的错误。
2. **内层找错**（例 2）。复合部分是 $\sqrt{1+x^{2}}$，内层是 $1+x^{2}$ 而不是 $x$；正确的凑法是 $x\,\mathrm{d}x=\dfrac{1}{2}\mathrm{d}(1+x^{2})$。
3. **分母不会先配方**（例 3）。判别式小于 $0$ 的二次三项式，要配成“平方加正常数”，才能用反正切公式。

## 五、同类变式题

**变式题**　求 $\int\dfrac{\mathrm{d}x}{\sqrt{x}\,(1+x)}$.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：$\dfrac{\mathrm{d}x}{\sqrt{x}}=2\,\mathrm{d}(\sqrt{x})$，令 $u=\sqrt{x}$，化为 $2\int\dfrac{\mathrm{d}u}{1+u^{2}}$。

**答案**：$2\arctan\sqrt{x}+C$。

</details>

---

**关联题型**：[3.3 第二类换元法：三角代换与根式代换](./03-substitution-second.md)　｜　[3.4 分部积分法](./04-integration-by-parts.md)　｜　[3.8 牛顿-莱布尼茨公式与定积分的换元、分部积分法](./08-definite-integral-methods.md)
