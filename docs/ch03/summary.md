---
title: 第3章小结
description: 第3章 一元函数积分学本章小结：知识框架、必背结论、题型与方法对照、易错点清单、过关自测。
---

# 本章小结

> 这是第 3 章“一元函数积分学”的章末小结，学完 3.1～3.12 再看。用法：先顺着“知识框架”把全章串起来，再合上笔记过一遍“必背结论”，然后用“题型与方法对照”和“易错点清单”自查，最后做“过关自测”。哪一条卡住，点链接回对应题型页。

## 一、知识框架

本章的主线是**先求出原函数，再代入上下限**：3.1～3.5 解决“不定积分怎么算”，3.8 的牛顿-莱布尼茨公式把它变成定积分的值，3.10、3.11 再用定积分去算面积和体积。

- **[3.1](./01-indefinite-integral-concept.md) 是全章的地基**：原函数与不定积分的概念、基本积分公式。求不定积分是求导的逆运算，答案必须带任意常数 $C$。
- **[3.2](./02-substitution-first.md)、[3.3](./03-substitution-second.md)、[3.4](./04-integration-by-parts.md)、[3.5](./05-rational-irrational.md) 是不定积分的计算**：被积函数是“复合函数乘内层导数”用凑微分，含根式用三角代换或根式代换，两类不同函数相乘用分部积分，有理函数靠“拆”。其中 3.2、3.4 是导学点名的核心题型。
- **[3.6](./06-definite-integral-properties.md)～[3.9](./09-improper-integral.md) 是定积分**：先用性质、几何意义和对称性化简（能不计算就不计算）；变上限积分的求导是综合题里的求导工具，也是导学点名的核心题型；定积分的换元、分部比不定积分多一步“代入上下限”；无穷限反常积分是“定积分加极限”。
- **[3.10](./10-area.md)～[3.12](./12-definite-integral-comprehensive.md) 是应用与综合**：面积、体积是综合题的主要来源；3.12 把切线、面积、体积和变上限积分函数的单调性、极值串成多问的综合题，每一问都是一个基础题型。

**拿到一道积分题的思考顺序**

1. 不定积分（记号 $\int\cdots\mathrm{d}x$）：被积函数能拆成若干项、每一项都能套基本积分公式的，化简后逐项积分，结果别忘 $+C$（[3.1](./01-indefinite-integral-concept.md)）。
2. 定积分（记号 $\int_{a}^{b}$）的区间关于原点对称：把被积函数拆成若干项逐项判断，奇函数项直接写 $0$，偶函数项写成 $2\int_{0}^{a}$（[3.6](./06-definite-integral-properties.md)）。
3. 被积函数是“复合函数乘内层导数”，或差一个常数倍：凑微分（[3.2](./02-substitution-first.md)）。
4. 含根式：根号下是“平方项的代数和”用三角代换，根号下是一次式用根式代换（[3.3](./03-substitution-second.md)）。
5. 两类不同函数相乘：分部积分，按“反、对、幂、指、三”选 $u$（[3.4](./04-integration-by-parts.md)）。
6. 多项式之比：假分式先化为“多项式 $+$ 真分式”，再用待定系数法拆成部分分式（[3.5](./05-rational-irrational.md)）。
7. 是定积分：换元必换限，最后用牛顿-莱布尼茨公式代入上下限相减；上限含 $x$ 用 3.7 的求导公式，积分限出现 $+\infty$ 或 $-\infty$ 按 3.9 先算定积分再取极限（[3.8](./08-definite-integral-methods.md)）。

## 二、必背结论

