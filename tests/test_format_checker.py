"""格式检查函数单测：金额、日期、时间、混排、标点、引号、对外称谓。"""

from brand_terms.validator import (
    check_mixed_spacing,
    check_outward_terms,
    check_punctuation,
    check_quotes,
    format_amount_cents,
    is_valid_amount_text,
    is_valid_date_text,
    is_valid_time_text,
)


def test_amount_format_and_validation():
    assert format_amount_cents(120000) == "1,200.00 元"
    assert format_amount_cents(0) == "0.00 元"
    assert format_amount_cents(99) == "0.99 元"
    assert is_valid_amount_text("1200.00 元")
    assert is_valid_amount_text("1,200.00 元")
    assert not is_valid_amount_text("1200 元")  # 未保留两位小数
    assert not is_valid_amount_text("1200.00元")  # 数字与「元」之间缺空格
    assert not is_valid_amount_text("¥1200.00 元")  # 不写 ¥ 符号
    assert not is_valid_amount_text("1200.0 元")  # 只有一位小数


def test_date_validation():
    assert is_valid_date_text("2026 年 12 月 21 日")
    assert is_valid_date_text("2026 年 1 月 5 日")
    assert not is_valid_date_text("2026-12-21")
    assert not is_valid_date_text("12 月 21 日")  # 年份不得省略
    assert not is_valid_date_text("2026 年 13 月 1 日")  # 不存在的月份
    assert not is_valid_date_text("2026 年 2 月 30 日")  # 不存在的日期


def test_time_validation():
    assert is_valid_time_text("9:00")
    assert is_valid_time_text("18:00")
    assert not is_valid_time_text("上午 9 点")
    assert not is_valid_time_text("24:00")
    assert not is_valid_time_text("9 点")


def test_mixed_spacing():
    assert check_mixed_spacing("请打开会员空间平台 App 查看。") == []
    assert check_mixed_spacing("本场活动名额为 30 人。") == []
    assert check_mixed_spacing("请打开会员空间平台App查看。") != []
    assert check_mixed_spacing("本场活动名额为30人。") != []


def test_punctuation_and_quotes():
    assert check_punctuation("欢迎您参加闭门会，请提前报名。") == []
    assert check_punctuation("欢迎您参加闭门会,请提前报名。") != []
    assert check_punctuation("管家说：「请在 24 小时内确认。」") == []
    assert check_quotes("管家说：「请在 24 小时内确认。」") == []
    assert check_quotes('管家说："请在 24 小时内确认。"') != []


def test_outward_terms():
    assert check_outward_terms("欢迎会员预约参观。") == []
    assert "用户" in check_outward_terms("欢迎用户预约参观。")
    assert "流量" in check_outward_terms("流量增长很快。")
    assert "拉新" in check_outward_terms("拉新活动开始了。")
