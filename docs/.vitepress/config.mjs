import { defineConfig } from 'vitepress'
import { katex } from '@mdit/plugin-katex'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

// ---------------------------------------------------------------------------
// 站点基本配置
// ---------------------------------------------------------------------------
// 部署目标是普通项目仓库 jszzb-math（GitHub Pages 地址
// https://zhuangzhi66.github.io/jszzb-math/，子路径），因此 base 为 '/jszzb-math/'。
// 注意：base 必须与仓库名一致；若以后再换仓库名，此处要同步修改，
// 否则线上会出现静态资源 404（页面空白无样式）。
const docsDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')

// ---------------------------------------------------------------------------
// 线上地址与站点名称：canonical、分享标签、站点地图、JSON-LD 共用，换域名只改这里
// ---------------------------------------------------------------------------
const SITE_URL = 'https://zhuangzhi66.github.io/jszzb-math/'
const SITE_TITLE = '江苏专转本高数知识库'
const SHARE_DESCRIPTION = '8 章 72 个题型，288 道分级例题与变式题，公式与结论自测，助力江苏专转本备考。'

// ---------------------------------------------------------------------------
// 表格外包一层可横向滚动的容器（class="table-scroll"，样式见 custom.css）。
// custom.css 把表格设成了“占满宽度、单元格内换行”，公式密集的表格在手机上
// 仍可能比屏幕宽；有了这层容器，超宽的表格只在容器内横向滚动，不会把整个
// 页面撑出横向滚动条。
// ---------------------------------------------------------------------------
function wrapTablesInScrollContainer(md) {
  const defaultRender = (tokens, idx, options, env, self) => self.renderToken(tokens, idx, options)
  const open = md.renderer.rules.table_open || defaultRender
  const close = md.renderer.rules.table_close || defaultRender
  md.renderer.rules.table_open = (tokens, idx, options, env, self) =>
    '<div class="table-scroll">' + open(tokens, idx, options, env, self)
  md.renderer.rules.table_close = (tokens, idx, options, env, self) =>
    close(tokens, idx, options, env, self) + '</div>'
}

// ---------------------------------------------------------------------------
// 侧边栏：扫描 docs/chNN/ 自动生成（章 → 题型两级）
// 新增章节或题型页后无需改代码，构建时自动纳入侧边栏。
// 章末小结固定命名为 summary.md：按文件名排序时自然排在所有 NN-xxx.md 之后。
// ---------------------------------------------------------------------------
const CHAPTERS = [
  ['ch01', '第1章　函数、极限与连续'],
  ['ch02', '第2章　一元函数微分学'],
  ['ch03', '第3章　一元函数积分学'],
  ['ch04', '第4章　多元函数微积分学'],
  ['ch05', '第5章　无穷级数'],
  ['ch06', '第6章　常微分方程'],
  ['ch07', '第7章　行列式与矩阵'],
  ['ch08', '第8章　向量与线性方程组'],
]