| 结论 | 内容 | 详见 |
|---|---|---|
| 原函数与不定积分 | 若 $F'(x)=f(x)$，$F(x)$ 就是 $f(x)$ 的一个原函数，全体原函数记作 $\int f(x)\,\mathrm{d}x=F(x)+C$；先积后导，还原被积函数；先导后积，多出一个 $C$ | [3.1](./01-indefinite-integral-concept.md) |
| 基本积分公式（幂、指数） | $\int x^{\mu}\,\mathrm{d}x=\dfrac{x^{\mu+1}}{\mu+1}+C$（$\mu\ne-1$），$\int\dfrac{\mathrm{d}x}{x}=\ln\lvert x\rvert+C$，$\int e^{x}\,\mathrm{d}x=e^{x}+C$，$\int a^{x}\,\mathrm{d}x=\dfrac{a^{x}}{\ln a}+C$ | [3.1](./01-indefinite-integral-concept.md) |
| 基本积分公式（三角、反三角） | $\int\sin x\,\mathrm{d}x=-\cos x+C$，$\int\cos x\,\mathrm{d}x=\sin x+C$，$\int\sec^{2}x\,\mathrm{d}x=\tan x+C$，$\int\csc^{2}x\,\mathrm{d}x=-\cot x+C$，$\int\dfrac{\mathrm{d}x}{1+x^{2}}=\arctan x+C$，$\int\dfrac{\mathrm{d}x}{\sqrt{1-x^{2}}}=\arcsin x+C$ | [3.1](./01-indefinite-integral-concept.md) |
| 第一类换元法（凑微分） | $\int f[\varphi(x)]\varphi'(x)\,\mathrm{d}x=\int f[\varphi(x)]\,\mathrm{d}\left[\varphi(x)\right]$，令 $u=\varphi(x)$ 化为 $\int f(u)\,\mathrm{d}u$；分母判别式小于 $0$ 的二次式先配方，再用 $\int\dfrac{\mathrm{d}u}{a^{2}+u^{2}}=\dfrac{1}{a}\arctan\dfrac{u}{a}+C$ | [3.2](./02-substitution-first.md) |
| 常用凑微分式 | $x\,\mathrm{d}x=\dfrac{1}{2}\mathrm{d}(x^{2})$，$\dfrac{\mathrm{d}x}{x}=\mathrm{d}(\ln\lvert x\rvert)$，$e^{x}\,\mathrm{d}x=\mathrm{d}(e^{x})$，$\cos x\,\mathrm{d}x=\mathrm{d}(\sin x)$，$\sin x\,\mathrm{d}x=-\mathrm{d}(\cos x)$，$\sec^{2}x\,\mathrm{d}x=\mathrm{d}(\tan x)$，$\dfrac{\mathrm{d}x}{1+x^{2}}=\mathrm{d}(\arctan x)$ | [3.2](./02-substitution-first.md) |
| 三角代换与根式代换 | 含 $\sqrt{a^{2}-x^{2}}$ 令 $x=a\sin t$，去根号得 $a\cos t$；含 $\sqrt{a^{2}+x^{2}}$ 令 $x=a\tan t$，得 $a\sec t$；含 $\sqrt{x^{2}-a^{2}}$ 令 $x=a\sec t$，得 $a\tan t$；含 $\sqrt[n]{ax+b}$ 令 $t=\sqrt[n]{ax+b}$ | [3.3](./03-substitution-second.md) |
| 分部积分公式 | $\int u\,\mathrm{d}v=uv-\int v\,\mathrm{d}u$；按“反、对、幂、指、三”的顺序，排在前面的作 $u$（拿去求导），排在后面的凑进 $\mathrm{d}v$（拿去积分）；指数乘三角分部两次后移项解出 | [3.4](./04-integration-by-parts.md) |
| 简单分式积分 | $\int\dfrac{\mathrm{d}x}{x-a}=\ln\lvert x-a\rvert+C$，$\int\dfrac{\mathrm{d}x}{(x-a)^{2}}=-\dfrac{1}{x-a}+C$，$\int\dfrac{\mathrm{d}x}{x^{2}-a^{2}}=\dfrac{1}{2a}\ln\lvert\dfrac{x-a}{x+a}\rvert+C$ | [3.5](./05-rational-irrational.md) |
| 几何意义与对称性 | $\int_{a}^{b}f(x)\,\mathrm{d}x$ 是各部分面积的代数和：$x$ 轴上方的面积取正，下方的取负；奇函数 $\int_{-a}^{a}f(x)\,\mathrm{d}x=0$，偶函数 $\int_{-a}^{a}f(x)\,\mathrm{d}x=2\int_{0}^{a}f(x)\,\mathrm{d}x$ | [3.6](./06-definite-integral-properties.md) |
| 定积分的性质 | 区间可加 $\int_{a}^{b}f(x)\,\mathrm{d}x=\int_{a}^{c}f(x)\,\mathrm{d}x+\int_{c}^{b}f(x)\,\mathrm{d}x$；在 $[a,b]$ 上 $f(x)\ge g(x)$ 且 $a<b$ 时 $\int_{a}^{b}f(x)\,\mathrm{d}x\ge\int_{a}^{b}g(x)\,\mathrm{d}x$；估值 $m(b-a)\le\int_{a}^{b}f(x)\,\mathrm{d}x\le M(b-a)$；规定 $\int_{b}^{a}f(x)\,\mathrm{d}x=-\int_{a}^{b}f(x)\,\mathrm{d}x$ | [3.6](./06-definite-integral-properties.md) |
| 变上限积分求导 | $\Phi'(x)=\dfrac{\mathrm{d}}{\mathrm{d}x}\int_{a}^{x}f(t)\,\mathrm{d}t=f(x)$（前提：上限就是 $x$ 本身、被积函数只含 $t$）；上下限都是函数时 $\dfrac{\mathrm{d}}{\mathrm{d}x}\int_{\psi(x)}^{\varphi(x)}f(t)\,\mathrm{d}t=f[\varphi(x)]\,\varphi'(x)-f[\psi(x)]\,\psi'(x)$；被积函数含 $x$ 时先提出来或换元 | [3.7](./07-variable-upper-limit.md) |
| 牛顿-莱布尼茨公式与定积分的换元、分部 | $\int_{a}^{b}f(x)\,\mathrm{d}x=F(b)-F(a)$，上限的值减下限的值；换元 $x=\varphi(t)$ 必换限，不必换回 $x$；$\int_{a}^{b}u\,\mathrm{d}v=\left[uv\right]_{a}^{b}-\int_{a}^{b}v\,\mathrm{d}u$ | [3.8](./08-definite-integral-methods.md) |
| 无穷限反常积分 | $\int_{a}^{+\infty}f(x)\,\mathrm{d}x=\lim\limits_{b\to+\infty}\int_{a}^{b}f(x)\,\mathrm{d}x$，极限存在叫收敛，极限不存在叫发散；$p$-积分 $\int_{1}^{+\infty}\dfrac{\mathrm{d}x}{x^{p}}$ 当 $p>1$ 时收敛，当 $p\le 1$ 时发散；$\int_{0}^{+\infty}e^{-ax}\,\mathrm{d}x=\dfrac{1}{a}$（$a>0$） | [3.9](./09-improper-integral.md) |
| 平面图形的面积 | X 型区域（选 $x$）：$S=\int_{a}^{b}\left[f(x)-g(x)\right]\mathrm{d}x$；Y 型区域（选 $y$）：$S=\int_{c}^{d}\left[\psi(y)-\varphi(y)\right]\mathrm{d}y$；上下（左右）边界曲线不分段、表达式简单的那个方向优先 | [3.10](./10-area.md) |
| 旋转体的体积 | 绕 $x$ 轴：$V_{x}=\pi\int_{a}^{b}f^{2}(x)\,\mathrm{d}x$，有内孔时 $V_{x}=\pi\int_{a}^{b}\left[f^{2}(x)-g^{2}(x)\right]\mathrm{d}x$；绕 $y$ 轴：$V_{y}=\pi\int_{c}^{d}\left[\psi^{2}(y)-\varphi^{2}(y)\right]\mathrm{d}y$，没有内孔时 $\varphi(y)=0$ | [3.11](./11-volume-of-revolution.md) |
| 变上限积分函数的性态 | 设 $F(x)=\int_{a}^{x}f(t)\,\mathrm{d}t$，则 $F'(x)=f(x),\qquad F''(x)=f'(x)$；$F$ 的单调性看 $f(x)$ 的符号，极值点是使 $f(x)=0$ 且 $f$ 变号的点，凹凸性看 $f'(x)$ 的符号 | [3.12](./12-definite-integral-comprehensive.md) |

