# 斜面摩擦 · 临界角探索（Visual Coding 物理与工程仿真 · 中等）

一道完整的 Visual Coding 题，四部分齐全：

1. `01-brief.md` — 原始需求（含多轮演进）
2. `inputs/` — 输入素材：`params.json`（参数范围与测试用例）、`expected.csv`（预期数值）
3. `reference/index.html` — 参考成品：单文件、零依赖，浏览器直接打开即可运行
4. `04-rubric.md` — 验收 rubric（视觉 / 功能 / 定量，均为是/否判定）
5. `05-license.md` — 素材来源与授权说明

## 运行参考成品

双击 `reference/index.html`，或在该目录执行 `python3 -m http.server` 后访问
`http://localhost:8000/`。无需构建、无需联网、无第三方库。

## 自检

`python3 verify.py` 会按 `inputs/expected.csv` 的五组用例复算物理公式并逐项核对，
全部通过时输出 `ALL PASS`。
