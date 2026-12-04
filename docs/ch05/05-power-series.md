---
description: 江苏专转本高数题型 5.5「幂级数的收敛半径、收敛区间与收敛域」：常见落点 填空题、计算题，常见分值 填空 4 分，计算 8 分。附考情识别、核心公式、实战解题套路、三道分级例题与变式题。
---

# 5.5 幂级数的收敛半径、收敛区间与收敛域

> ⭐⭐⭐ ｜ 常见落点：填空题、计算题 ｜ 常见分值：填空 4 分，计算 8 分

## 一、考情与题型特征

- **常考形式**：填空题“幂级数的收敛半径（收敛区间、收敛域）为　　　”；计算题（8 分）“求幂级数的收敛半径、收敛区间与收敛域”，要写完整步骤。
- **识别信号**：级数的通项含 $x^{n}$ 或 $(x-x_0)^{n}$，问“收敛半径”“收敛区间”“收敛域”。
- **本质**：用比值审敛法处理系数，得到一个开区间；再把区间的两个端点代回原级数，各判一次数项级数的敛散性。

## 二、核心公式与前置定理

**1. 幂级数**

形如

$$\sum\limits_{n=0}^{\infty}a_nx^{n}=a_0+a_1x+a_2x^{2}+\cdots+a_nx^{n}+\cdots$$

的级数称为 $x$ 的幂级数，$a_n$ 称为系数。更一般的形式是 $\sum\limits_{n=0}^{\infty}a_n(x-x_0)^{n}$，称为在点 $x_0$ 处的幂级数，$x_0$ 称为中心。

**2. 三个术语（必须分清）**

幂级数的收敛范围是一个以中心为中点的区间：存在 $R$（$0\le R\le+\infty$），当 $\lvert x\rvert<R$ 时级数绝对收敛，当 $\lvert x\rvert>R$ 时级数发散，$R$ 称为**收敛半径**。

- **收敛半径**：$R$；
- **收敛区间**：开区间 $(-R,\ R)$（中心为 $x_0$ 时是 $(x_0-R,\ x_0+R)$）；
- **收敛域**：收敛区间再加上收敛的端点，即把 $x=\pm R$ 代入级数逐个判断，收敛的端点并入区间。

当 $0<R<+\infty$ 时，收敛域是 $(-R,R)$、$[-R,R)$、$(-R,R]$、$[-R,R]$ 四者之一；$R=+\infty$ 时收敛区间和收敛域都是 $(-\infty,+\infty)$；$R=0$ 时级数只在中心一点处收敛。

**3. 收敛半径的求法（系数比值法）**

设 $\sum\limits_{n=0}^{\infty}a_nx^{n}$ 的系数 $a_n\ne 0$，若

$$\lim\limits_{n\to\infty}\left|\dfrac{a_{n+1}}{a_n}\right|=\rho$$

则收敛半径

$$R=\dfrac{1}{\rho}$$

其中 $\rho=0$ 时 $R=+\infty$；$\rho=+\infty$ 时 $R=0$。

依据：对绝对值级数 $\sum\limits_{n=0}^{\infty}\lvert a_nx^{n}\rvert$ 用比值审敛法（见 [5.2](./02-positive-series-tests.md)），相邻两项之比的极限是 $\rho\lvert x\rvert$，它小于 $1$ 即 $\lvert x\rvert<\dfrac{1}{\rho}$ 时收敛，大于 $1$ 即 $\lvert x\rvert>\dfrac{1}{\rho}$ 时发散。

**4. 缺项幂级数**

有些幂级数只有偶次项或奇次项，如 $\sum\limits_{n=1}^{\infty}\dfrac{x^{2n}}{2^{n}}$、$\sum\limits_{n=1}^{\infty}\dfrac{x^{2n+1}}{2n+1}$，这时奇数项（或偶数项）的系数是 $0$，公式 $R=\dfrac{1}{\rho}$ 不能直接用。两种处理办法：

- 换元：令 $t=x^{2}$，先求关于 $t$ 的幂级数的收敛半径 $R_t$，再由 $\lvert x\rvert^{2}<R_t$ 得 $R=\sqrt{R_t}$；
- 直接对相邻两项之比取极限：$\lim\limits_{n\to\infty}\left|\dfrac{u_{n+1}(x)}{u_n(x)}\right|$（$u_n(x)$ 是第 $n$ 项），令它小于 $1$，解出 $\lvert x\rvert$ 的范围。

**5. 中心不在原点：$\sum\limits_{n=0}^{\infty}a_n(x-x_0)^{n}$**

令 $t=x-x_0$，先求 $\sum\limits_{n=0}^{\infty}a_nt^{n}$ 的收敛半径和收敛域，再把 $t$ 换回 $x-x_0$。收敛区间是 $(x_0-R,\ x_0+R)$。