## 三、题型与方法对照

| 看到什么 | 用什么 | 要点 | 详见 |
|---|---|---|---|
| 填空题直接套基本积分公式；“$f(x)$ 的一个原函数为…，求 $f'(x)$”；已知切线斜率求曲线方程 | 直接积分三步；已知原函数类两步；积分曲线两步 | 化简拆项、逐项积分、合并成一个 $C$；要求 $f$ 就对 $F$ 求导；代入已知点定出 $C$ | [3.1](./01-indefinite-integral-concept.md) |
| 被积函数是“复合函数乘内层导数”的结构，如 $x e^{x^{2}}$、$\dfrac{\ln x}{x}$、$\cos 3x$；或分母是判别式小于 $0$ 的二次三项式 | 第一类换元法（凑微分四步）；不能直接凑时先恒等变形 | 找复合部分定内层，剩余因子差常数倍就乘除补偿；分母先配成“平方加正常数”，例如 $\int\dfrac{\mathrm{d}x}{x^{2}+2x+5}$ 配成 $(x+1)^{2}+4$，得 $\dfrac{1}{2}\arctan\dfrac{x+1}{2}+C$ | [3.2](./02-substitution-first.md) |
| 被积函数含 $\sqrt{a^{2}-x^{2}}$、$\sqrt{a^{2}+x^{2}}$、$\sqrt{x^{2}-a^{2}}$，或含 $\sqrt[n]{ax+b}$ | 根号下是“平方项的代数和”用三角代换（五步）；根号下是一次式用根式代换（三步）：令 $t=\sqrt[n]{ax+b}$ | 令 $x=\varphi(t)$ 后 $\mathrm{d}x=\varphi'(t)\,\mathrm{d}t$；算完用辅助直角三角形换回 $x$；根式代换后化为关于 $t$ 的有理函数积分 | [3.3](./03-substitution-second.md) |
| 两类不同函数相乘：幂乘指数、幂乘三角、幂乘对数、幂乘反三角；指数乘三角，如 $e^{x}\sin x$ | 分部积分（四步）：按“反、对、幂、指、三”选 $u$；指数乘三角分部两次后移项解方程 | $v$ 不带任意常数，新的积分应当比原来的容易；两次必须对同一类函数作 $u$，否则得到恒等式 $I=I$；移项之后补上 $C$ | [3.4](./04-integration-by-parts.md) |
| 被积函数是多项式之比 | 有理函数积分（四步）：假分式先化为“多项式 $+$ 真分式”，真分式用待定系数法拆开 | 两边同乘公分母之后，再把分母的根代进去求系数 | [3.5](./05-rational-irrational.md) |
| 积分区间关于原点对称；题目问“比较大小”或估值 | 对称区间上的定积分（三步）；比较性质、估值 | 逐项判断奇偶性：奇函数项写 $0$，偶函数项乘 $2$；比较大小先在同一区间上比较被积函数 | [3.6](./06-definite-integral-properties.md) |
| 积分的上限（或下限）含有 $x$；含变上限积分的 $\dfrac{0}{0}$ 型极限 | 变上限积分求导（三步）；洛必达法则 | 上限代入乘上限的导数，减去下限代入乘下限的导数；被积函数含 $x$ 先提出来或换元 | [3.7](./07-variable-upper-limit.md) |
| 定积分的被积函数含根式、复合函数或乘积 | 定积分的换元、分部积分法，最后牛顿-莱布尼茨公式 | 换元必换限；分部时先算出 $uv$ 在上下限的值，再算剩下的积分 | [3.8](./08-definite-integral-methods.md) |
| 积分限出现 $+\infty$ 或 $-\infty$ | 先算变上限（变下限）的定积分，再取极限；是 $p$-积分或 $e^{-ax}$ 型直接套结论 | 全无穷区间先拆成两半分别判断；极限是有限数才收敛 | [3.9](./09-improper-integral.md) |
| “曲线…与直线…所围成平面图形的面积” | 求面积五步：画草图 → 求交点 → 选积分变量 → “上减下”（“右减左”）积分 → 作答 | 积分限必须是交点的坐标；曲线形如 $y^{2}=x$、$x=\varphi(y)$ 时选 $y$ 为积分变量 | [3.10](./10-area.md) |
| “绕 $x$ 轴（或 $y$ 轴）旋转一周所得旋转体的体积” | 求体积五步：画草图 → 求交点 → 写半径 → 列体积表达式 → 计算作答 | 绕哪条轴旋转，就以哪个变量为积分变量；有内孔时是外半径的平方减内半径的平方 | [3.11](./11-volume-of-revolution.md) |
| 综合题：“切线方程，并求…所围图形的面积（体积）”；“$F(x)=\int_{a}^{x}f(t)\,\mathrm{d}t$，求…” | 逐问做：切线（2.3）→ 面积（3.10）→ 体积（3.11）；变上限积分求导后判断单调性、极值 | 前一步的结果是后一步的条件；图形要画准，谁上谁下看草图 | [3.12](./12-definite-integral-comprehensive.md) |