function firstHeading(file) {
  const m = fs.readFileSync(file, 'utf8').match(/^#\s+(.+)\r?$/m)
  return m ? m[1].trim() : path.basename(file, '.md')
}

const sidebar = CHAPTERS.map(([dir, title]) => {
  const abs = path.join(docsDir, dir)
  const pages = fs
    .readdirSync(abs)
    .filter((f) => f.endsWith('.md') && f !== 'index.md')
    .sort()
    .map((f) => ({
      text: firstHeading(path.join(abs, f)),
      link: `/${dir}/${f.replace(/\.md$/, '')}`,
    }))
  return {
    text: title,
    collapsed: true, // 章节默认折叠，当前页所在章自动展开
    items: [{ text: '本章导学', link: `/${dir}/` }, ...pages],
  }
})

// ---------------------------------------------------------------------------
// 中文搜索分词：内置本地搜索默认按空格/标点切词，中文整句会变成一个长词，
// 搜“极限”匹配不到。这里把中文按单字 + 相邻二字词（二元组）切分，
// 使“求极限”“间断点”这类查询可以命中。
// 注意：这个函数会被 VitePress 序列化后传到浏览器端执行，因此必须完全
// 自包含——所有依赖（正则等）都要定义在函数体内部，不能引用外部变量。
// ---------------------------------------------------------------------------
function cjkTokenize(text) {
  const CJK = /[\u4e00-\u9fff\u3400-\u4dbf]/
  const WORD = /[\p{L}\p{N}]/u
  const tokens = []
  let buf = ''
  const flush = () => {
    if (buf) {
      tokens.push(buf.toLowerCase())
      buf = ''
    }
  }
  for (const ch of String(text)) {
    if (CJK.test(ch)) {
      flush()
      tokens.push(ch)
    } else if (WORD.test(ch)) {
      buf += ch
    } else {
      flush()
    }
  }
  flush()
  // 相邻两个汉字拼成二元组，提升整词查询的命中率与排序
  const out = [...tokens]
  for (let i = 0; i + 1 < tokens.length; i++) {
    if (tokens[i].length === 1 && tokens[i + 1].length === 1) {
      out.push(tokens[i] + tokens[i + 1])
    }
  }
  return out
}

// ---------------------------------------------------------------------------
export default defineConfig({
  lang: 'zh-CN',
  base: '/jszzb-math/',
  title: SITE_TITLE,
  description:
    '江苏省普通高校“专转本”选拔考试高等数学题型与解题方案知识库：8 章 72 个题型，例题与变式分级配套。',
  // 页脚显示每页最后一次提交的时间（取自 git 历史；CI 需要 fetch-depth: 0）
  lastUpdated: true,

  // 站点地图：让搜索引擎收录全部页面
  sitemap: { hostname: SITE_URL },

  head: [
    // 主题防闪烁：在 CSS 之前的最早时机读取本地偏好，避免暗色用户先看到白色闪屏
    ['script', {}, `
try {
  const t = localStorage.getItem('vitepress-theme-appearance');
  const dark = t ? JSON.parse(t) === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches;
  document.documentElement.classList.toggle('dark', dark);
} catch (e) {}
`],
    // SEO 基础
    // 图标：href 写的是含 base 的完整路径（public/ 下的文件按 base 前缀访问），换 base 时同步改
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/jszzb-math/favicon.svg' }],
    ['link', { rel: 'apple-touch-icon', href: '/jszzb-math/apple-touch-icon.png' }],
    // 注意：canonical / og:title / og:description / og:url / twitter:* 不能写死在这里，
    // 否则全站每一页都声明“首页才是我的规范地址”，搜索引擎可能因此不收录内页。
    // 这几个标签由下面的 transformPageData 按页生成。
    ['meta', { name: 'keywords', content: '江苏专转本,专转本高数,专转本数学,高等数学,题型,解题方法,江苏专转本高数真题,极限,导数,积分,微分方程,二重积分,无穷级数,线性代数' }],
    // Open Graph / 社交分享（全站固定的部分）
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:site_name', content: SITE_TITLE }],
    ['meta', { property: 'og:locale', content: 'zh_CN' }],
    // JSON-LD 结构化数据（帮助搜索引擎理解站点）
    ['script', { type: 'application/ld+json' }, JSON.stringify({
      '@context': 'https://schema.org',
      '@type': 'WebSite',
      name: SITE_TITLE,
      url: SITE_URL,
      inLanguage: 'zh-CN',
      description: '江苏省普通高校“专转本”选拔考试高等数学题型与解题方案知识库：8 章 72 个题型，例题与变式分级配套。',
    })],
    // 访问统计（GoatCounter，无 Cookie、隐私友好）：只在正式域名下加载，本地预览不统计
    ['script', { 'data-goatcounter': 'https://zhuangzhi66.goatcounter.com/count', async: '' }, `
if (location.host === 'zhuangzhi66.github.io') {
  var s = document.createElement('script');
  s.src = '//gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://zhuangzhi66.goatcounter.com/count');
  document.head.appendChild(s);
}`],
  ],

  // 每个页面报告自己的规范地址与分享信息：内页用“页面标题 | 站点名”，
  // 摘要优先用 frontmatter 里的 description，没有就用站点级的分享简介。
  transformPageData(pageData) {
    const url =
      SITE_URL +
      pageData.relativePath
        .replace(/(^|\/)index\.md$/, '$1') // index.md → 所在目录的地址
        .replace(/\.md$/, '.html')
    const isHome = url === SITE_URL
    const shareTitle = isHome ? SITE_TITLE : `${pageData.title} | ${SITE_TITLE}`
    const description = pageData.frontmatter.description || SHARE_DESCRIPTION
    // 页面自己在前言里写的 head 保留，站点级的这几个标签追加在后面
    pageData.frontmatter.head = [
      ...(pageData.frontmatter.head || []),
      ['link', { rel: 'canonical', href: url }],
      ['meta', { property: 'og:title', content: shareTitle }],
      ['meta', { property: 'og:description', content: description }],
      ['meta', { property: 'og:url', content: url }],
      ['meta', { property: 'og:image', content: SITE_URL + 'og-image.png' }],
      ['meta', { name: 'twitter:title', content: shareTitle }],
      ['meta', { name: 'twitter:description', content: description }],
      ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
      ['meta', { name: 'twitter:image', content: SITE_URL + 'og-image.png' }],
    ]
  },

  // KaTeX 数学公式：@mdit/plugin-katex 同时支持 $...$ 行内与 $$...$$ 行间语法。
  // 注意不要设置 vitepress 的 markdown.math:true——那条路径默认走 MathJax。
  // CSS/字体在 theme/index.js 里引入。
  markdown: {
    config(md) {
      md.use(katex)
      wrapTablesInScrollContainer(md)
    },
  },

  themeConfig: {
    nav: [
      { text: '首页', link: '/' },
      { text: '公式自测', link: '/review/' },
      { text: '模拟卷', link: '/mock/' },
      { text: '试卷结构', link: '/#试卷结构' },
      { text: '使用指南', link: '/#怎么用这套知识库' },
    ],

    sidebar: [
      { text: '首页', link: '/' },
      { text: '公式自测', link: '/review/' },
      ...sidebar,
      // 模拟卷放在全部章节之后：先学完各章题型，再做整卷自测
      {
        text: '模拟卷',
        collapsed: true,
        items: [
          { text: '模拟卷说明', link: '/mock/' },
          { text: '模拟卷（一）· 试题', link: '/mock/paper-01' },
          { text: '模拟卷（一）· 详解', link: '/mock/solutions-01' },
        ],
      },
    ],

    // 顶部本地搜索：离线可用，不需要任何外部服务
    search: {
      provider: 'local',
      options: {
        // 索引前剔除数学公式：LaTeX 源码对中文搜索没有价值（搜的是词语不是代码），
        // 剔除后搜索索引明显变小。这个函数会被序列化传给服务端，必须自包含。
        async _render(src, env, md) {
          const stripped = src.replace(/\$\$[\s\S]*?\$\$/g, '').replace(/\$[^$\n]*?\$/g, '')
          return md.render(stripped, env)
        },
        translations: {
          button: { buttonText: '搜索', buttonAriaLabel: '搜索' },
          modal: {
            resetButtonTitle: '清除查询',
            backButtonTitle: '返回',
            noResultsText: '没有找到相关内容',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' },
          },
        },
        miniSearch: {
          options: { tokenize: cjkTokenize },
          searchOptions: { fuzzy: 0.2, prefix: true, boost: { title: 4, headings: 2 } },
        },
      },
    },

    // 界面中文化
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一页', next: '下一页' },
    darkModeSwitchLabel: '外观',
    sidebarMenuLabel: '目录',
    returnToTopLabel: '回到顶部',
    // 页脚：最后更新时间 + 在 GitHub 上编辑此页（发现错误可以直接提 PR/Issue）
    lastUpdatedText: '最后更新',
    editLink: {
      pattern: 'https://github.com/zhuangzhi66/jszzb-math/edit/main/docs/:path',
      text: '发现错误？在 GitHub 上编辑此页',
    },
    // 404 页面中文化（主题默认是英文 “PAGE NOT FOUND / Take me home”）
    notFound: {
      title: '页面不存在',
      quote: '地址可能输错了，或者这个页面已经移动。',
      linkLabel: '返回首页',
      linkText: '返回首页',
    },
  },
})
