"""校验器命令行入口：校验术语表、禁用词表与指南正文，全部通过打印 VALIDATOR: PASS。

用法（在仓根目录）：
    python3 -m brand_terms
    PYTHONPATH=src python3 -m brand_terms
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from brand_terms.validator import validate_all


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    errors, summary = validate_all(root)
    print("术语表：%d 条，覆盖 %d 类" % (summary["glossary_rows"], summary["glossary_categories"]))
    print("禁用词表：%d 个词，覆盖 %d 类风险" % (summary["banned_rows"], summary["banned_risk_types"]))
    if errors:
        print("VALIDATOR: FAIL（%d 项）" % len(errors))
        for e in errors:
            print("  - %s" % e)
        return 1
    print("VALIDATOR: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
