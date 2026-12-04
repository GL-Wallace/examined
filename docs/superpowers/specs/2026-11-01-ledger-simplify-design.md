# 账本精简：只删不加

## 意图

同一信息在三个地方各存一份，判断"哪份算数"要靠猜。目标是每类信息只有一个权威位置，不引入新概念。

## 三个容器的权威划分

| 容器 | 权威内容 |
|---|---|
| `examined`（公开 Skill） | 方法与参考资料。参考资料不代表用户立场 |
| `examined-me`（私有仓库） | 用户的选择：`principles/`、`journal/`、`summaries/` |
| Drive `examined-life/`（文件夹） | 事实：账本 `02`、`03`、`04` 三张表 |

## 改动

- 账本删除 `00 Dashboard`（视图，由 `summaries/assets.md` 承担）和 `01 Rules`（参数与主动投资例外，迁到 `principles/domains/assets.md`）。契约 version 1 → 2。
- 参数数值变更（如定投金额）写 `decision` 日志，并在数值后链接；修订提案只用于规则本身变化。
- `validate_ledger.py` 不再解析规则，只按"月 + 币种"汇总 `Passive Buy`；计划与实际的对照由 AI 读 principles 完成。
- 命名统一：私有仓库叫 `examined-me`，Drive 文件夹叫 `examined-life`。

## 方案比较

1. 只删不加（采用）：删两张表，参数迁到 principles。
2. 保留 `01 Rules`，principles 引用它：仍是两处来源。
3. 新增学派表、参数编号等概念：项目更复杂，用户否决。
