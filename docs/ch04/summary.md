---
title: 第4章小结
description: 第4章 多元函数微积分学本章小结：知识框架、必背结论、题型与方法对照、易错点清单、过关自测。
---

# 本章小结

> 这是第 4 章“多元函数微积分学”的章末小结，学完 4.1～4.11 再看。用法：先顺着“知识框架”把全章串起来，再合上笔记过一遍“必背结论”，然后用“题型与方法对照”和“易错点清单”自查，最后做“过关自测”。哪一条卡住，点链接回对应题型页。

## 一、知识框架

本章做三件事：**求偏导数与全微分、求极值与最值、算二重积分**。4.2～4.6 是全章的工具，4.7、4.8 的极值与最值要靠它；4.9～4.11 的二重积分是另一段，性质与定积分平行。核心是 4.2 偏导数的计算、4.5 链式法则和 4.10、4.11 两个二重积分的计算。

- **[4.1](./01-multivariate-concept.md) 是预备，只需了解**：定义域逐个因式列条件再取交集；二元函数的极限要求动点以任意方式趋于定点，连续就是“极限值等于函数值”。
- **[4.2](./02-partial-derivatives.md)、[4.3](./03-total-differential.md) 是全章的基本动作**：对哪个变量求导，就把其余变量统统看成常数；全微分是先求两个偏导数，再写成 $z_x\,\mathrm{d}x+z_y\,\mathrm{d}y$，会了 4.2 就会了一大半。
- **[4.4](./04-differentiable-continuous.md) 把概念关系理清**（概念选择题必看）：偏导数连续 $\Rightarrow$ 可微 $\Rightarrow$ 连续 $\Rightarrow$ 极限存在，反过来一条都不成立；偏导数存在与连续之间互不推出。
- **[4.5](./05-chain-rule.md)、[4.6](./06-implicit-function.md) 是两种专门的求导方法**：复合函数几条路径到达，就加几项，每一条路径上的导数连乘；隐函数把 $z$ 看成 $x$、$y$ 的函数，套 $z_x=-\dfrac{F_x}{F_z}$ 或方程两边求偏导。二阶偏导数都建立在 4.2 之上。
- **[4.7](./07-unconditional-extremum.md)、[4.8](./08-conditional-extremum.md) 是极值与最值**：无条件极值先解 $z_x=z_y=0$ 找驻点，再用 $AC-B^{2}$ 逐点判定；带约束条件用拉格朗日乘数法，闭区域上的最值要把内部驻点和边界上的候选点全部找出来比较（4.8 的闭区域最值要用 4.7）。
- **[4.9](./09-double-integral-concept.md)、[4.10](./10-double-integral-cartesian.md)、[4.11](./11-double-integral-polar.md) 是二重积分**：核心都是画准区域、写对上下限，把二重积分化成两次定积分；区域是圆、圆环、扇形或被积函数含 $x^{2}+y^{2}$ 时换极坐标。4.10、4.11 的计算题都靠 4.9 的定限与换序。

**拿到一道多元函数题的思考顺序**

