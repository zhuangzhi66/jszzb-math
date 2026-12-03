<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter, withBase } from 'vitepress'
import { flashcards, CHAPTER_NAMES } from './flashcards-data.mjs'

// ---------------------------------------------------------------------------
// 公式自测页：点击卡片揭示背面；按章/标签筛选；乱序；掌握进度存 localStorage。
// 卡片背面用 KaTeX 渲染（VitePress 构建时已把公式渲染进 HTML，这里在客户端
// 挂载后手动调用 renderMathInElement 处理动态插入的数学片段）。
// ---------------------------------------------------------------------------
const STORAGE_KEY = 'zsb-math-review-v1'

// ---- 掌握状态（localStorage 持久化）----
const mastered = ref(new Set())

function loadProgress() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (raw) mastered.value = new Set(JSON.parse(raw))
  } catch (e) {
    /* localStorage 不可用时静默降级：仅本次会话有效 */
  }
}
function saveProgress() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify([...mastered.value]))
  } catch (e) { /* 忽略 */ }
}
function toggleMastered(i) {
  const s = new Set(mastered.value)
  s.has(i) ? s.delete(i) : s.add(i)
  mastered.value = s
  saveProgress()
}
function resetProgress() {
  mastered.value = new Set()
  saveProgress()
}

// ---- 筛选与排序 ----
const chFilter = ref(0) // 0 = 全部
const tagFilter = ref('') // '' = 全部
const shuffled = ref(false)
const order = ref(flashcards.map((_, i) => i))

// ---- 按章直达：/review/?ch=N（各章“本章小结”的公式自测链接带上章号）----
const router = useRouter()
function applyChapterFromUrl() {
  const ch = Number(new URLSearchParams(location.search).get('ch'))
  // 章号缺省或越界时不改动筛选，保持“全部”
  if (CHAPTER_NAMES[ch]) chFilter.value = ch
}

function shuffleOrder() {
  const arr = [...order.value]
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[arr[i], arr[j]] = [arr[j], arr[i]]
  }
  order.value = arr
}
function unshuffle() {
  order.value = flashcards.map((_, i) => i)
}

const allTags = computed(() => {
  const counts = {}
  for (const c of flashcards) counts[c.tag] = (counts[c.tag] || 0) + 1
  return Object.entries(counts).map(([tag, n]) => ({ tag, n })).sort((a, b) => b.n - a.n)
})

const visible = computed(() => {
  let idx = order.value.filter((i) => {
    const c = flashcards[i]
    return (chFilter.value === 0 || c.ch === chFilter.value) && (!tagFilter.value || c.tag === tagFilter.value)
  })
  return idx
})
const visibleMastered = computed(() => visible.value.filter((i) => mastered.value.has(i)).length)

// ---- 翻面状态（当前翻开的卡片下标集合）----
const flipped = ref(new Set())
function flip(i) {
  const s = new Set(flipped.value)
  s.has(i) ? s.delete(i) : s.add(i)
  flipped.value = s
}

// ---- “只看未掌握”模式 ----
const onlyUnmastered = ref(false)
const deck = computed(() => (onlyUnmastered.value ? visible.value.filter((i) => !mastered.value.has(i)) : visible.value))

// ---- KaTeX 渲染（客户端动态内容）----
async function renderMath(el) {
  if (!el || !window.renderMathInElement) return
  try {
    window.renderMathInElement(el, {
      delimiters: [
        { left: '$$', right: '$$', display: true },
        { left: '$', right: '$', display: false },
      ],
      throwOnError: false,
    })
  } catch (e) { /* 单卡渲染失败不影响整页 */ }
}

onMounted(() => {
  loadProgress()
  applyChapterFromUrl()
  // 只改查询串的同路径跳转（浏览器前进/后退）不会重新挂载组件，靠路由钩子同步章号
  router.onAfterRouteChanged = applyChapterFromUrl
  // 卡片背面公式是客户端动态渲染的：页面静态内容的服务端渲染用不到 katex.min.js，
  // 所以这里从 public/ 目录动态加载渲染引擎 + auto-render（零外部 CDN，离线可用）。
  const base = (import.meta.env.BASE_URL || '/') 
  const loadScript = (src) => new Promise((resolve) => {
    const s = document.createElement('script')
    s.src = src
    s.onload = resolve
    s.onerror = resolve
    document.head.appendChild(s)
  })
  const ready = (async () => {
    if (!window.katex) await loadScript(base + 'katex.min.js')
    if (!window.renderMathInElement) await loadScript(base + 'katex-auto-render.js')
  })()
  ready.then(() => renderMath(document.querySelector('.flash-deck')))
})

onUnmounted(() => {
  if (router.onAfterRouteChanged === applyChapterFromUrl) router.onAfterRouteChanged = undefined
})
</script>

