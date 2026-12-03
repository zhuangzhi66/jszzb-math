# -*- coding: utf-8 -*-
"""Full audit of the knowledge base (all chapters).

Run from the project root:  python tools/verify/audit.py
  1. every expected page (72 type pages + 8 chapter indexes + 8 chapter summaries + mock pages) exists;
  2. every chapter's SymPy verification script passes (exit code 0), including the mock paper;
  3. page-level answer snippets are present (page_answers.py);
  4. relative markdown links resolve to existing files;
  5. scan for out-of-syllabus keywords (every hit must be reviewed by hand:
     a hit is acceptable only when the page explicitly says the topic is NOT required);
  6. chapter summaries have the fixed sections, and every formula in them is copied
     verbatim from the chapter's own pages (summaries must not introduce new math);
  7. flashcard "看详解" links resolve to existing pages.
Optional helper checks (structure, KaTeX rendering, markdown-it parsing) live in
%TEMP%\\zsb_research\\scripts and are run separately when that directory exists.
"""
import io
import os
import re
import subprocess
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

PAGES = {
    "ch01": ["01-function-domain", "02-function-properties", "03-piecewise-limit-continuity",
             "04-two-important-limits", "05-equivalent-infinitesimal", "06-infinitesimal-order",
             "07-limit-computation", "08-discontinuity", "09-zero-point-theorem", "10-sequence-limit"],
    "ch02": ["01-derivative-definition", "02-differentiable-continuous", "03-tangent-normal-line",
             "04-derivative-rules-higher-order", "05-implicit-parametric", "06-differential", "07-lhopital",
             "08-monotonicity-extremum", "09-max-min-application", "10-concavity-inflection", "11-asymptotes",
             "12-curve-sketching", "13-mean-value-theorem", "14-inequality-roots"],
    "ch03": ["01-indefinite-integral-concept", "02-substitution-first", "03-substitution-second",
             "04-integration-by-parts", "05-rational-irrational", "06-definite-integral-properties",
             "07-variable-upper-limit", "08-definite-integral-methods", "09-improper-integral", "10-area",
             "11-volume-of-revolution", "12-definite-integral-comprehensive"],
    "ch04": ["01-multivariate-concept", "02-partial-derivatives", "03-total-differential",
             "04-differentiable-continuous", "05-chain-rule", "06-implicit-function",
             "07-unconditional-extremum", "08-conditional-extremum",
             "09-double-integral-concept", "10-double-integral-cartesian", "11-double-integral-polar"],
    "ch05": ["01-series-concept", "02-positive-series-tests", "03-alternating-series",
             "04-absolute-conditional", "05-power-series"],
    "ch06": ["01-ode-concept", "02-separable", "03-homogeneous", "04-first-order-linear", "05-ode-applications",
             "06-second-order-homogeneous", "07-second-order-nonhomogeneous"],
    "ch07": ["01-determinant-properties", "02-determinant-computation", "03-matrix-operations",
             "04-special-matrices", "05-inverse-matrix", "06-elementary-operations", "07-rank"],
    "ch08": ["01-linear-combination", "02-linear-dependence", "03-maximal-independent-set", "04-solvability",
             "05-homogeneous-system", "06-nonhomogeneous-system"],
}

# Mock exam pages (docs/mock): whole-paper self-test plus per-question solutions.
MOCK_PAGES = ["paper-01", "solutions-01"]

# Out-of-syllabus topics of the Jiangsu "zhuanzhuanben" exam (see the official syllabus).
# These are REGEX patterns; look-arounds exclude in-syllabus or incidental matches such as
# "牛顿-莱布尼茨公式" (required) or "右极限和函数值" (not the word "和函数").
BANNED = [r"泰勒", r"柯西中值定理", r"斜渐近线", r"根值审敛", r"积分审敛", r"拉阿贝", r"柯西审敛", r"(?<!极限)和函数",
          r"展开成幂级数", r"傅里叶", r"一致收敛", r"三重积分", r"曲线积分", r"曲面积分", r"梯度", r"方向导数",
          r"曲面面积", r"旋转体的侧面积", r"隐函数组", r"瑕点", r"瑕积分", r"无界函数的反常积分", r"弧长", r"曲率",
          r"变力做功", r"液体压力", r"可降阶", r"欧拉方程", r"伯努利方程", r"全微分方程", r"积分因子",
          r"(?<!牛顿-)莱布尼茨公式", r"特征值", r"特征向量", r"二次型", r"相似对角化", r"正定", r"克拉默", r"克莱姆",
          r"范德蒙", r"分块矩阵", r"拉普拉斯定理", r"向量空间", r"线性变换", r"内积", r"施密特", r"正交向量",
          r"夹逼", r"单调有界准则", r"考研"]
BANNED_RE = [re.compile(p) for p in BANNED]

# Fixed section headings of every chapter summary page (docs/chNN/summary.md).
SUMMARY_SECTIONS = ["## 一、知识框架", "## 二、必背结论", "## 三、题型与方法对照",
                    "## 四、易错点清单", "## 五、过关自测"]
inline_math_re = re.compile(r"(?<!\\)\$([^$\n]+?)\$")


def _squash(formula):
    """Normalise a LaTeX snippet so that only meaning remains: drop spacing and the purely
    typographic differences (\\dfrac vs \\frac, \\limits, \\left|..\\right| vs \\lvert..\\rvert vs |..|)."""
    s = formula
    for a, b in [(r"\left", ""), (r"\right", ""), (r"\limits", ""), (r"\lvert", "|"), (r"\rvert", "|"),
                 (r"\vert", "|"), (r"\dfrac", r"\frac"), (r"\tfrac", r"\frac")]:
        s = s.replace(a, b)
    return re.sub(r"\s+", "", s)

