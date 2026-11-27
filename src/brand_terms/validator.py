"""会员空间平台 · 用词与格式规范校验器（S4-BRAND-003）。

校验对象全部是本仓的交付物，不读平台、不读真实数据：
  - data/glossary.csv：术语表（AC1）
  - data/banned_words.csv：禁用词表（AC2）
  - docs/wording-guide.md：用词与格式章节（AC3、AC4）

格式判定口径与 docs/wording-guide.md 第五章、第六章逐字一致：
  - 对外金额以「元」显示并保留两位小数，数字与「元」之间加空格；
  - 日期统一 YYYY 年 M 月 D 日；时间统一 24 小时制 HH:MM；
  - 中文用全角标点，引号用「」；中英文与数字之间加空格；
  - 按钮 ≤ 6 个汉字，标题 ≤ 20 字。
"""

from __future__ import annotations

import csv
import re
from datetime import datetime
from pathlib import Path

GLOSSARY_COLUMNS = ["标准写法", "释义", "禁用写法", "示例句", "分类"]
GLOSSARY_CATEGORIES = [
    "会员权益", "资源对接", "商机", "活动类型", "候补", "入驻", "管家", "创始人播客",
]
BANNED_COLUMNS = ["词", "替换建议", "风险类型"]
BANNED_RISK_TYPES = ["夸大类", "承诺收益类", "歧视与冒犯类", "内部黑话", "英文缩写滥用"]

# 对外文案禁用的内部说法（指南第一章逐字列出）。
OUTWARD_FORBIDDEN = ["用户", "流量", "拉新", "裂变", "割韭菜", "私域", "公域"]

# 指南第一章必须逐字出现的称谓规则句（改写即判错，不靠模糊匹配）。
REQUIRED_ADDRESSING_PHRASES = [
    "对会员统一称「您」",
    "对外称「会员」而不是「用户」「流量」",
    "平台自称统一为占位名「会员空间平台」",
    "助手自称「我是您的助手」",
    "管家自称「您的管家」",
]

# AC3 要求各有正反示例的五类写法，对应指南第四章、第五章的小节标题关键词。
FORMAT_SECTIONS = ["数字", "日期", "时间", "金额", "标点"]

BUTTON_LIMIT = 6
TITLE_LIMIT = 20

_CJK = r"[\u4e00-\u9fff]"
_AMOUNT_RE = re.compile(r"^(\d{1,3}(,\d{3})+|\d+)\.\d{2} 元$")
_DATE_RE = re.compile(r"^(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日$")
_TIME_RE = re.compile(r"^([01]?\d|2[0-3]):[0-5]\d$")
_BUTTON_RE = re.compile(r"按钮[^。\n]*≤\s*6\s*个汉字")
_TITLE_RE = re.compile(r"标题[^。\n]*≤\s*20\s*字")


def load_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check_glossary(rows: list[dict]) -> list[str]:
    """AC1：术语表不少于 40 条，每条都有标准写法、释义、禁用写法与示例句。"""
    errors: list[str] = []
    if len(rows) < 40:
        errors.append("术语表只有 %d 条，少于 40 条" % len(rows))
    seen: set[str] = set()
    for i, row in enumerate(rows, start=2):  # 第 1 行是表头，数据从第 2 行起
        for col in GLOSSARY_COLUMNS:
            if not (row.get(col) or "").strip():
                errors.append("术语表第 %d 行缺少 %s" % (i, col))
        std = (row.get("标准写法") or "").strip()
        if std in seen:
            errors.append("术语表标准写法重复：%s" % std)
        seen.add(std)
        banned = (row.get("禁用写法") or "").strip()
        banned_alts = [x.strip() for x in banned.split("/") if x.strip()]
        if std and std in banned_alts:
            errors.append("术语表第 %d 行禁用写法含标准写法本身：%s" % (i, std))
        example = (row.get("示例句") or "").strip()
        if std and std not in example:
            errors.append("术语表第 %d 行示例句未出现标准写法：%s" % (i, std))
        cat = (row.get("分类") or "").strip()
        if cat and cat not in GLOSSARY_CATEGORIES:
            errors.append("术语表第 %d 行分类不在 8 类覆盖范围：%s" % (i, cat))
    for cat in GLOSSARY_CATEGORIES:
        if sum(1 for r in rows if (r.get("分类") or "").strip() == cat) < 1:
            errors.append("术语表未覆盖分类：%s" % cat)
    return errors


def check_banned(rows: list[dict]) -> list[str]:
    """AC2：禁用词表不少于 30 个词，每个词都有替换建议并标注风险类型。"""
    errors: list[str] = []
    if len(rows) < 30:
        errors.append("禁用词表只有 %d 个词，少于 30 个" % len(rows))
    seen: set[str] = set()
    for i, row in enumerate(rows, start=2):
        for col in BANNED_COLUMNS:
            if not (row.get(col) or "").strip():
                errors.append("禁用词表第 %d 行缺少 %s" % (i, col))
        word = (row.get("词") or "").strip()
        if word in seen:
            errors.append("禁用词表重复：%s" % word)
        seen.add(word)
        suggestion = (row.get("替换建议") or "").strip()
        if word and suggestion == word:
            errors.append("禁用词表第 %d 行替换建议与原词相同：%s" % (i, word))
        risk = (row.get("风险类型") or "").strip()
        if risk and risk not in BANNED_RISK_TYPES:
            errors.append("禁用词表第 %d 行风险类型不在 5 类范围：%s" % (i, risk))
    for risk in BANNED_RISK_TYPES:
        if sum(1 for r in rows if (r.get("风险类型") or "").strip() == risk) < 1:
            errors.append("禁用词表未覆盖风险类型：%s" % risk)
    return errors


