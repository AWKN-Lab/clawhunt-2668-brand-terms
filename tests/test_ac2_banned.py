"""AC2：禁用词表不少于 30 个词，每个词都有替换建议并标注风险类型。"""

from brand_terms.validator import BANNED_RISK_TYPES, check_banned, load_csv


def test_ac2_banned_count_at_least_30(root):
    rows = load_csv(root / "data" / "banned_words.csv")
    assert len(rows) >= 30, "禁用词表只有 %d 个词" % len(rows)
    assert len(rows) == 32


def test_ac2_banned_each_row_complete(root):
    rows = load_csv(root / "data" / "banned_words.csv")
    assert check_banned(rows) == []


def test_ac2_banned_covers_all_risk_types(root):
    rows = load_csv(root / "data" / "banned_words.csv")
    for risk in BANNED_RISK_TYPES:
        n = sum(1 for r in rows if r["风险类型"] == risk)
        assert n >= 3, "风险类型 %s 只有 %d 个词" % (risk, n)


def test_ac2_banned_suggestion_differs_from_word(root):
    rows = load_csv(root / "data" / "banned_words.csv")
    for row in rows:
        assert row["替换建议"] != row["词"]
        assert row["词"] not in row["替换建议"]