problems = []
summary = []

# 1. pages exist
total_pages = 0
for ch, names in PAGES.items():
    for name in names:
        path = os.path.join("docs", ch, name + ".md")
        total_pages += 1
        if not os.path.isfile(path):
            problems.append(f"MISSING page {path}")
        elif os.path.getsize(path) < 2500:
            problems.append(f"TOO SHORT page {path} ({os.path.getsize(path)} bytes)")
    idx = os.path.join("docs", ch, "index.md")
    if not os.path.isfile(idx):
        problems.append(f"MISSING chapter index {idx}")
    summary_path = os.path.join("docs", ch, "summary.md")
    if not os.path.isfile(summary_path):
        problems.append(f"MISSING chapter summary {summary_path}")
for name in MOCK_PAGES:
    path = os.path.join("docs", "mock", name + ".md")
    if not os.path.isfile(path):
        problems.append(f"MISSING mock page {path}")
    elif os.path.getsize(path) < 2500:
        problems.append(f"TOO SHORT mock page {path} ({os.path.getsize(path)} bytes)")
summary.append(f"expected type pages: {total_pages} (72) + 8 chapter indexes + 8 chapter summaries + {len(MOCK_PAGES)} mock pages")

# 2. SymPy verification scripts (chapters + mock paper)
for script_name in [f"ch{n:02d}" for n in range(1, 9)] + ["mock01"]:
    script = os.path.join("tools", "verify", script_name + ".py")
    if not os.path.isfile(script):
        problems.append(f"MISSING verification script {script}")
        continue
    run = subprocess.run([sys.executable, script], capture_output=True, text=True, encoding="utf-8", errors="replace")
    last = [ln for ln in run.stdout.splitlines() if ln.strip()][-1:] or ["(no output)"]
    summary.append(f"{script}: exit={run.returncode}, {last[0]}")
    if run.returncode != 0:
        problems.append(f"verification script FAILED: {script}\n{run.stdout[-600:]}\n{run.stderr[-800:]}")

# 3. page-level answer snippets
run = subprocess.run([sys.executable, os.path.join("tools", "verify", "page_answers.py")], capture_output=True,
                     text=True, encoding="utf-8", errors="replace")
summary.append("page_answers.py: " + (run.stdout.strip().splitlines() or ["(no output)"])[0])
if run.returncode != 0:
    problems.append("page_answers.py reported missing snippets:\n" + run.stdout)

# 4. links + 5. banned keywords (chapter pages, chapter indexes, summaries, mock pages)
link_re = re.compile(r"\]\((\.\.?/[^)#\s]+\.md)")
hits = []
links = 0
scan_folders = [os.path.join("docs", ch) for ch in PAGES] + [os.path.join("docs", "mock")]
for folder in scan_folders:
    if not os.path.isdir(folder):
        continue
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".md"):
            continue
        path = os.path.join(folder, fn)
        text = open(path, encoding="utf-8").read()
        for m in link_re.finditer(text):
            links += 1
            target = os.path.normpath(os.path.join(folder, m.group(1)))
            if not os.path.isfile(target):
                problems.append(f"BROKEN link in {path}: {m.group(1)}")
        for no, line in enumerate(text.split("\n"), 1):
            for pat in BANNED_RE:
                m = pat.search(line)
                if m:
                    hits.append(f"{path}:{no}: [{m.group(0)}] {line.strip()[:70]}")
summary.append(f"relative links checked: {links}")
summary.append(f"out-of-syllabus keyword hits needing manual review: {len(hits)}")

# 6. chapter summaries: fixed sections, and every formula copied verbatim from the chapter's pages
formulas = 0
for ch in PAGES:
    folder = os.path.join("docs", ch)
    summary_path = os.path.join(folder, "summary.md")
    if not os.path.isfile(summary_path):
        continue
    text = open(summary_path, encoding="utf-8").read()
    for sec in SUMMARY_SECTIONS:
        if sec not in text:
            problems.append(f"MISSING section '{sec}' in {summary_path}")
    source = _squash("".join(
        open(os.path.join(folder, fn), encoding="utf-8").read()
        for fn in sorted(os.listdir(folder)) if fn.endswith(".md") and fn != "summary.md"))
    for m in inline_math_re.finditer(text):
        formula = m.group(1).strip()
        if len(_squash(formula)) < 6:
            continue
        formulas += 1
        if _squash(formula) not in source:
            problems.append(f"UNTRACED formula in {summary_path}: ${formula}$")
summary.append(f"summary formulas traced to chapter pages: {formulas}")

# 7. flashcard links (hard-coded, easy to break when pages are renamed)
data = open(os.path.join("docs", ".vitepress", "theme", "flashcards-data.mjs"), encoding="utf-8").read()
card_links = re.findall(r"link: '([^']+)'", data)
for link in card_links:
    if not (link.startswith("/ch") and link.endswith(".html")):
        problems.append(f"BAD flashcard link {link}")
        continue
    target = os.path.join("docs", link[1:-5] + ".md")
    if not os.path.isfile(target):
        problems.append(f"BROKEN flashcard link {link}")
summary.append(f"flashcard links checked: {len(card_links)}")

print("\n".join(summary))
print("\n--- out-of-syllabus keyword hits (review each) ---")
for h in hits:
    print("  " + h)
print(f"\nPROBLEMS: {len(problems)}")
for p in problems:
    print("  - " + p)
sys.exit(1 if problems else 0)
