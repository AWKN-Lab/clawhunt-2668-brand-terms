"""从 data/*.csv 生成 docs/wording-guide.md（术语表与禁用词表嵌入正文）。

用法（在仓根目录）：python3 scripts/build_guide.py
模板：docs/wording-guide.template.md；占位符 {{GLOSSARY_TABLE}} / {{BANNED_TABLE}}。
输出是确定性的：同一份 CSV 生成同一份 Markdown，可用 MANIFEST 校验。
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def md_table(path: Path) -> str:
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    header, body = rows[0], rows[1:]
    lines = ["| " + " | ".join(header) + " |"]
    lines.append("| " + " | ".join("---" for _ in header) + " |")
    for row in body:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def main() -> int:
    template = (ROOT / "docs" / "wording-guide.template.md").read_text(encoding="utf-8")
    rendered = template.replace(
        "{{GLOSSARY_TABLE}}", md_table(ROOT / "data" / "glossary.csv")
    ).replace(
        "{{BANNED_TABLE}}", md_table(ROOT / "data" / "banned_words.csv")
    )
    assert "{{" not in rendered, "模板占位符未全部替换"
    out = ROOT / "docs" / "wording-guide.md"
    out.write_text(rendered, encoding="utf-8")
    print("wrote %s (%d bytes)" % (out, len(rendered.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