1. 问定义域、极限、连续：定义域逐个因式列条件再取交集，分母上的限制必须严格；判断极限盯住“任意方式”，沿两条不同路径趋于不同的值，可以断定极限不存在（[4.1](./01-multivariate-concept.md)）。
2. 问“是否连续、偏导数是否存在、是否可微”：分段函数在分界点按连续性、偏导数、可微性的顺序用定义验证；命题真假题正向关系链判对、反向判错（[4.4](./04-differentiable-continuous.md)）。
3. 求显式函数 $z=f(x,y)$ 的偏导数：对谁求导就把其余变量看成常数，按一元函数的法则求导，复合的部分乘上中间变量的导数（[4.2](./02-partial-derivatives.md)）。
4. 函数通过中间变量给出，或由方程确定：复合函数画树形图，按路径相乘再相加；隐函数套 $z_x=-\dfrac{F_x}{F_z}$，或方程两边求偏导后解出来；二阶偏导时 $f_{1}$、$f_{2}$ 仍是中间变量的函数，$z$ 仍是 $x$、$y$ 的函数（[4.5](./05-chain-rule.md)、[4.6](./06-implicit-function.md)）。
5. 求全微分：先求 $z_x$、$z_y$，再写成 $z_x\,\mathrm{d}x+z_y\,\mathrm{d}y$；式子较复杂时用全微分形式的不变性直接取微分，最后按 $\mathrm{d}x$、$\mathrm{d}y$ 合并同类项（[4.3](./03-total-differential.md)）。
6. 求极值、最值：没有附加条件就解 $z_x=z_y=0$，算 $AC-B^{2}$ 逐点判定，再把极值点代回函数；有约束条件作 $L=f+\lambda\varphi$；闭区域上的最值把内部、边界、顶点的函数值放在一起比较（[4.7](./07-unconditional-extremum.md)、[4.8](./08-conditional-extremum.md)）。
7. 算二重积分：先画区域、看对称性，再定限化为二次积分，内层积不出来就交换积分次序；区域是圆、圆环、扇形或被积函数含 $x^{2}+y^{2}$，换极坐标并乘上 $r$（[4.9](./09-double-integral-concept.md)、[4.10](./10-double-integral-cartesian.md)、[4.11](./11-double-integral-polar.md)）。

## 二、必背结论

