# 江苏专转本·高等数学题型与解题方案知识库

<p align="center">
  <strong>🎯 江苏专转本高数备考利器</strong>——依据官方考试大纲的题型化知识库
</p>

<p align="center">
  <a href="https://zhuangzhi66.github.io/jszzb-math/"><strong>🌐 在线访问</strong></a>&nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://zhuangzhi66.github.io/jszzb-math/review/"><strong>🃏 公式自测</strong></a>&nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#-内容结构"><strong>📚 内容结构</strong></a>&nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#-本地开发"><strong>🚀 本地开发</strong></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/内容-8章72题型-0A84FF" alt="内容量">
  <img src="https://img.shields.io/badge/题目-288道分级例题变式-34C759" alt="题量">
  <img src="https://img.shields.io/badge/验算-SymPy_1746项断言-FF9F0A" alt="验算">
  <img src="https://img.shields.io/badge/自测-57张翻卡-FFD60A" alt="自测">
</p>

## 这是什么

面向**江苏省普通高校"专转本"选拔考试**（高等数学，150 分 / 120 分钟）的备考知识库：

- **题型驱动**，不是公式罗列——每个题型回答"这道题怎么解、怎么拿分、哪里会丢分"
- 每个题型固定五模块：**考情识别 → 核心公式 → 实战套路（标注采分点）→ 三道分级例题（低/中/高，解析默认折叠）+ 高频失分点 → 折叠变式题**
- **公式与结论自测**：57 张翻卡覆盖全卷高频公式，先想后翻，掌握进度本地保存
- **章末小结**：每章最后一个题型之后是“本章小结”，用知识框架、必背结论、题型与方法对照、易错点清单、过关自测把一章收口
- **模拟自测卷**：按真题结构命题的整卷自测（25 题 150 分），逐题详解标注采分点，错题复盘表链回题型页，可下载 PDF 打印
- 全部 288 道题的答案经 **SymPy 程序化验算**（1746 项断言 + 模拟卷 54 项）与人工双重复核

## 📚 内容结构

| 章节 | 题型数 | 核心 |
|---|---|---|
| 第1章 函数、极限与连续 | 10 | 极限计算、等价无穷小、间断点 |
| 第2章 一元函数微分学 | 14 | 求导、中值定理证明题、极值与性态 |
| 第3章 一元函数积分学 | 12 | 积分计算、面积体积、定积分综合题 |
| 第4章 多元函数微积分学 | 11 | 偏导、可微关系、极值、二重积分 |
| 第5章 无穷级数 | 5 | 敛散性判别、幂级数收敛域 |
| 第6章 常微分方程 | 7 | 一阶方程、二阶常系数线性方程 |
| 第7章 行列式与矩阵 | 7 | 行列式计算、逆矩阵、矩阵方程 |
| 第8章 向量与线性方程组 | 6 | 相关性判定、方程组通解 |

内容范围严格依据[官方考试大纲](https://zhuangzhi66.github.io/jszzb-math/#内容依据)（2022 年起实施），**不含任何超纲知识点**（泰勒公式、三重积分、特征值等一律不涉及）。

## ✨ 站点功能

- **章节侧边栏**：章 → 题型两级导航，新页面自动纳入
- **中文搜索**：本地索引离线可用，二元组分词支持中文整词命中
- **公式渲染**：KaTeX 构建时服务端渲染（首屏即显示，无需等待 JS）
- **公式自测**：`/review/` 翻卡页，按章/考点筛选、乱序、掌握进度 localStorage 保存，支持键盘翻面；`/review/?ch=N` 可直达某一章的卡片
- **章末小结**：每章末一页收口（知识框架、必背结论、题型与方法对照、易错点清单、过关自测），结论与公式全部取自本章题型页，审计脚本逐条溯源
- **模拟卷**：`/mock/` 整卷自测（试题、逐题详解、PDF 下载），答案由 `tools/verify/mock01.py` 验算
- **页脚信息**：每页显示最后更新时间与“在 GitHub 上编辑此页”链接
- **移动端自适应**：抽屉式目录、长公式与超宽表格独立横向滚动

## 🚀 本地开发

```bash
npm ci             # 按已提交的 package-lock.json 精确安装（lockfile 指向官方 npm 源）
npm run docs:dev   # 开发预览，浏览器打开 http://localhost:5173
npm run docs:build # 构建静态站点到 docs/.vitepress/dist
npm run docs:preview  # 预览构建产物（注意：build 之后需重启 preview）
```

国内网络若超时，可建 `.npmrc` 指向镜像（该文件不入库）；用镜像 `npm install` 会把 lockfile 的 resolved 地址改写回镜像，提交前请再执行
`npm install --package-lock-only --registry=https://registry.npmjs.org` 复原。

## 部署

推送到 `main` 分支即可自动部署（GitHub Actions，见 `.github/workflows/deploy.yml`）：内容审计（SymPy 验算 + 链接检查，任一项失败即中止）→ 构建 → 上传 → 发布到 GitHub Pages。仓库需在 Settings → Pages 中把 Source 设为 **GitHub Actions**（仅需设置一次）。

本站部署为普通项目仓库 `jszzb-math`，站点地址为 `https://zhuangzhi66.github.io/jszzb-math/`（子路径），`base` 为 `/jszzb-math/`；若迁移到其他仓库名，需同步修改 `docs/.vitepress/config.mjs` 中的 `base`。

## 内容校验工具

`tools/verify/` 下是内容质量的自检脚本，可在修改题目后运行：

```bash
python tools/verify/ch03.py        # 单章答案验算（SymPy，代回原式验证）
python tools/verify/mock01.py      # 模拟卷（一）答案验算
python tools/verify/page_answers.py # 页面成稿后答案一致性回归
python tools/verify/audit.py       # 全量审计：页面齐全、8 章+模拟卷验算、链接有效、超纲扫描、小结公式溯源、翻卡链接
```

## License

MIT