## 四、易错点清单

按“错在哪 → 怎么改”整理，全部来自各页的“高频失分点”。

1. **漏写任意常数 $C$**。不定积分是全体原函数，没有 $C$ 只写出了一个原函数；逐项积分后，最后合并成一个 $C$。（[3.1](./01-indefinite-integral-concept.md)）
2. **“原函数”的方向弄反，先积后导与先导后积混为一谈**。$F$ 是 $f$ 的原函数，指 $F'=f$，要求 $f$ 就对 $F$ 求导，不是积分；口诀：先积后导，还原被积函数；先导后积，多出一个 $C$。（[3.1](./01-indefinite-integral-concept.md)）
3. **凑微分时只换被积表达式、不补系数**。$\mathrm{d}(2x+1)=2\,\mathrm{d}x$，换元后前面要乘 $\dfrac{1}{2}$；另外，判别式小于 $0$ 的二次三项式要先配成“平方加正常数”，才能用反正切公式。（[3.2](./02-substitution-first.md)）
4. **三角代换选错代换、忘记换 $\mathrm{d}x$**。$\sqrt{a^{2}-x^{2}}$ 用 $x=a\sin t$，$\sqrt{a^{2}+x^{2}}$ 用 $x=a\tan t$；令 $x=\varphi(t)$ 之后 $\mathrm{d}x=\varphi'(t)\,\mathrm{d}t$；换回 $x$ 时借助辅助直角三角形，不要硬套三角恒等式。（[3.3](./03-substitution-second.md)）
5. **分部积分 $u$ 选反**。记住“反、对、幂、指、三”，排在前面的作 $u$；$x\ln x$ 若取 $u=x$，会让 $\ln x$ 进入积分，越做越难。（[3.4](./04-integration-by-parts.md)）
6. **分部积分公式记成加号，定积分分部后漏掉边界项**。公式是 $\int u\,\mathrm{d}v=uv-\int v\,\mathrm{d}u$，中间是减号，$v$ 不带任意常数；定积分要先算出 $uv$ 在上下限的值，再算剩下的积分。（[3.4](./04-integration-by-parts.md)、[3.8](./08-definite-integral-methods.md)）
7. **循环型两次分部的选择不一致**。两次必须对同一类函数作 $u$，否则会得到恒等式 $I=I$，解不出结果；移项之后别忘了补上 $C$。（[3.4](./04-integration-by-parts.md)）
8. **有理函数不先化简，待定系数时忘记两边同乘分母**。分子次数不低于分母次数时，先拆成“多项式 $+$ 真分式”；两边同乘公分母之后，再代入分母的根求系数；对数里的系数 $\dfrac{1}{2a}$ 和绝对值都不能少。（[3.5](./05-rational-irrational.md)）
9. **不先看奇偶性就硬算，或奇偶性判断失误**。积分区间关于原点对称时，先拆项逐项判断；乘偶函数不改变奇偶性，乘奇函数才改变，如 $x^{3}\cos x$ 是“奇 $\times$ 偶 $=$ 奇”。（[3.6](./06-definite-integral-properties.md)）
10. **偶函数忘记乘 $2$**。偶函数在对称区间上的积分等于 $2\int_{0}^{a}$，不是 $\int_{0}^{a}$。（[3.6](./06-definite-integral-properties.md)）
11. **变上限积分求导忘记乘上限的导数、漏掉负号，或被积函数含 $x$ 时直接套公式**。上限是 $x^{2}$ 时要乘 $2x$；下限那一项带负号，$\int_{x}^{1}f(t)\,\mathrm{d}t$ 的导数是 $-f(x)$；被积函数里出现 $x$，必须先提出来或换元。（[3.7](./07-variable-upper-limit.md)）
12. **定积分换元不换限，牛顿-莱布尼茨公式写成“下减上”**。用 $x=\varphi(t)$ 换元后，上下限必须同时换成 $t$ 的值，不换限就必须换回原变量再代入；代入时是 $F(b)-F(a)$，上限的值减下限的值。（[3.8](./08-definite-integral-methods.md)）
13. **在无穷区间上直接用奇偶性**。看到被积函数是奇函数就写 $0$，是反常积分中最常见的错误；必须拆成两半，都收敛才能合并。（[3.9](./09-improper-integral.md)）
14. **反常积分忘记取极限，$p$-积分的临界值记错**。写出变上限积分的结果就停笔，还没有完成，最后一步是对上限取极限；$\int_{1}^{+\infty}\dfrac{\mathrm{d}x}{x^{p}}$ 在 $p>1$ 时收敛，$p\le 1$ 时发散。（[3.9](./09-improper-integral.md)）
15. **“上减下”（“右减左”）弄反**。算出负值，说明上下（左右）弄反了；面积一定是非负的。（[3.10](./10-area.md)）
16. **积分变量选择不当，积分限不求交点**。上下（左右）边界不分段、表达式简单的那个方向优先；积分限必须是交点的坐标，不能随便取数。（[3.10](./10-area.md)）
17. **旋转体漏掉 $\pi$ 或忘记平方，有内孔时忘记减内半径的平方**。体积公式是 $\pi\int r^{2}\mathrm{d}x$，半径要先平方再积分；区域不贴着旋转轴时截面是圆环，体积是 $\pi\int\left(R^{2}-r^{2}\right)\mathrm{d}x$；绕 $y$ 轴要以 $y$ 为积分变量，把曲线写成 $x=\varphi(y)$。（[3.11](./11-volume-of-revolution.md)）
18. **综合题里切线在曲线的哪一侧没搞清，面积该分段的不分段**。谁上谁下看草图，例如抛物线 $y=x^{2}$ 是凹的，切线在曲线的下方，在 $\left[\dfrac{1}{2},1\right]$ 上应当“曲线减切线”；下边界换了，就必须以交点为界分成两段积分。（[3.12](./12-definite-integral-comprehensive.md)）