**6. 端点处要用的数项级数结论**

把端点代入后得到数项级数，用前面的结论判断：$\sum\limits_{n=1}^{\infty}\dfrac{1}{n^{p}}$（$p>1$ 收敛，$p\le 1$ 发散，见 [5.1](./01-series-concept.md)）、$\sum\limits_{n=1}^{\infty}(-1)^{n-1}\dfrac{1}{n^{p}}$（$p>0$ 收敛，见 [5.3](./03-alternating-series.md)）、$\sum\limits_{n=1}^{\infty}a^{n}$（$\lvert a\rvert<1$ 收敛，见 [5.1](./01-series-concept.md)）。

## 三、实战解题套路

**求收敛域（四步，计算题采分步骤）**

- **Step 1 求收敛半径**：算 $\rho=\lim\limits_{n\to\infty}\left|\dfrac{a_{n+1}}{a_n}\right|$，得 $R=\dfrac{1}{\rho}$；缺项时改算 $\lim\limits_{n\to\infty}\left|\dfrac{u_{n+1}(x)}{u_n(x)}\right|$，令它小于 $1$ 解出 $R$。（采分点：$R$）
- **Step 2 写出收敛区间**：$(-R,\ R)$。（采分点：收敛区间）
- **Step 3 讨论端点**：把 $x=R$ 和 $x=-R$ 分别代入原级数，得到两个数项级数，用 p-级数、比较或比值审敛法、莱布尼茨审敛法判断敛散性。两个端点可能都收敛、都不收敛，或只有一个收敛。（采分点：两个端点的敛散性）
- **Step 4 写出收敛域**：收敛区间加上收敛的端点。（采分点：收敛域）

**选填速解**

- 不缺项、中心为 $0$：$R=\dfrac{1}{\rho}=\lim\limits_{n\to\infty}\left|\dfrac{a_n}{a_{n+1}}\right|$。三类常见结果：系数形如 $\dfrac{c}{n!}$、$\dfrac{a^{n}}{n!}$（$a$ 为常数）则 $R=+\infty$；系数是 $\dfrac{1}{n^{k}}$、$n^{k}$ 或带 $(-1)^{n}$ 的“纯 $n$ 的幂”则 $R=1$；系数含 $\dfrac{1}{a^{n}}$（$a>0$）则 $R=a$。
- 缺项（只有 $x^{2n}$）：先求 $t=x^{2}$ 的收敛半径 $R_t$，原级数的 $R=\sqrt{R_t}$，别把 $R_t$ 直接当答案。
- 中心为 $x_0$：先把收敛域写在 $t=x-x_0$ 上，再用不等式解出 $x$ 的范围。
- 端点代入后判的是级数本身，不是它的绝对值级数：交错级数要用莱布尼茨审敛法。

## 四、典型例题与避坑指南

三道例题难度递进：**低**（较易题水平）、**中**（真题常规难度）、**高**（卷面较难题水平）。

**例 1**（难度：低 · 填空题）　幂级数 $\sum\limits_{n=0}^{\infty}\dfrac{x^{n}}{n!}$ 的收敛半径为　　　.

<details>
<summary>点击展开：解析</summary>

**解析**　$a_n=\dfrac{1}{n!}$，

$$\rho=\lim\limits_{n\to\infty}\left|\dfrac{a_{n+1}}{a_n}\right|=\lim\limits_{n\to\infty}\dfrac{n!}{(n+1)!}=\lim\limits_{n\to\infty}\dfrac{1}{n+1}=0$$

所以 $R=+\infty$，收敛区间和收敛域都是 $(-\infty,+\infty)$。

</details>

**例 2**（难度：中 · 填空题）　幂级数 $\sum\limits_{n=1}^{\infty}\dfrac{(x-1)^{n}}{n}$ 的收敛域为　　　.

<details>
<summary>点击展开：解析</summary>

**解析**

1. 求收敛半径：$a_n=\dfrac{1}{n}$，$\rho=\lim\limits_{n\to\infty}\dfrac{n}{n+1}=1$，所以 $R=1$，收敛区间为 $(1-1,\ 1+1)=(0,\ 2)$。
2. 讨论端点：
   - $x=0$：级数为 $\sum\limits_{n=1}^{\infty}\dfrac{(-1)^{n}}{n}$，$u_n=\dfrac{1}{n}$ 递减且趋于 $0$，由莱布尼茨审敛法收敛；
   - $x=2$：级数为 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n}$，是调和级数，发散。
3. 写出收敛域：收敛区间 $(0,2)$ 加上收敛的端点 $x=0$，得 $[0,2)$。

