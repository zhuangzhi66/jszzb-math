# 江苏专转本·高等数学题型与解题方案知识库

面向江苏省普通高校"专转本"选拔考试（高等数学，150 分 / 120 分钟）的备考知识库：依据官方考试大纲，8 章 71 个题型，每个题型配套考情分析、核心公式、实战解题套路（含采分点）、低/中/高三道分级例题、高频失分点与折叠变式题，共 284 道题。所有例题与变式题的答案均经程序化验算与人工复核。

在线访问：<https://zhuangzhi66.github.io/jszzb-math/>

## 内容结构

```text
docs/
├─ index.md      首页（试卷结构、使用指南）
├─ ch01/         第1章 函数、极限与连续（10 个题型）
├─ ch02/         第2章 一元函数微分学（14 个题型）
├─ ch03/         第3章 一元函数积分学（12 个题型）
├─ ch04/         第4章 多元函数微积分学（10 个题型）
├─ ch05/         第5章 无穷级数（5 个题型）
├─ ch06/         第6章 常微分方程（7 个题型）
├─ ch07/         第7章 行列式与矩阵（7 个题型）
└─ ch08/         第8章 向量与线性方程组（6 个题型）
```

技术栈：[VitePress](https://vitepress.dev/) + [KaTeX](https://katex.org/)。侧边栏由 `docs/.vitepress/config.mjs` 扫描章节目录自动生成——**新增题型页只需放入对应章节目录，无需改任何代码**。

## 本地开发

```bash
npm install        # 国内网络若超时：echo "registry=https://registry.npmmirror.com" > .npmrc
npm run docs:dev   # 开发预览，浏览器打开 http://localhost:5173
npm run docs:build # 构建静态站点到 docs/.vitepress/dist
npm run docs:preview  # 预览构建产物（注意：build 之后需重启 preview）
```

## 部署

推送到 `main` 分支即可自动部署（GitHub Actions，见 `.github/workflows/deploy.yml`）：构建 → 上传 → 发布到 GitHub Pages。仓库需在 Settings → Pages 中把 Source 设为 **GitHub Actions**（仅需设置一次）。

本站部署为普通项目仓库 `jszzb-math`，站点地址为 `https://zhuangzhi66.github.io/jszzb-math/`（子路径），`base` 为 `/jszzb-math/`；若迁移到其他仓库名，需同步修改 `docs/.vitepress/config.mjs` 中的 `base`。

## 内容校验工具

`tools/verify/` 下是内容质量的自检脚本，可在修改题目后运行：

```bash
python tools/verify/ch03.py        # 单章答案验算（SymPy，代回原式验证）
python tools/verify/page_answers.py # 页面成稿后答案一致性回归
python tools/verify/audit.py       # 全量审计：页面齐全、链接有效、超纲扫描
```
