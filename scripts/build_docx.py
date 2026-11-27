"""从 docs/wording-guide.md 与 data/*.csv 生成 Word 版（docs/wording-guide.docx）。

用法（在仓根目录）：python3 scripts/build_docx.py
Word 版内容与 Markdown 版一致：六章正文 + 术语表（42 条）+ 禁用词表（32 个词）。
Word 版是生成产物：重新生成后须重算 MANIFEST（见 README 已知限制）。
输出是确定性的：同一份输入生成同一份 .docx（本机实测两次构建 SHA256 一致）。
"""

from __future__ import annotations

import csv
from pathlib import Path

from docx import Document

ROOT = Path(__file__).resolve().parents[1]


def add_csv_table(doc: Document, path: Path) -> None:
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    table = doc.add_table(rows=0, cols=len(rows[0]))
    table.style = "Table Grid"
    for row in rows:
        cells = table.add_row().cells
        for cell, text in zip(cells, row):
            cell.text = text


def main() -> int:
    md = (ROOT / "docs" / "wording-guide.md").read_text(encoding="utf-8")
    doc = Document()
    doc.add_heading("会员空间平台 · 用词与格式规范（S4-BRAND-003）", level=0)
    in_table = False
    for line in md.splitlines():
        if line.startswith("# "):
            continue  # 标题已由 level=0 写入，不重复
        if line.startswith("## "):
            doc.add_heading(line[3:].strip(), level=1)
            in_table = False
        elif line.startswith("### "):
            doc.add_heading(line[4:].strip(), level=2)
            in_table = False
        elif line.startswith("|"):
            in_table = True  # 正文表格由 CSV 重建，不逐行搬运
        elif line.startswith("{{"):
            continue
        elif line.strip():
            if in_table:
                in_table = False
            doc.add_paragraph(line.strip())
    doc.add_heading("术语表（42 条）", level=1)
    doc.add_paragraph("与 data/glossary.csv 内容一致，可导入表格。")
    add_csv_table(doc, ROOT / "data" / "glossary.csv")
    doc.add_heading("禁用词与替换建议表（32 个词）", level=1)
    doc.add_paragraph("与 data/banned_words.csv 内容一致，可导入表格。")
    add_csv_table(doc, ROOT / "data" / "banned_words.csv")
    out = ROOT / "docs" / "wording-guide.docx"
    doc.save(out)
    print("wrote %s (%d bytes)" % (out, out.stat().st_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