def format_amount_cents(cents: int) -> str:
    """系统内部分存储转为对外文案：保留两位小数，以「元」显示，数字与「元」之间加空格。"""
    if cents < 0:
        raise ValueError("金额分值不得为负")
    return "%s 元" % format(cents / 100, ",.2f")


def is_valid_amount_text(text: str) -> bool:
    return bool(_AMOUNT_RE.match(text.strip()))


def is_valid_date_text(text: str) -> bool:
    m = _DATE_RE.match(text.strip())
    if not m:
        return False
    try:
        datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return False
    return True


def is_valid_time_text(text: str) -> bool:
    return bool(_TIME_RE.match(text.strip()))


def check_mixed_spacing(text: str) -> list[str]:
    """中英文与数字之间须加空格：返回未加空格的相邻位置描述。"""
    violations: list[str] = []
    for i in range(len(text) - 1):
        a, b = text[i], text[i + 1]
        a_cjk = bool(re.match(_CJK, a))
        b_cjk = bool(re.match(_CJK, b))
        a_alnum = a.isascii() and a.isalnum()
        b_alnum = b.isascii() and b.isalnum()
        if (a_cjk and b_alnum) or (a_alnum and b_cjk):
            violations.append("第 %d 字「%s%s」之间缺空格" % (i + 1, a, b))
    return violations


def check_punctuation(text: str) -> list[str]:
    """中文用全角标点：ASCII 标点紧贴汉字即违规（数字、时间内部的符号除外）。"""
    violations: list[str] = []
    for i, ch in enumerate(text):
        if ch not in ",.!?;:":
            continue
        left = text[i - 1] if i > 0 else ""
        right = text[i + 1] if i + 1 < len(text) else ""
        if bool(re.match(_CJK, left)) or bool(re.match(_CJK, right)):
            violations.append("第 %d 字 ASCII 标点「%s」紧贴汉字" % (i + 1, ch))
    return violations


def check_quotes(text: str) -> list[str]:
    """引号用「」，不用英文引号。"""
    return ["含英文引号" ] if '"' in text else []


def check_button_length(text: str) -> bool:
    return len(text) <= BUTTON_LIMIT


def check_title_length(text: str) -> bool:
    return len(text) <= TITLE_LIMIT


def check_outward_terms(text: str) -> list[str]:
    """对外文案不得出现内部说法。"""
    return [w for w in OUTWARD_FORBIDDEN if w in text]


def guide_sections(md: str) -> dict[str, str]:
    """按 ### 小节切分指南正文，返回 {小节标题: 小节正文}。"""
    sections: dict[str, str] = {}
    current: str | None = None
    for line in md.splitlines():
        if line.startswith("### "):
            current = line[4:].strip()
            sections[current] = ""
        elif current is not None:
            sections[current] += line + "\n"
    return sections


def check_guide(md: str) -> list[str]:
    """AC3、AC4：五类写法各有正反示例；按钮与标题的长度上限写明具体字数。"""
    errors: list[str] = []
    for phrase in REQUIRED_ADDRESSING_PHRASES:
        if phrase not in md:
            errors.append("指南缺少称谓规则句：%s" % phrase)
    sections = guide_sections(md)
    for keyword in FORMAT_SECTIONS:
        hits = [t for t in sections if keyword in t]
        if not hits:
            errors.append("指南缺少「%s写法」小节" % keyword)
            continue
        body = sections[hits[0]]
        if "正例" not in body:
            errors.append("「%s写法」小节缺少正例" % keyword)
        if "反例" not in body:
            errors.append("「%s写法」小节缺少反例" % keyword)
    if not _BUTTON_RE.search(md):
        errors.append("指南未写明按钮长度上限具体字数（按钮 ≤ 6 个汉字）")
    if not _TITLE_RE.search(md):
        errors.append("指南未写明标题长度上限具体字数（标题 ≤ 20 字）")
    return errors


def validate_all(root: Path) -> tuple[list[str], dict]:
    """校验全部交付物，返回（错误清单，计数摘要）。"""
    glossary = load_csv(root / "data" / "glossary.csv")
    banned = load_csv(root / "data" / "banned_words.csv")
    guide = (root / "docs" / "wording-guide.md").read_text(encoding="utf-8")
    errors: list[str] = []
    errors += check_glossary(glossary)
    errors += check_banned(banned)
    errors += check_guide(guide)
    summary = {
        "glossary_rows": len(glossary),
        "banned_rows": len(banned),
        "glossary_categories": len({r.get("分类") for r in glossary}),
        "banned_risk_types": len({r.get("风险类型") for r in banned}),
        "errors": len(errors),
    }
    return errors, summary