| 结论 | 内容 | 详见 |
|---|---|---|
| 连续的定义与二重极限 | $\lim\limits_{(x,y)\to(x_0,y_0)}f(x,y)=f(x_0,y_0)$，包含三件事：在该点有定义、极限存在、极限值等于函数值，缺一不可；二元函数的极限要求沿任意路径都趋于同一个常数，只沿一条路径不能断定极限存在，沿两条不同路径趋于不同的值可以断定极限不存在 | [4.1](./01-multivariate-concept.md) |
| 偏导数怎么求 | 对 $x$ 求偏导时把 $y$ 看成常数，对 $y$ 求偏导时把 $x$ 看成常数，一元函数的求导公式和法则全部照用；$\dfrac{\partial^{2}z}{\partial x\partial y}$ 是先对 $x$、再对 $y$ 求偏导，当两个混合偏导数连续时 $z_{xy}=z_{yx}$ | [4.2](./02-partial-derivatives.md) |
| 幂指函数 $x^{y}$ | $\dfrac{\partial}{\partial x}x^{y}=y x^{y-1}$（对 $x$ 是幂函数）；$\dfrac{\partial}{\partial y}x^{y}=x^{y}\ln x$（对 $y$ 是指数函数） | [4.2](./02-partial-derivatives.md) |
| 全微分的计算公式 | $\mathrm{d}z=\dfrac{\partial z}{\partial x}\mathrm{d}x+\dfrac{\partial z}{\partial y}\mathrm{d}y$；可微时 $A=\dfrac{\partial z}{\partial x}$，$B=\dfrac{\partial z}{\partial y}$；偏导数存在且连续 $\Rightarrow$ 可微，但偏导数存在不能保证可微，连续也不能保证可微 | [4.3](./03-total-differential.md) |
| 概念关系链 | $\text{偏导数连续}\Rightarrow\text{可微}\Rightarrow\text{连续}\Rightarrow\text{极限存在}$，并且 $\text{可微}\Rightarrow\text{偏导数存在}$；反过来一条都不成立，偏导数存在与连续之间互不推出 | [4.4](./04-differentiable-continuous.md) |
| 条件关系速查 | 可微是连续的充分不必要条件，连续是可微的必要不充分条件；可微是偏导数存在的充分不必要条件；偏导数存在是连续的既不充分也不必要条件；偏导数连续是可微的充分不必要条件 | [4.4](./04-differentiable-continuous.md) |
| 四个反例（都在原点处） | 连续但偏导数不存在：$f(x,y)=\sqrt{x^{2}+y^{2}}$；偏导数存在但不连续：$f(x,y)=\dfrac{xy}{x^{2}+y^{2}}$；连续、偏导数存在但不可微：$f(x,y)=\dfrac{xy}{\sqrt{x^{2}+y^{2}}}$；可微但偏导数不连续：$f(x,y)=(x^{2}+y^{2})\sin\dfrac{1}{\sqrt{x^{2}+y^{2}}}$。后三个在原点处的函数值都规定为 $0$ | [4.4](./04-differentiable-continuous.md) |
| 判断可微（定义法） | 先求 $f_x(P_0)$、$f_y(P_0)$，再算 $\dfrac{\Delta z-f_x\Delta x-f_y\Delta y}{\rho}$，极限为 $0$ 才可微；若沿某条路径（如 $\Delta y=\Delta x$）这个比值的极限不是 $0$，或不存在，则不可微 | [4.4](./04-differentiable-continuous.md) |
| 链式法则 | 几条路径到达，就加几项；每一条路径上的导数连乘：$\dfrac{\partial z}{\partial x}=\dfrac{\partial z}{\partial u}\dfrac{\partial u}{\partial x}+\dfrac{\partial z}{\partial v}\dfrac{\partial v}{\partial x}$；只有一个自变量时是全导数 $\dfrac{\mathrm{d}z}{\mathrm{d}t}=\dfrac{\partial z}{\partial u}\dfrac{\mathrm{d}u}{\mathrm{d}t}+\dfrac{\partial z}{\partial v}\dfrac{\mathrm{d}v}{\mathrm{d}t}$；抽象函数用 $f_{1}$、$f_{2}$ 记号，它们仍是中间变量的函数，$f$ 具有二阶连续偏导数时 $f_{12}=f_{21}$ | [4.5](./05-chain-rule.md) |
| 隐函数求导公式 | $z_x=-\dfrac{F_x}{F_z}$，$z_y=-\dfrac{F_y}{F_z}$，条件是 $F$ 具有连续偏导数且 $F_z\ne0$；求 $F_x$、$F_y$、$F_z$ 时 $x$、$y$、$z$ 都当作互相独立的变量；一元隐函数：$\dfrac{\mathrm{d}y}{\mathrm{d}x}=-\dfrac{F_{x}}{F_{y}}$ | [4.6](./06-implicit-function.md) |
| 极值的必要条件与充分条件 | 在点 $(x_0,y_0)$ 具有偏导数且取得极值，则 $f_{x}(x_0,y_0)=0$，$f_{y}(x_0,y_0)=0$，驻点不一定是极值点；驻点处 $AC-B^{2}>0$ 且 $A<0$ 为极大值，$A>0$ 为极小值，$AC-B^{2}<0$ 不是极值，$AC-B^{2}=0$ 不能判定 | [4.7](./07-unconditional-extremum.md) |
| 拉格朗日乘数法 | $L(x,y,\lambda)=f(x,y)+\lambda\varphi(x,y)$，解方程组 $L_x=0$，$L_y=0$，$\varphi=0$，三条缺一不可；只给出可能极值点，要化为一元判定，或由实际意义判定 | [4.8](./08-conditional-extremum.md) |
| 闭区域上的最值 | 有界闭区域上的连续函数必取得最大值和最小值；内部驻点的函数值（用 4.7）、边界上的最值、边界顶点处的函数值全部比较，最大的是最大值，最小的是最小值 | [4.8](./08-conditional-extremum.md) |
| 二重积分的几何意义与估值 | $f(x,y)\ge0$ 时 $\iint_{D}f(x,y)\,\mathrm{d}\sigma$ 是曲顶柱体的体积；特别地 $\iint_{D}\mathrm{d}\sigma=\sigma$（$D$ 的面积）；在 $D$ 上 $m\le f(x,y)\le M$ 时 $m\sigma\le\iint_{D}f(x,y)\,\mathrm{d}\sigma\le M\sigma$ | [4.9](./09-double-integral-concept.md) |
| 化为二次积分 | X 型：$\iint_{D}f(x,y)\,\mathrm{d}\sigma=\int_{a}^{b}\mathrm{d}x\int_{\varphi_{1}(x)}^{\varphi_{2}(x)}f(x,y)\,\mathrm{d}y$；Y 型：$\iint_{D}f(x,y)\,\mathrm{d}\sigma=\int_{c}^{d}\mathrm{d}y\int_{\psi_{1}(y)}^{\psi_{2}(y)}f(x,y)\,\mathrm{d}x$；内层积分时，外层变量看成常数 | [4.9](./09-double-integral-concept.md) |
| 对称性 | $D$ 关于 $y$ 轴对称，$f$ 关于 $x$ 为奇函数时积分为 $0$，为偶函数时积分等于 $2\iint_{D_{1}}f\,\mathrm{d}\sigma$（$D_{1}$ 为 $D$ 在 $x\ge0$ 的一半）；$D$ 关于 $x$ 轴对称时，对 $y$ 的奇偶性同理；两个条件缺一不可 | [4.10](./10-double-integral-cartesian.md) |
| 极坐标 | $x=r\cos\theta$，$y=r\sin\theta$，$x^{2}+y^{2}=r^{2}$，$\mathrm{d}\sigma=r\,\mathrm{d}r\,\mathrm{d}\theta$；圆盘 $x^{2}+y^{2}\le2ax$：$-\dfrac{\pi}{2}\le\theta\le\dfrac{\pi}{2}$，$0\le r\le2a\cos\theta$；圆盘 $x^{2}+y^{2}\le2ay$：$0\le\theta\le\pi$，$0\le r\le2a\sin\theta$ | [4.11](./11-double-integral-polar.md) |

