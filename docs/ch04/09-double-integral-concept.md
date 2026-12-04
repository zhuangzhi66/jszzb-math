---
description: 江苏专转本高数题型 4.9「二重积分的概念、性质与交换积分次序」：常见落点 选择题、填空题，常见分值 4 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 4.9 二重积分的概念、性质与交换积分次序

> ⭐⭐⭐ ｜ 常见落点：选择题、填空题 ｜ 常见分值：4 分

## 一、考情与题型特征

- **常考形式**：填空题“交换二次积分……的积分次序”；选择题用性质比较大小、估计积分值的范围，或问 $\iint_{D}\mathrm{d}\sigma$ 的值。给出的二次积分内层积不出来时，换次序是计算题的第一步（见 [4.10](./10-double-integral-cartesian.md) 例 3）。
- **识别信号**：“交换积分次序”；“估计……的值”“比较……的大小”；二次积分的内层形如 $\int e^{-y^{2}}\,\mathrm{d}y$。
- **本质**：二次积分就是“先积一条线段，再扫遍整个区域”；交换次序就是把同一块区域换一个方向重新描述。性质题的原则是能不算就不算。

## 二、核心公式与前置定理

**1. 二重积分的概念**

设 $f(x,y)$ 是有界闭区域 $D$ 上的有界函数。把 $D$ 任意分成 $n$ 个小闭区域，第 $i$ 个的面积记为 $\Delta\sigma_{i}$（$i=1,2,\cdots,n$），在每个小区域内任取一点 $(\xi_{i},\eta_{i})$，作和式并取极限。当各小区域直径的最大值 $\lambda\to0$ 时，若极限

$$\lim\limits_{\lambda\to0}\sum_{i=1}^{n}f(\xi_{i},\eta_{i})\Delta\sigma_{i}$$

存在，则称它为 $f(x,y)$ 在 $D$ 上的二重积分，记作

$$\iint_{D}f(x,y)\,\mathrm{d}\sigma=\lim\limits_{\lambda\to0}\sum_{i=1}^{n}f(\xi_{i},\eta_{i})\Delta\sigma_{i}$$

其中 $\mathrm{d}\sigma$ 称为面积元素，$D$ 称为积分区域。$f(x,y)$ 在闭区域 $D$ 上连续时，二重积分必存在。

**2. 几何意义**

在 $D$ 上 $f(x,y)\ge0$ 时，$\iint_{D}f(x,y)\,\mathrm{d}\sigma$ 表示以 $D$ 为底、以 $z=f(x,y)$ 为顶的曲顶柱体的体积。特别地，

$$\iint_{D}\mathrm{d}\sigma=\sigma$$

其中 $\sigma$ 为 $D$ 的面积。

**3. 二重积分的性质**（与定积分的性质平行，见 [3.6](../ch03/06-definite-integral-properties.md)）

- 线性：$\iint_{D}\left[k_{1}f(x,y)\pm k_{2}g(x,y)\right]\mathrm{d}\sigma=k_{1}\iint_{D}f\,\mathrm{d}\sigma\pm k_{2}\iint_{D}g\,\mathrm{d}\sigma$。
- 区域可加：若 $D$ 分成两个区域 $D_{1}$、$D_{2}$，则 $\iint_{D}f\,\mathrm{d}\sigma=\iint_{D_{1}}f\,\mathrm{d}\sigma+\iint_{D_{2}}f\,\mathrm{d}\sigma$。
- 比较：在 $D$ 上 $f(x,y)\le g(x,y)$，则 $\iint_{D}f\,\mathrm{d}\sigma\le\iint_{D}g\,\mathrm{d}\sigma$；特别地，$f(x,y)\ge0$ 时 $\iint_{D}f\,\mathrm{d}\sigma\ge0$。
- 估值：设在 $D$ 上 $m\le f(x,y)\le M$，$\sigma$ 为 $D$ 的面积，则

$$m\sigma\le\iint_{D}f(x,y)\,\mathrm{d}\sigma\le M\sigma$$

- 对称性（详见 [4.10](./10-double-integral-cartesian.md)）：$D$ 关于 $y$ 轴对称，$f$ 关于 $x$ 为奇函数时积分为 $0$，为偶函数时积分等于 $2\iint_{D_{1}}f\,\mathrm{d}\sigma$（$D_{1}$ 为 $D$ 在 $x\ge0$ 的一半）；$D$ 关于 $x$ 轴对称时对 $y$ 的奇偶性同理。

**4. 化为二次积分（直角坐标）**

