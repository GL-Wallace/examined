---
title: 资产领域契约
type: contract
domains: ["assets"]
version: 2                  # 私有仓库 manifest.yaml 中的 contract_version 须与此一致
---

# 资产领域契约

## 记录

资产领域只有一份记录：Drive `assets/assets-ledger`，Google Sheets 格式，结构来自 [账本模板](ledger-template.xlsx)。账本只记事实，共三张表，表名、列名沿用 finance-os，不加列。投资参数（储备下限、月度定投金额）和主动投资例外是我的选择，写在私有仓库 `principles/domains/assets.md`，变更走决策日志；汇总视图由私有仓库 `summaries/assets.md` 承担。

| 表 | 形态 | 修改规则 |
|---|---|---|
| `02 Balance Sheet` | 快照 `snapshot` | 当前值可更新；时点状态靠月度关账冻结到 `_archive/` |
| `03 Monthly History` | 周期 `period` | 当月行可更新，关账后该行冻结 |
| `04 Investment Flow` | 事件 `event` | 只追加，错了追加更正行 |

通用约定：

- 每张表第 1 行是标题，第 2 行是说明，第 4 行是表头，数据从第 5 行开始。
- CNY、USD、HKD 三种货币各自计算，不合并。没有明确的、带日期的换算依据时，不得相加或推算合并净资产。
- 公式列保持公式，不手填数值。

## `02 Balance Sheet`

形态：快照 `snapshot`。`B2` 是快照日期。

表头：`ACCOUNT`、`ASSET NAME`、`TICKER / CODE`、`CURRENCY`、`QUANTITY`、`AVG COST PRICE`、`CURRENT PRICE`、`CURRENT VALUE LOCAL`、`NOTES`。

修改规则：在一个快照日期整体更新当前值，`CURRENT VALUE LOCAL` 保持公式。历史时点不在本表保留，靠月度关账的归档文件冻结。

## `03 Monthly History`

形态：周期 `period`。一行是一个经济月。

表头：`ECONOMIC MONTH-END`、`SALARY CNY`、`OTHER EARNED CNY`、`LIVING EXPENSE CNY`、`OTHER EXTERNAL FLOW CNY`、`NET SAVING CNY`、`CNY ASSETS`、`USD ASSETS`、`HKD ASSETS`、`CLOSE STATUS`、`NOTES`。

`CLOSE STATUS` 的取值：`Awaiting Month-End Snapshot`、`Awaiting Monthly Inputs`、`Ready to Close`、`Closed`。

修改规则：当月行在关账前可以更新。关账时冻结 `CNY ASSETS`、`USD ASSETS`、`HKD ASSETS` 三个值，`CLOSE STATUS` 置为 `Closed`，之后该行不再修改。`NET SAVING CNY` 保持公式。

## `04 Investment Flow`

形态：事件 `event`。一行是一件实际发生的投资或换汇事件，按实际日期记录。

表头：`EVENT DATE`、`ACTION`、`ASSET / PURPOSE`、`TICKER`、`CURRENCY`、`AMOUNT LOCAL`、`QUANTITY`、`CNY PAID / RECEIVED (FX ONLY)`、`NOTES`。

`ACTION` 的取值：`Passive Buy`、`Passive Sell`、`Active Buy`、`Active Sell`、`FX Buy`、`FX Sell`、`Dividend`、`Interest`、`Fee`。

修改规则：只追加。不编造日期，不回填事件。`Passive Buy` 行证明投入已执行；计划金额在私有仓库 `principles/domains/assets.md`，计划与实际的偏差只报告。

## 来源

来源写在已有的 `NOTES` 列，不另设来源列。格式二选一：

- `来源：<_raw 文件名>`，如 `来源：2026-10-31-cmb-statement.pdf`。
- `来源：手动`。

`02 Balance Sheet`、`03 Monthly History`、`04 Investment Flow` 的每一行都要填来源。

## 更正

`04 Investment Flow` 的行永远不改。发现错误时：

1. 追加一行冲销行：各列照抄原行，`AMOUNT LOCAL` 取反，`NOTES` 写 `更正：第 N 行，原因`。
2. 再追加一行正确的记录，照常填写来源。

`AMOUNT LOCAL` 平时填正数，由 `ACTION` 表示方向；`validate_ledger.py` 会把冲销行报为金额非正，核对时按本约定识别为更正，不视为错误。

## 粒度

账本不是逐笔银行流水。`02 Balance Sheet` 记到持仓；`03 Monthly History` 记月度汇总的收入和支出；`04 Investment Flow` 记到每一笔投资、换汇、分红、利息和费用。更细的明细留在 `_raw/assets/` 的原件中，需要时再提取。

## 月度关账

资产领域按以下顺序关账：

1. 整理 `_inbox/`，属于资产的原件改名后移入 `_raw/assets/`。
2. 更新 `02 Balance Sheet` 到月末快照，补齐 `04 Investment Flow` 当月事件，校验记录；填写 `03 Monthly History` 当月行，冻结三种货币的资产值，`CLOSE STATUS` 置为 `Closed`。
3. 将账本导出为 xlsx，存入 `_archive/assets/YYYY-MM-assets-ledger.xlsx`，作为冻结快照。
4. 在私有仓库生成 `periods/assets/YYYY-MM.md`，状态为 `closed`。
5. 重新生成 `summaries/assets.md` 和 `summaries/overview.md`，提交到私有仓库。

## 校验规则

1. 三张表齐全，表名一致，第 4 行表头与本契约一致。
2. `04 Investment Flow` 的 `ACTION` 和 `CURRENCY` 只取本契约列出的值，`CURRENCY` 只取 CNY、USD、HKD。
3. `Closed` 的月份行有月末日期、工资、生活支出，且 `NET SAVING CNY` 与公式一致。
4. 能导出 xlsx 时，运行 `scripts/assets/validate_ledger.py <账本文件>`；不能导出时，由 AI 按本契约逐条人工核对。规则细节见 [账本与净资产](references/ledger-and-net-worth.md)。