<template>
  <div class="flash-page">
    <h1 class="flash-title">公式与结论自测</h1>
    <p class="flash-sub">
      点击卡片查看结论；先自己作答再翻卡。掌握状态保存在本机浏览器中，换设备不会同步。
      共 {{ flashcards.length }} 张，当前 {{ deck.length }} 张。
    </p>

    <!-- 控制条 -->
    <div class="flash-controls">
      <label>章节：
        <select v-model.number="chFilter">
          <option :value="0">全部</option>
          <option v-for="(name, ch) in CHAPTER_NAMES" :key="ch" :value="Number(ch)">{{ name }}</option>
        </select>
      </label>
      <label>考点：
        <select v-model="tagFilter">
          <option value="">全部</option>
          <option v-for="t in allTags" :key="t.tag" :value="t.tag">{{ t.tag }}（{{ t.n }}）</option>
        </select>
      </label>
      <label class="chk"><input type="checkbox" v-model="shuffled" @change="shuffled ? shuffleOrder() : unshuffle()" />乱序</label>
      <label class="chk"><input type="checkbox" v-model="onlyUnmastered" />只看未掌握</label>
      <span class="progress">
        掌握 {{ visibleMastered }}/{{ visible.length }}
      </span>
      <button class="reset" @click="resetProgress">重置进度</button>
    </div>

    <!-- 卡片区 -->
    <div class="flash-deck">
      <div v-for="i in deck" :key="i" class="flash-card" :class="{ flipped: flipped.has(i), mastered: mastered.has(i) }">
        <div
          class="flash-inner"
          role="button"
          tabindex="0"
          :aria-pressed="flipped.has(i)"
          :aria-label="(flipped.has(i) ? '收起答案' : '查看答案') + '：' + flashcards[i].front"
          @click="flip(i)"
          @keydown.enter.prevent="flip(i)"
          @keydown.space.prevent="flip(i)"
        >
          <div class="flash-face flash-front">
            <span class="flash-ch">{{ CHAPTER_NAMES[flashcards[i].ch] }}</span>
            <span class="flash-tag">{{ flashcards[i].tag }}</span>
            <div class="flash-q">{{ flashcards[i].front }}</div>
            <div class="flash-hint">点击查看</div>
          </div>
          <div class="flash-face flash-back">
            <div class="flash-a">{{ flashcards[i].back }}</div>
            <div class="flash-actions" @click.stop>
                  <a class="flash-link" :href="withBase(flashcards[i].link)">看详解 →</a>
              <button class="flash-btn" @click="toggleMastered(i)">
                {{ mastered.has(i) ? '✓ 已掌握（再点取消）' : '标记掌握' }}
              </button>
            </div>
          </div>
        </div>
      </div>
      <p v-if="deck.length === 0" class="flash-empty">当前筛选条件下没有卡片。</p>
    </div>
  </div>
</template>

<style scoped>
.flash-page { max-width: 860px; margin: 0 auto; padding: 0 4px 48px; }
.flash-title { font-size: 28px; font-weight: 700; margin: 8px 0 4px; }
.flash-sub { color: var(--vp-c-text-2); font-size: 14px; margin: 4px 0 20px; }

.flash-controls {
  display: flex; flex-wrap: wrap; gap: 10px 16px; align-items: center;
  background: var(--vp-c-bg-soft); border: 1px solid var(--vp-c-divider);
  border-radius: 10px; padding: 10px 14px; font-size: 14px; position: sticky; top: 64px; z-index: 10;
}
.flash-controls select { border: 1px solid var(--vp-c-divider); border-radius: 6px; padding: 3px 6px; background: var(--vp-c-bg); color: var(--vp-c-text-1); }
.flash-controls .chk { display: inline-flex; gap: 5px; align-items: center; cursor: pointer; }
.flash-controls .progress { margin-left: auto; color: var(--vp-c-text-2); white-space: nowrap; }
.flash-controls .reset { border: 1px solid var(--vp-c-divider); background: transparent; color: var(--vp-c-text-2); border-radius: 6px; padding: 3px 10px; cursor: pointer; }
.flash-controls .reset:hover { color: var(--vp-c-danger-1); border-color: var(--vp-c-danger-1); }

.flash-deck { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 12px; margin-top: 18px; }
.flash-card { perspective: 900px; min-height: 170px; cursor: pointer; }
.flash-card.mastered .flash-inner { box-shadow: 0 0 0 2px var(--vp-c-green-1); }
.flash-inner {
  position: relative; width: 100%; height: 100%; min-height: 170px;
  transition: transform 0.4s; transform-style: preserve-3d;
}
.flash-inner:focus-visible {
  outline: 2px solid var(--vp-c-brand-1);
  outline-offset: 2px;
  border-radius: 10px;
}
.flash-card.flipped .flash-inner { transform: rotateY(180deg); }

.flash-face {
  position: absolute; inset: 0; backface-visibility: hidden;
  border: 1px solid var(--vp-c-divider); border-radius: 10px;
  background: var(--vp-c-bg-soft); padding: 12px 14px;
  display: flex; flex-direction: column;
}
.flash-back { transform: rotateY(180deg); background: var(--vp-c-bg); }

.flash-ch { font-size: 11px; color: var(--vp-c-text-3); }
.flash-tag { font-size: 11px; color: var(--vp-c-brand-1); }
.flash-q { font-size: 15px; font-weight: 600; margin-top: 8px; flex: 1; overflow: auto; }
.flash-hint { font-size: 11px; color: var(--vp-c-text-3); text-align: right; }
.flash-a { font-size: 14px; flex: 1; overflow: auto; margin-top: 4px; }
.flash-actions { display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-top: 6px; }
.flash-link { font-size: 12px; color: var(--vp-c-brand-1); text-decoration: none; }
.flash-btn { font-size: 12px; border: 1px solid var(--vp-c-divider); background: transparent; color: var(--vp-c-text-2); border-radius: 6px; padding: 2px 8px; cursor: pointer; }
.flash-btn:hover { color: var(--vp-c-green-1); border-color: var(--vp-c-green-1); }
.flash-empty { grid-column: 1/-1; text-align: center; color: var(--vp-c-text-3); padding: 40px 0; }

@media (max-width: 640px) {
  .flash-deck { grid-template-columns: 1fr; }
  .flash-controls { position: static; }
}
</style>