X 型区域（左右由直线 $x=a$、$x=b$ 界定，上下由曲线 $y=\varphi_{1}(x)$、$y=\varphi_{2}(x)$ 界定）：

$$\iint_{D}f(x,y)\,\mathrm{d}\sigma=\int_{a}^{b}\mathrm{d}x\int_{\varphi_{1}(x)}^{\varphi_{2}(x)}f(x,y)\,\mathrm{d}y$$

Y 型区域（上下由直线 $y=c$、$y=d$ 界定，左右由曲线 $x=\psi_{1}(y)$、$x=\psi_{2}(y)$ 界定）：

$$\iint_{D}f(x,y)\,\mathrm{d}\sigma=\int_{c}^{d}\mathrm{d}y\int_{\psi_{1}(y)}^{\psi_{2}(y)}f(x,y)\,\mathrm{d}x$$

内层积分时，外层变量看成常数。

**5. 交换积分次序的步骤**

1. 由二次积分的上下限写出区域 $D$ 的不等式组，画出草图；
2. 求出边界曲线的交点；
3. 把 $D$ 改写成另一种类型的不等式组（必要时分成几块），写出另一个次序的二次积分。

## 三、实战解题套路

**交换积分次序（四步）**

1. 抄不等式：由外层限得 $a\le x\le b$，由内层限得 $\varphi_{1}(x)\le y\le\varphi_{2}(x)$，这就是 $D$。
2. 画图：画出边界曲线，标出交点。
3. 反写：先看 $y$ 的总范围 $c\le y\le d$，再用一条水平线从左往右穿过 $D$，先碰到的曲线是下限 $x=\psi_{1}(y)$，后碰到的是上限 $x=\psi_{2}(y)$；若左右边界在不同段是不同的曲线，要分段。
4. 检查：外层限必须是常数，且上限不小于下限；被积函数 $f(x,y)$ 原样照抄。

**估值题（两步）**

1. 求 $f$ 在 $D$ 上的最小值 $m$、最大值 $M$（线性函数在顶点处取得）。
2. 套 $m\sigma\le I\le M\sigma$，其中 $\sigma$ 是 $D$ 的面积。

**选填速解**

- $\iint_{D}1\,\mathrm{d}\sigma$ 就是面积：圆是 $\pi R^{2}$，圆环是 $\pi\left(R^{2}-r^{2}\right)$，三角形是底乘高的一半。
- 比较大小：先找两个被积函数在 $D$ 上的大小关系（如 $0\le u\le1$ 时 $u^{3}\le u^{2}$），再用比较性质。
- 交换次序后的检验：取 $f=1$，两种次序算出的面积应当相等。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 选择题）　设 $D=\{(x,y)\mid 0\le x\le1,\ 0\le y\le2\}$，记 $I=\iint_{D}(x+y+1)\,\mathrm{d}\sigma$，则（　）

A. $2\le I\le8$　　B. $2\le I\le6$　　C. $1\le I\le4$　　D. $6\le I\le8$

<details>
<summary>点击展开：解析</summary>

**解析**　$f(x,y)=x+y+1$ 在矩形 $D$ 上，最小值 $m=f(0,0)=1$，最大值 $M=f(1,2)=4$；$D$ 的面积 $\sigma=1\times2=2$。由估值性质 $m\sigma\le I\le M\sigma$ 得

$$2\le I\le8$$

C 是漏乘面积 $\sigma=2$ 的结果；B 相当于把最大值误取成 $f(0,2)=3$，而 $f(1,2)=4$ 更大；D 凭空缩小了范围（直接计算可得 $I=5$，不在 D 内）。选 **A**。

</details>

**例 2**（难度：中 · 填空题）　交换二次积分 $\int_{0}^{1}\mathrm{d}y\int_{y}^{\sqrt{y}}f(x,y)\,\mathrm{d}x$ 的积分次序，得　　　.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 写出区域：$0\le y\le1$，$y\le x\le\sqrt{y}$。由 $x\le\sqrt{y}$（且 $x\ge0$）得 $x^{2}\le y$，所以 $D$ 是由直线 $y=x$ 与抛物线 $y=x^{2}$ 所围成的区域。
2. 交点：$y=x$ 与 $y=x^{2}$ 交于 $(0,0)$ 和 $(1,1)$。
3. 改写成 X 型：$0\le x\le1$，$x^{2}\le y\le x$，所以

   $$\int_{0}^{1}\mathrm{d}x\int_{x^{2}}^{x}f(x,y)\,\mathrm{d}y$$

