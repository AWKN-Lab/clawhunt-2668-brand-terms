"""AC3：数字、日期、时间、金额、标点写法各有正反示例。"""

from brand_terms.validator import (
    FORMAT_SECTIONS,
    check_guide,
    guide_sections,
    is_valid_amount_text,
    is_valid_date_text,
    is_valid_time_text,
)


def test_ac3_guide_has_no_errors(guide_md):
    assert check_guide(guide_md) == []


def test_ac3_each_format_section_has_positive_and_negative(guide_md):
    sections = guide_sections(guide_md)
    for keyword in FORMAT_SECTIONS:
        hits = [t for t in sections if keyword in t]
        assert hits, "缺少「%s写法」小节" % keyword
        body = sections[hits[0]]
        assert "正例" in body, "「%s写法」缺少正例" % keyword
        assert "反例" in body, "「%s写法」缺少反例" % keyword


def test_ac3_guide_positive_examples_pass_checker(guide_md):
    # 指南正例本身须通过格式检查：金额、日期、时间各取一例实测。
    assert is_valid_amount_text("1200.00 元")
    assert is_valid_amount_text("1,200.00 元")
    assert is_valid_date_text("2026 年 12 月 21 日")
    assert is_valid_time_text("9:00")
    assert is_valid_time_text("18:00")
    assert "会费 1200.00 元" in guide_md
    assert "2026 年 12 月 21 日" in guide_md
    assert "9:00 至 18:00" in guide_md
