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
// 侧边栏：扫描 docs/chNN/ 自动生成（章 → 题型两级）
// 新增章节或题型页后无需改代码，构建时自动纳入侧边栏。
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
  title: '江苏专转本高数知识库',
  description:
    '江苏省普通高校“专转本”选拔考试高等数学题型与解题方案知识库：8 章 72 个题型，例题与变式分级配套。',

  // 站点地图：让搜索引擎收录全部页面
  sitemap: { hostname: 'https://zhuangzhi66.github.io/jszzb-math/' },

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
    ['meta', { name: 'keywords', content: '江苏专转本,专转本高数,专转本数学,高等数学,题型,解题方法,江苏专转本高数真题,极限,导数,积分,微分方程,二重积分,无穷级数,线性代数' }],
    ['link', { rel: 'canonical', href: 'https://zhuangzhi66.github.io/jszzb-math/' }],
    // Open Graph / 社交分享
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:site_name', content: '江苏专转本高数知识库' }],
    ['meta', { property: 'og:locale', content: 'zh_CN' }],
    ['meta', { property: 'og:title', content: '江苏专转本高数知识库' }],
    ['meta', { property: 'og:description', content: '8 章 72 个题型，288 道分级例题与变式题，公式与结论自测，助力江苏专转本备考。' }],
    ['meta', { property: 'og:url', content: 'https://zhuangzhi66.github.io/jszzb-math/' }],
    ['meta', { name: 'twitter:card', content: 'summary' }],
    ['meta', { name: 'twitter:title', content: '江苏专转本高数知识库' }],
    ['meta', { name: 'twitter:description', content: '8 章 72 个题型，288 道分级例题与变式题，公式与结论自测，助力江苏专转本备考。' }],
    // JSON-LD 结构化数据（帮助搜索引擎理解站点）
    ['script', { type: 'application/ld+json' }, JSON.stringify({
      '@context': 'https://schema.org',
      '@type': 'WebSite',
      name: '江苏专转本高数知识库',
      url: 'https://zhuangzhi66.github.io/jszzb-math/',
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

  // KaTeX 数学公式：@mdit/plugin-katex 同时支持 $...$ 行内与 $$...$$ 行间语法。
  // 注意不要设置 vitepress 的 markdown.math:true——那条路径默认走 MathJax。
  // CSS/字体在 theme/index.js 里引入。
  markdown: {
    config(md) {
      md.use(katex)
    },
  },

  themeConfig: {
    nav: [
      { text: '首页', link: '/' },
      { text: '公式自测', link: '/review/' },
      { text: '试卷结构', link: '/#试卷结构' },
      { text: '使用指南', link: '/#怎么用这套知识库' },
    ],

    sidebar: [{ text: '首页', link: '/' }, { text: '公式自测', link: '/review/' }, ...sidebar],

    // 顶部本地搜索：离线可用，不需要任何外部服务
    search: {
      provider: 'local',
      options: {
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
  },
})
