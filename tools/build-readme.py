#!/usr/bin/env python3
"""把 data/tools.json 渲染成 README 的平台章节。

用法: python3 tools/build-readme.py   （写入 README.md）
- 保留 README 中 `<!-- COLLECTION:START -->` 与 `<!-- COLLECTION:END -->` 之间的内容由本脚本生成。
- 实测结果章节（## 本机实测结果）原样保留。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "tools.json"
README = ROOT / "README.md"
START, END = "<!-- COLLECTION:START -->", "<!-- COLLECTION:END -->"

NAMES = {
    "bilibili": ("B站（哔哩哔哩）", "bilibili"),
    "douyin": ("抖音 / TikTok", "douyin"),
    "kuaishou": ("快手", "kuaishou"),
    "xiaohongshu": ("小红书", "xiaohongshu"),
    "youtube": ("YouTube / 油管", "youtube"),
    "x": ("X（Twitter）", "x"),
    "general": ("通用下载 / 流媒体工具", "general"),
}


def esc(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def main() -> int:
    d = json.loads(DATA.read_text(encoding="utf-8"))
    total = sum(len(v) for v in d.values())
    out = [
        START,
        f"> 共 **{total}** 个工具仓库，按平台分类，按 Star 数排序。数据由 `tools/collect-cli-tools.py` 从 GitHub 搜索收集，`tools/build-readme.py` 生成；请勿手改本段。",
        "",
    ]
    for key, (title, _) in NAMES.items():
        items = d.get(key, [])
        out.append(f"## {title}（{len(items)}）")
        out.append("")
        out.append("| 工具 | Star | 语言 | 说明 |")
        out.append("|---|---:|---|---|")
        for it in items:
            desc = esc(it["desc"]) or "—"
            out.append(f"| [{it['name']}]({it['url']}) | {it['stars']} | {it['lang'] or '—'} | {desc} |")
        out.append("")
    out.append(END)
    block = "\n".join(out)

    s = README.read_text(encoding="utf-8")
    if START in s and END in s:
        pre, rest = s.split(START, 1)
        _, post = rest.split(END, 1)
        s = pre + block + post
    else:
        s = block + "\n\n" + s
    README.write_text(s, encoding="utf-8")
    print(json.dumps({"total": total, "readme": str(README)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
