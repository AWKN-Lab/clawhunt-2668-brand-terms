"""AC4：按钮与标题的长度上限写明具体字数。"""

from brand_terms.validator import check_button_length, check_title_length


def test_ac4_guide_states_exact_limits(guide_md):
    assert "按钮 ≤ 6 个汉字" in guide_md
    assert "标题 ≤ 20 字" in guide_md


def test_ac4_button_limit_boundary():
    assert check_button_length("立即预约")  # 4 个汉字
    assert check_button_length("立即预约参观")  # 6 个汉字，正好达标
    assert not check_button_length("马上预约参观吧")  # 7 个汉字，超限


def test_ac4_title_limit_boundary():
    assert check_title_length("会员专享活动报名开始")  # 10 字
    assert check_title_length("会员专享活动报名现已开始请提前准备好材料")  # 20 字，正好达标
    assert not check_title_length("会员专享活动报名现已开始请提前准备好全部材料")  # 22 字，超限


def test_ac4_guide_examples_match_limits(guide_md):
    assert "「立即预约」（4 个汉字）" in guide_md
    assert "「马上预约参观吧」（7 个汉字，超限）" in guide_md
    assert "「会员专享活动报名开始」（10 字）" in guide_md
    assert "「会员专享活动报名现已开始请提前准备好全部材料」（22 字，超限）" in guide_md
