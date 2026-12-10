# character-sheet-extractor

双向角色工作流 skill：提炼复盘已有角色设定 + 从零原创角色设计。

## 两条路径

- **提炼复盘（A）**：画集 / 设定图 → 结构化设定条目 + 绘图提示词锁定项，后续绘图防走样。
- **原创设计（B）**：按方法论从零设计新角色，定内核、符号锚点、外形服装配色、反差记忆点、差分预留。

## 目录结构

```
character-sheet-extractor/
├── SKILL.md
├── references/
│   ├── classification.md      # 页面分类判定标准
│   ├── character-template.md  # 设定条目模板
│   ├── prompt-template.md     # 提示词锁定与排除模板
│   ├── design-framework.md    # 原创设计方法论
│   └── design-template.md      # 原创设计空白模板
└── scripts/
    └── render_contact_sheet.py  # PDF 缩略图拼版
```

## 依赖

- 拼版脚本：Python + pymupdf + Pillow
- 设定整理与原创设计不依赖脚本

## 用法

把整个文件夹放进 AI 客户端的 skills 目录，按 `SKILL.md` 的路径选择执行。

## 许可

MIT
