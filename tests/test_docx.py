"""Word 版交付物核对：docs/wording-guide.docx 与 Markdown 版内容一致。"""

from docx import Document


def _doc(root):
    return Document(str(root / "docs" / "wording-guide.docx"))


def test_docx_exists_and_has_key_sections(root):
    doc = _doc(root)
    text = "\n".join(p.text for p in doc.paragraphs)
    for keyword in ["称谓", "术语表", "禁用词", "格式速查", "按钮", "标题"]:
        assert keyword in text, "Word 版缺少：%s" % keyword
    assert "按钮 ≤ 6 个汉字" in text
    assert "标题 ≤ 20 字" in text


def test_docx_glossary_table_complete(root):
    doc = _doc(root)
    tables = doc.tables
    assert len(tables) >= 2
    glossary = tables[0]
    assert len(glossary.rows) == 43, "术语表应为表头 + 42 条，共 43 行，实为 %d 行" % len(glossary.rows)
    assert glossary.rows[0].cells[0].text == "标准写法"
    assert glossary.rows[1].cells[0].text == "会员权益"
    assert glossary.rows[42].cells[0].text == "播客收听"


def test_docx_banned_table_complete(root):
    doc = _doc(root)
    banned = doc.tables[1]
    assert len(banned.rows) == 33, "禁用词表应为表头 + 32 个词，共 33 行，实为 %d 行" % len(banned.rows)
    assert banned.rows[0].cells[0].text == "词"
    assert banned.rows[1].cells[0].text == "最"
    assert banned.rows[32].cells[0].text == "C端"