## 三、题型与方法对照

| 看到什么 | 用什么 | 要点 | 详见 |
|---|---|---|---|
| 式子里有根式、对数、分式，问定义域 | 逐个因式列条件，取交集 | 根号在分子上取 $\ge0$，根号在分母上取 $>0$；分母是对数时还要让对数不等于 $0$ | [4.1](./01-multivariate-concept.md) |
| 分段函数在分界点（多为原点）问连续、偏导数、可微 | 定义法三步：连续性、偏导数、可微性 | 否定连续性找两条路径；偏导数用定义分别求；可微要算 $\dfrac{\Delta z-f_x\Delta x-f_y\Delta y}{\rho}$，分子是 $o(\rho)$ 才可微 | [4.4](./04-differentiable-continuous.md) |
| “下列命题正确的是”“可微是连续的什么条件” | 关系链加反例 | 正向判对，反向判错；$A\Rightarrow B$ 且 $B\nRightarrow A$ 为充分不必要，两个方向都不通为既不充分也不必要 | [4.4](./04-differentiable-continuous.md) |
| 给出 $z=f(x,y)$ 或 $u=f(x,y,z)$，求一阶、二阶偏导数 | 把其余变量看成常数，按一元函数法则求导 | 求二阶偏导时，一阶偏导数里的 $x$、$y$ 仍是变量，含 $y$ 的系数要用乘积法则处理；在某点求值先求偏导函数再代值 | [4.2](./02-partial-derivatives.md) |
| $z=f(u,v)$，$u$、$v$ 又是 $x$、$y$ 的函数；抽象函数 $f(xy,\ x+y)$；全导数 $\dfrac{\mathrm{d}z}{\mathrm{d}t}$ | 链式法则：画树形图，按路径相乘再相加 | 二阶偏导时 $f_{1}$、$f_{2}$ 仍按链式法则处理，最后合并 $f_{12}$、$f_{21}$；具体函数可以先代入消去中间变量来检验 | [4.5](./05-chain-rule.md) |
| “由方程 $F(x,y,z)=0$ 确定 $z=z(x,y)$”，解不出 $z$ | 公式法：$z_x=-\dfrac{F_x}{F_z}$；或方程两边求偏导 | 求 $F_x$、$F_y$、$F_z$ 时三个变量都看作独立变量；在某点求值先由方程求出 $z_0$；求二阶偏导时 $z$ 仍是 $x$、$y$ 的函数 | [4.6](./06-implicit-function.md) |
| 问 $\mathrm{d}z$，或问在点 $(x_0,y_0)$ 处的微分 | 先求 $z_x$、$z_y$，写成 $z_x\,\mathrm{d}x+z_y\,\mathrm{d}y$ | 答案必须带 $\mathrm{d}x$、$\mathrm{d}y$；先求出一般表达式再代值；式子较复杂时用形式不变性直接取微分 | [4.3](./03-total-differential.md) |
| 求 $z=f(x,y)$ 的极值，没有任何附加条件 | 求驻点、算 $A$、$B$、$C$、逐点判定、算极值 | 解方程时不要约去含变量的因子；$AC-B^{2}<0$ 的点要明确写“不是极值点” | [4.7](./07-unconditional-extremum.md) |
| “在条件……下”求极值；用料最省、体积最大的应用题 | 拉格朗日乘数法五步；应用题先设变量、列目标函数和约束条件 | 方程组三条缺一不可，$\lambda$ 的值不必求出；可能极值点要判定，并算出目标函数的值 | [4.8](./08-conditional-extremum.md) |
| 在闭区域 $D$ 上的最大值与最小值 | 内部驻点、边界上的最值、顶点处的函数值，统一比较 | 边界逐段求，别漏顶点；只查内部驻点会漏掉在边界上取得的最大值 | [4.8](./08-conditional-extremum.md) |
| 交换二次积分的积分次序 | 抄不等式、画图、反写、检查 | 外层限必须是常数，上限不小于下限；取 $f=1$ 检验两种次序的面积相等 | [4.9](./09-double-integral-concept.md) |
| 估计积分值的范围、比较大小、问 $\iint_{D}\mathrm{d}\sigma$ | 估值 $m\sigma\le I\le M\sigma$；比较性质；$\iint_{D}\mathrm{d}\sigma=\sigma$ 就是面积 | 别漏乘面积 $\sigma$；比较大小先找被积函数在 $D$ 上的大小关系 | [4.9](./09-double-integral-concept.md) |
| 计算 $\iint_{D}f(x,y)\,\mathrm{d}\sigma$，$D$ 由直线、抛物线围成；内层积不出来 | 画区域、先化简（对称性）、定限、两次定积分；积不出来就换次序 | 偶函数要乘 $2$，奇函数项先消掉，两个条件缺一不可；内层积分时外层变量当常数 | [4.10](./10-double-integral-cartesian.md) |
| 区域是圆、圆环、扇形；被积函数含 $x^{2}+y^{2}$ 或 $\sqrt{x^{2}+y^{2}}$ | 极坐标：$x=r\cos\theta$，$y=r\sin\theta$，$\mathrm{d}\sigma=r\,\mathrm{d}r\,\mathrm{d}\theta$ | 从原点引一条射线穿过 $D$ 定 $r$ 的限；圆心不在原点的圆，$\theta$ 范围由 $\cos\theta\ge0$ 这类条件定；被积函数整体乘上 $r$ | [4.11](./11-double-integral-polar.md) |

