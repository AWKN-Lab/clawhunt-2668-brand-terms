# clawhunt-2668-brand-terms

ClawHunt #2668（S4-BRAND-003）最小可验证样品：会员空间平台 · 用词与格式规范——称谓、术语表、禁用词与中英混排。

本仓只覆盖本单范围：语气指南的用词与格式章节（Markdown 与 Word）、术语表（42 条）、禁用词与替换建议表（32 个词）、格式速查表，外加校验器与测试。只用虚构测试数据，不出现客户名称与任何真实个人信息；平台自称统一为占位名「会员空间平台」。

## 交付物

| 交付物 | 文件 |
|---|---|
| 用词与格式章节（Markdown） | `docs/wording-guide.md`（由 `docs/wording-guide.template.md` + `data/*.csv` 生成，见下） |
| 用词与格式章节（Word） | `docs/wording-guide.docx`（由 `scripts/build_docx.py` 生成） |
| 术语表（42 条，可导入表格） | `data/glossary.csv` |
| 禁用词与替换建议表（32 个词，可导入表格） | `data/banned_words.csv` |
| 格式速查表 | `docs/format-cheatsheet.md` |
| 校验器 | `src/brand_terms/validator.py`（`PYTHONPATH=src python -m brand_terms`） |
| 测试 | `tests/`（pytest，25 项） |
| 变异自证 | `scripts/mutation_check.py` |

## 一键复跑

```bash
bash setup.sh
```

自测分四步，全部通过打印 `SELFTEST: PASS`：校验器（术语表 + 禁用词表 + 指南正文）→ pytest → 变异自证 → MANIFEST 核验。实测：pytest 25 passed，校验器 `VALIDATOR: PASS`，变异自证 `MUTATION CHECK: PASS`。

说明：本机 `/tmp` 是 512M tmpfs，满时 pip 会报 `No space left on device`；`setup.sh` 已把 pip 临时目录改到仓内 `.tmp-pip/`（见 `.gitignore`，不进 MANIFEST），不依赖 `/tmp` 余量。

## 重新生成

- 改术语表或禁用词表后：`python3 scripts/build_guide.py` 重生成 `docs/wording-guide.md`，再 `python3 scripts/build_docx.py` 重生成 Word 版，最后重算 MANIFEST（见下）。
- `docs/wording-guide.md` 是生成产物，不要手工改；改模板 `docs/wording-guide.template.md` 或 `data/*.csv`。
- Word 版生成是确定性的：同一份输入两次构建 SHA256 一致（实测 `77fd6f950b1b6689be543acba18e34772ca10279a520a754e430fe57e92aaee7`，构建时两表内容如有改动 SHA 会变）。

## MANIFEST

`MANIFEST` 是除自身外的全部文件 SHA256 清单。重算方法（在仓根目录）：

```bash
find . -type f -not -path './.git/*' -not -path './.venv/*' -not -path './.tmp-pip/*' \
  -not -path './__pycache__/*' -not -path './.pytest_cache/*' \
  -not -name MANIFEST -not -path './evidence/selftest-setup-sh-20261127.log' \
  | sort | xargs sha256sum > MANIFEST
```

`evidence/selftest-setup-sh-20261127.log` 不进清单：它是自测的输出文件，写入即改变自身哈希，无法列入清单自证；该日志仍在仓内，README 已写明。

## 已知限制

- 本单是文档交付，无后端、无数据库、无真实接口；校验器与测试只验证交付物自身（条数、字段完整、格式规则、正反示例、长度上限），不接真实 CMS、CRM 或短信网关。
- 禁用词的风险类型按任务单的广告法常见风险划分，不是律师意见；中标后最终法务复核由客户方法务另行安排。
- Word 版是生成产物：重新生成后须重算 MANIFEST，否则 `setup.sh` 第 4 步会失败。
- 术语表示例句与指南正例全部使用虚构数据；「会员空间平台」是任务单指定的占位名，不是真实客户名称。
