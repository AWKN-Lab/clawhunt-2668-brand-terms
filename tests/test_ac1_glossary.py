"""AC1：术语表不少于 40 条，每条都有标准写法、释义、禁用写法与示例句。"""

from brand_terms.validator import (
    GLOSSARY_CATEGORIES,
    check_glossary,
    load_csv,
)


def test_ac1_glossary_count_at_least_40(root):
    rows = load_csv(root / "data" / "glossary.csv")
    assert len(rows) >= 40, "术语表只有 %d 条" % len(rows)
    assert len(rows) == 42


def test_ac1_glossary_each_row_complete(root):
    rows = load_csv(root / "data" / "glossary.csv")
    assert check_glossary(rows) == []


def test_ac1_glossary_covers_all_categories(root):
    rows = load_csv(root / "data" / "glossary.csv")
    for cat in GLOSSARY_CATEGORIES:
        n = sum(1 for r in rows if r["分类"] == cat)
        assert n >= 3, "分类 %s 只有 %d 条" % (cat, n)


def test_ac1_glossary_example_uses_standard_term(root):
    rows = load_csv(root / "data" / "glossary.csv")
    for row in rows:
        assert row["标准写法"] in row["示例句"]
        assert row["标准写法"] not in [x.strip() for x in row["禁用写法"].split("/")]


def test_ac1_glossary_example_follows_format_rules(root):
    """术语表示例句本身须守本章格式：全角标点、「」引号、中英文数字间空格。"""
    from brand_terms.validator import (
        check_mixed_spacing,
        check_punctuation,
        check_quotes,
    )

    rows = load_csv(root / "data" / "glossary.csv")
    for row in rows:
        ex = row["示例句"]
        assert check_mixed_spacing(ex) == [], "示例句缺空格：%s" % ex
        assert check_punctuation(ex) == [], "示例句含半角标点：%s" % ex
        assert check_quotes(ex) == [], "示例句含英文引号：%s" % ex