## 四、易错点清单

按“错在哪 → 怎么改”整理，全部来自各页的“高频失分点”。

1. **定义域的不等号随意带等号，或漏掉分母上的限制**。对数只要求真数为正，但根号在分母上要取 $>0$，分母是对数时还要让对数不等于 $0$：$\dfrac{1}{\ln u}$ 要求 $u>0$ 且 $u\ne1$；逐个因式列完条件再取交集。（[4.1](./01-multivariate-concept.md)）
2. **把“极限存在”或“偏导数存在”当成“连续”**。连续 $=$ 有定义 $+$ 极限存在 $+$ 极限值等于函数值，缺一不可；偏导数只反映沿两个坐标轴方向的变化，控制不了所有路径，$f(x,y)=\dfrac{xy}{x^{2}+y^{2}}$ 在原点处两个偏导数都存在，却不连续。（[4.1](./01-multivariate-concept.md)、[4.4](./04-differentiable-continuous.md)）
3. **把“可微”与“偏导数存在”“偏导数连续”混为一谈**。偏导数存在只是可微的必要条件，判断可微必须算 $\dfrac{\Delta z-f_x\Delta x-f_y\Delta y}{\rho}$；偏导数连续是可微的充分条件而不是必要条件，箭头不能反。（[4.4](./04-differentiable-continuous.md)）
4. **对 $x$ 求偏导时把 $y$ 也当变量，或复合函数漏乘内层导数**。$\dfrac{\partial}{\partial x}\left(x^{3}y^{2}\right)=3x^{2}y^{2}$，不是 $3x^{2}y^{2}+2x^{3}y$；外层导数求完要乘上内层导数。（[4.2](./02-partial-derivatives.md)）
5. **幂指函数套错求导公式，或求二阶偏导时漏乘积法则**。对 $y$ 求偏导时 $x^{y}$ 是指数函数，$\dfrac{\partial z}{\partial y}=x^{y}\ln x$；对 $y x^{y-1}$ 再求导时两个因子都含 $y$，要用乘积法则。（[4.2](./02-partial-derivatives.md)）
6. **链式法则漏路径，或中间变量对自变量的偏导数漏因子、符号错**。几条路径到达就加几项；$u=x^{2}-y^{2}$ 对 $y$ 的偏导数是 $-2y$，$v=e^{xy}$ 对 $x$ 的偏导数是 $ye^{xy}$。（[4.5](./05-chain-rule.md)）
7. **求二阶偏导、隐函数求导或直接取微分时，把仍是变量的部分当成常数**。$f_{1}$、$f_{2}$ 仍是中间变量的函数，再求导必须继续用链式法则；方程两边求偏导时 $4z$ 的导数是 $4z_x$，不是 $0$；$\mathrm{d}\left(\dfrac{x+y}{1-xy}\right)$ 的分母也含 $x$、$y$，必须用商的微分法则。（[4.3](./03-total-differential.md)、[4.5](./05-chain-rule.md)、[4.6](./06-implicit-function.md)）
8. **隐函数公式法的负号丢了**。公式是 $z_x=-\dfrac{F_x}{F_z}$，负号在最前面；直接求导法不容易丢负号，可以用它核对。（[4.6](./06-implicit-function.md)）
9. **全微分漏写 $\mathrm{d}x$、$\mathrm{d}y$，或求某点的微分时代值太早**。只写两个偏导数既不是偏导数也不是全微分；必须先求出 $\mathrm{d}z$ 的一般表达式，再把点的坐标代入两个偏导数中。（[4.3](./03-total-differential.md)）
10. **解方程时约去含变量的因子，漏掉驻点**。$3x^{2}-6x=0$ 若两边除以 $x$，只剩 $x=2$，漏掉了 $x=0$；漏掉的驻点可能正是唯一的极值点，驻点要找全。（[4.7](./07-unconditional-extremum.md)）
11. **只看 $A$ 的符号就下结论，或把“极值点”与“极值”混答**。必须先算 $AC-B^{2}$，$AC-B^{2}<0$ 的点不是极值点；题目求极值答函数值，问“极值点”答坐标。（[4.7](./07-unconditional-extremum.md)）
12. **拉格朗日乘数法只求出可能极值点就作答**。要判定它是极大值点还是极小值点（化为一元函数看二阶导数，或由实际意义），并算出目标函数的值；只答坐标会丢分。（[4.8](./08-conditional-extremum.md)）
13. **应用题的目标函数列错**。无盖水箱的用料是“一个底面加四个侧面”：$S=xy+2xz+2yz$；先写清每个变量的实际意义，再列目标函数和约束条件。（[4.8](./08-conditional-extremum.md)）
14. **闭区域上的最值漏掉边界**。只查内部驻点会漏掉在边界（含顶点）处取得的最值；边界要逐段求，还要补上顶点的函数值，最后统一比较。（[4.8](./08-conditional-extremum.md)）
15. **估值时漏乘面积**。估值公式是 $m\sigma\le I\le M\sigma$，范围的两端都是函数值乘以 $D$ 的面积；$M$ 要取 $f$ 在 $D$ 上真正的最大值（线性函数在顶点处取得）。（[4.9](./09-double-integral-concept.md)）
16. **二次积分的上下限写错**。换序后内层应是 $\int_{x^{2}}^{x}$，写成 $\int_{x}^{x^{2}}$ 相当于把面积取了负号；两段积分合并时先画图找 $y$ 的总范围；直角坐标下内层是函数限、外层是常数限，三角形别当成正方形。（[4.9](./09-double-integral-concept.md)、[4.10](./10-double-integral-cartesian.md)）
17. **对称性用错，或次序选错硬算**。区域对称且被积函数有相应的奇偶性才能用，偶函数的积分是半区域上积分的 $2$ 倍；内层积不出来（如 $\int e^{-y^{2}}\,\mathrm{d}y$）就交换积分次序。（[4.10](./10-double-integral-cartesian.md)）
18. **极坐标下漏乘 $r$，或把圆心不在原点的圆的 $\theta$ 范围写错**。$\mathrm{d}\sigma=r\,\mathrm{d}r\,\mathrm{d}\theta$，被积函数整体要再乘一个 $r$；$r=2a\cos\theta$ 要求 $\cos\theta\ge0$，即 $-\dfrac{\pi}{2}\le\theta\le\dfrac{\pi}{2}$，不能习惯性地写 $0\le\theta\le\pi$。（[4.11](./11-double-integral-polar.md)）

