# 验收证据（S4-BRAND-003，#2668）

验收标准原文取自平台实读（2026-11-27 curl `GET /api/v1/problems/2668`，status bidding，预算 $100.00，截止 2026-12-21T15:59:59），逐条对照如下。实测日志见 `evidence/`。

## AC1：术语表不少于 40 条，每条都有标准写法、释义、禁用写法与示例句

- 通过。`data/glossary.csv` 共 42 条，5 列（标准写法、释义、禁用写法、示例句、分类），无空字段，标准写法无重复，每条示例句都出现本条标准写法。
- 分类覆盖任务单要求的 8 类：会员权益 6 条、资源对接 6 条、商机 6 条、活动类型 6 条、候补 4 条、入驻 5 条、管家 5 条、创始人播客 4 条。
- 证据：`tests/test_ac1_glossary.py` 5 项全过；校验器 `VALIDATOR: PASS`（见 `evidence/validator-20261127.log`）。

## AC2：禁用词表不少于 30 个词，每个词都有替换建议并标注风险类型

- 通过。`data/banned_words.csv` 共 32 个词，3 列（词、替换建议、风险类型），无空字段，无重复词，替换建议均与原词不同。
- 风险类型覆盖任务单要求的 5 类：夸大类 7 个、承诺收益类 7 个、歧视与冒犯类 6 个、内部黑话 6 个、英文缩写滥用 6 个。
- 证据：`tests/test_ac2_banned.py` 4 项全过；校验器 `VALIDATOR: PASS`。

## AC3：数字、日期、时间、金额、标点写法各有正反示例

- 通过。`docs/wording-guide.md` 第四章（数字、日期、时间、金额）与第五章（标点）各有独立小节，每节都有正例与反例表；指南正例本身通过格式检查（金额 `1200.00 元`、`1,200.00 元`，日期 `2026 年 12 月 21 日`，时间 `9:00`、`18:00`）。
- 证据：`tests/test_ac3_format_examples.py` 3 项全过；校验器 `VALIDATOR: PASS`。

## AC4：按钮与标题的长度上限写明具体字数

- 通过。指南第六章写明：按钮 ≤ 6 个汉字（正例「立即预约」4 个汉字，反例「马上预约参观吧」7 个汉字）；标题 ≤ 20 字（正例「会员专享活动报名开始」10 字，反例「会员专享活动报名现已开始请提前准备好全部材料」22 字）。计数口径：按字符数计，汉字、数字、字母各计 1 个字符。
- 证据：`tests/test_ac4_length_limits.py` 4 项全过；校验器 `VALIDATOR: PASS`。

## 附加验证

- pytest：25 passed（见 `evidence/pytest-20261127.log`），Python 3.12.3，pytest 9.2.0，python-docx 1.1.0。
- 变异自证：`MUTATION CHECK: PASS`（见 `evidence/mutation-20261127.log`）——A 相原仓 25 passed；B 相清空 1 条术语释义后 `test_ac1_glossary_each_row_complete` 变红（1 failed, 4 passed）；C 相原仓再跑 25 passed，`data/glossary.csv` SHA256 未变。
- Word 版：`docs/wording-guide.docx` 由 `scripts/build_docx.py` 生成，含术语表 43 行（表头 + 42 条）与禁用词表 33 行（表头 + 32 个词），见 `tests/test_docx.py` 3 项。
- 一键复跑：`bash setup.sh` → `SELFTEST: PASS`（见 `evidence/selftest-setup-sh-20261127.log`）。
- 全新克隆重跑：`git clone https://github.com/AWKN-Lab/clawhunt-2668-brand-terms.git` 后 `bash setup.sh` → `SELFTEST: PASS`（HEAD 77dc0916f3d6b2cf6c47ad31504486776c1b0e07，克隆验证日志见回执目录 `2668-clone-verify-20261127.log`）。
- MANIFEST：除自身与自测输出日志外全部文件 SHA256 清单，`sha256sum -c MANIFEST` 全 OK。

## 未执行（诚实记录）

- 无。本单 4 条验收标准全部由本地测试覆盖通过；无云上、无真实库、无真实网关依赖。
