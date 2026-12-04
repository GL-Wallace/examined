# 账本精简实施计划

1. examined：`validate_ledger.py`、`validate_template.py`、`validate_fixture.py` 去掉 `00`/`01`；模板 xlsx 删两张表；fixture 删 `rules`；契约 version 2；references 中 `01 Rules` 改指私有仓库 principles；`principle-lifecycle.md`、`decision-flow.md` 写明参数变更走 `decision`；`domain.md` 注明参考资料不代表立场；`examined-life` 仓库名改为 `examined-me`。
2. examined-me：备份账本到 `_archive/`；删 `00`/`01`，改 `02!C2` 指引；参数与例外迁入 `principles/domains/assets.md`；manifest `contract_version: 2`；重生成 `summaries/assets.md`。
3. 校验：pytest、check_skill、privacy_scan、validate_ledger、check_life。