## 五、过关自测

学完一章的标准不是“看懂了”，而是下面三关都能过。哪一关卡住，回到对应题型页重做例题。

- **口述关**：合上笔记，把“二、必背结论”逐条说出来，重点是 4.4 的关系链和四个反例、全微分和链式法则的公式、隐函数求导公式、$AC-B^{2}$ 的四种结果、拉格朗日乘数法的方程组、X 型与 Y 型的二次积分、极坐标的换元和面积元素。说不出的条目做记号，第二天再来一遍。
- **方法关**：对着“三、题型与方法对照”的每一行，问自己“第一步做什么，第二步做什么”。能不假思索地说出步骤才算过。
- **动手关**：把 4.1～4.11 每页的**变式题**和**难度为高的例题**遮住答案重做一遍，全对才算过。

公式记不牢，去 [公式自测](/review/index.md?ch=4) 过一遍，进入后已经按本章筛选好，先想后翻。

## 六、承接下一章

本章的工具是“求偏导数加算二重积分”，[第5章 无穷级数](../ch05/index.md)换了一套工具：判断一个级数收不收敛，看的是部分和 $S_n$ 有没有极限，再把这套判断搬到幂级数上，求收敛半径、收敛区间与收敛域。第 5 章并不直接用本章的公式，两章相通的只有“极限”这一层：本章 4.1 的二重极限、4.4 判断连续，用的也是它。两章在考卷上的位置相似：本章出选择题、填空题（各 4 分）、计算题（8 分）和综合题（10 分），级数出选择题、填空题和 8 分计算题（求幂级数的收敛半径、收敛区间与收敛域）。