</details>

**例 3**（难度：高 · 计算题）　求幂级数 $\sum\limits_{n=1}^{\infty}\dfrac{(-1)^{n-1}}{n\cdot 4^{n}}x^{2n}$ 的收敛半径、收敛区间与收敛域。

<details>
<summary>点击展开：解析</summary>

**解析**

1. 求收敛半径。级数只有偶次项，是缺项幂级数，记 $u_n(x)=\dfrac{(-1)^{n-1}}{n\cdot 4^{n}}x^{2n}$，对相邻两项之比取极限：

   $$\lim\limits_{n\to\infty}\left|\dfrac{u_{n+1}(x)}{u_n(x)}\right|=\lim\limits_{n\to\infty}\dfrac{n}{n+1}\cdot\dfrac{\lvert x\rvert^{2}}{4}=\dfrac{\lvert x\rvert^{2}}{4}$$

   由比值审敛法，$\dfrac{\lvert x\rvert^{2}}{4}<1$ 即 $\lvert x\rvert<2$ 时级数绝对收敛；$\lvert x\rvert>2$ 时上式大于 $1$，通项不趋于 $0$，级数发散。所以 $R=2$，收敛区间为 $(-2,\ 2)$。

2. 讨论端点：
   - $x=2$：$x^{2n}=4^{n}$，级数为 $\sum\limits_{n=1}^{\infty}\dfrac{(-1)^{n-1}}{n}$，由莱布尼茨审敛法收敛；
   - $x=-2$：$x^{2n}=(-2)^{2n}=4^{n}$，级数同为 $\sum\limits_{n=1}^{\infty}\dfrac{(-1)^{n-1}}{n}$，收敛。

3. 写出收敛域：收敛区间 $(-2,2)$ 加上两个端点，得 $[-2,2]$。

综上，收敛半径 $R=2$，收敛区间为 $(-2,2)$，收敛域为 $[-2,2]$。

</details>

**⚠ 高频失分点**

1. **$\rho=0$ 时把 $R$ 算成 $0$**（例 1）。例 1 的 $\rho=0$，由 $R=\dfrac{1}{\rho}$ 得 $R=+\infty$；反过来 $\rho=+\infty$ 时 $R=0$。这两个特殊情形要记牢：系数形如 $\dfrac{c}{n!}$、$\dfrac{a^{n}}{n!}$（$a$ 为常数）的幂级数，$R$ 都是 $+\infty$。
2. **端点处理出错：不讨论端点，或端点处先取绝对值再判**（例 2、例 3）。问“收敛域”必须把两个端点代回原级数分别判断，例 2 的答案是 $[0,2)$ 而不是 $(0,2)$。端点处判的是级数本身：例 3 在 $x=\pm 2$ 处是 $\sum\limits_{n=1}^{\infty}\dfrac{(-1)^{n-1}}{n}$，收敛；若先取绝对值得到 $\sum\limits_{n=1}^{\infty}\dfrac{1}{n}$ 而判发散，就会错写成 $(-2,2)$。
3. **缺项幂级数硬套 $R=\dfrac{1}{\rho}$**（例 3）。例 3 的系数 $a_{2n}=\dfrac{(-1)^{n-1}}{n\cdot 4^{n}}$、$a_{2n+1}=0$，若只拿偶次项的系数相比，$\lim\limits_{n\to\infty}\left|\dfrac{a_{2n+2}}{a_{2n}}\right|=\dfrac{1}{4}$，就会错得 $R=4$。这个 $\dfrac{1}{4}$ 对应的是换元 $t=x^{2}$ 后的收敛半径 $R_t=4$，原级数的 $R=\sqrt{R_t}=2$。

## 五、同类变式题

**变式题**　幂级数 $\sum\limits_{n=1}^{\infty}\dfrac{x^{n}}{n\cdot 2^{n}}$ 的收敛域为　　　.

<details>
<summary>点击展开：一句话思路与答案</summary>

**一句话思路**：$\rho=\lim\limits_{n\to\infty}\dfrac{n\cdot 2^{n}}{(n+1)\cdot 2^{n+1}}=\dfrac{1}{2}$，$R=2$；$x=2$ 时是调和级数，发散，$x=-2$ 时是 $\sum\limits_{n=1}^{\infty}\dfrac{(-1)^{n}}{n}$，收敛。

**答案**：$[-2,2)$。

</details>

---

**关联题型**：[5.1 数项级数的概念、性质与常用级数](./01-series-concept.md)　｜　[5.2 正项级数的审敛法：比较审敛法与比值审敛法](./02-positive-series-tests.md)　｜　[5.3 交错级数与莱布尼茨审敛法](./03-alternating-series.md)