## 五、过关自测

学完一章的标准不是“看懂了”，而是下面三关都能过。哪一关卡住，回到对应题型页重做例题。

- **口述关**：合上笔记，把“二、必背结论”逐条说出来，重点是基本积分公式、常用凑微分式、三种三角代换、“反、对、幂、指、三”的顺序、对称区间上奇偶函数的积分、变上限积分求导公式、$p$-积分的敛散条件、面积和旋转体体积公式。说不出的条目做记号，第二天再来一遍。
- **方法关**：对着“三、题型与方法对照”的每一行，问自己“第一步做什么，第二步做什么”。能不假思索地说出步骤才算过。
- **动手关**：把 3.1～3.12 每页的**变式题**和**难度为高的例题**遮住答案重做一遍，全对才算过。

公式记不牢，去 [公式自测](/review/index.md?ch=3) 过一遍，进入后已经按本章筛选好，先想后翻。

## 六、承接下一章

本章的定积分是[第4章 多元函数微积分学](../ch04/index.md)中二重积分的底子：二重积分的性质与定积分的性质平行（4.9 引用 3.6），化成二次积分后每一步都是用牛顿-莱布尼茨公式算一个定积分（3.8 对应 4.10），定限时的“上减下”和用对称性简化，也与 3.6、3.10 一脉相承（对应 4.9、4.10）。计算上，4.10、4.11 的例题直接用到 3.2 的凑微分和 3.4 的分部积分，本章的公式练得越熟，下一章的内层积分就越省力。第 4 章导学把二重积分放在最后一段，并提醒先掌握 4.9 的定限与换序，所以进入第 4 章之前，先把本章的基本积分公式、常用凑微分式和牛顿-莱布尼茨公式过一遍。