4. 检验（取 $f=1$）：换序前的积分就是 $D$ 的面积，换序后 $\int_{0}^{1}\left(x-x^{2}\right)\mathrm{d}x=\dfrac{1}{2}-\dfrac{1}{3}=\dfrac{1}{6}$，两者一致。

</details>

**例 3**（难度：高 · 填空题）　交换二次积分 $I=\int_{0}^{1}\mathrm{d}x\int_{0}^{x^{2}}f(x,y)\,\mathrm{d}y+\int_{1}^{3}\mathrm{d}x\int_{0}^{\frac{3-x}{2}}f(x,y)\,\mathrm{d}y$ 的积分次序，得　　　.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 两段的区域：$D_{1}$：$0\le x\le1$，$0\le y\le x^{2}$，是抛物线 $y=x^{2}$ 的下方；$D_{2}$：$1\le x\le3$，$0\le y\le\dfrac{3-x}{2}$，是直线 $x+2y=3$ 的下方。$D=D_{1}+D_{2}$。
2. 边界曲线的交点：$y=x^{2}$ 与 $x+2y=3$ 联立，得 $2x^{2}+x-3=0$，即 $(2x+3)(x-1)=0$，取 $x\ge0$ 的解 $x=1$，交点为 $(1,1)$。
3. 合并后的区域：上边界在 $0\le x\le1$ 这一段是抛物线，在 $1\le x\le3$ 这一段是直线，两段在点 $(1,1)$ 相接，所以 $y$ 的总范围是 $0\le y\le1$。用水平线穿过：先碰到抛物线 $x=\sqrt{y}$，后碰到直线 $x=3-2y$（分界线 $x=1$ 不是 $D$ 的边界，两块区域在这里拼接）。于是

   $$I=\int_{0}^{1}\mathrm{d}y\int_{\sqrt{y}}^{3-2y}f(x,y)\,\mathrm{d}x$$

4. 检验（取 $f=1$）：换序前 $\int_{0}^{1}x^{2}\,\mathrm{d}x+\int_{1}^{3}\dfrac{3-x}{2}\,\mathrm{d}x=\dfrac{1}{3}+1=\dfrac{4}{3}$；换序后 $\int_{0}^{1}\left(3-2y-\sqrt{y}\right)\mathrm{d}y=3-1-\dfrac{2}{3}=\dfrac{4}{3}$，一致。

</details>

**⚠ 高频失分点**

1. **估值时漏乘面积**（例 1）。估值公式是 $m\sigma\le I\le M\sigma$，例 1 中 $\sigma=2$，正确范围是 $2\le I\le8$；只写 $1\le I\le4$（选项 C）是漏乘了面积。
2. **换序后上下限写反**（例 2）。$D$ 在抛物线 $y=x^{2}$ 的上方、直线 $y=x$ 的下方，内层应是 $\int_{x^{2}}^{x}$。写成 $\int_{x}^{x^{2}}$ 相当于把面积取了负号：取 $f=1$，正确值是 $\dfrac{1}{6}$，写反得 $-\dfrac{1}{6}$。
3. **两段积分合并时把区域拼错**（例 3）。合并后的区域在点 $(1,1)$ 处上边界由抛物线换成直线，所以 $y$ 的范围是 $0\le y\le1$。若照搬直线在 $y$ 轴上的截距，把外层写成 $0\le y\le\dfrac{3}{2}$，则 $y>1$ 时内层下限 $\sqrt{y}$ 超过了上限 $3-2y$，多积出一块负值：取 $f=1$ 会得到 $\dfrac{9}{4}-\dfrac{\sqrt{6}}{2}\approx1.03$，而正确值是 $\dfrac{4}{3}$。

## 五、同类变式题

**变式题**　交换二次积分 $\int_{1}^{e}\mathrm{d}x\int_{0}^{\ln x}f(x,y)\,\mathrm{d}y$ 的积分次序，得　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：区域是 $1\le x\le e$，$0\le y\le\ln x$；由 $y=\ln x$ 反解出 $x=e^{y}$，$y$ 的范围是 $0\le y\le1$，左边是曲线 $x=e^{y}$，右边是直线 $x=e$。

**答案**：$\int_{0}^{1}\mathrm{d}y\int_{e^{y}}^{e}f(x,y)\,\mathrm{d}x$。

</details>

---

**关联题型**：[4.10 直角坐标下计算二重积分](./10-double-integral-cartesian.md)　｜　[4.11 极坐标下计算二重积分](./11-double-integral-polar.md)　｜　定积分的性质见 [3.6](../ch03/06-definite-integral-properties.md)
