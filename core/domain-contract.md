---
title: 领域契约
---

# 领域契约

## 领域的定义

领域只在私有仓库的 `manifest.yaml` 中定义一次。Skill、私有仓库、Drive 三处使用同一个领域 id。Skill 不写死领域列表，只规定一个领域必须包含哪些部分。

## 必须包含的部分

| 部分 | 位置 | 内容 |
|---|---|---|
| 领域入口 | Skill `domains/<id>/domain.md` | 路由与加载规则 |
| 数据契约 | Skill `domains/<id>/contract.md` | 文件头带 `version`；正文描述各张表的形态、来源、更正、粒度与校验规则 |
| 清单条目 | 私有仓库 `manifest.yaml` | 领域 id、标题、状态、契约版本、Drive 位置、记录 |
| 原则文件 | 私有仓库 `principles/domains/<id>.md` | 本领域的原则 |
| 摘要文件 | 私有仓库 `summaries/<id>.md` | 本领域的现状、趋势、异常 |

`planned` 领域在清单中只需 id、标题、状态，其余部分在改为 `active` 时补齐。

新建领域时复制 [领域入口模板](../templates/domain/domain.md) 和 [数据契约模板](../templates/domain/contract.md)。原则文件和摘要文件的模板见 [原则文件模板](../templates/principles.md) 和 [领域摘要模板](../templates/summary.md)。原则的写法见 [原则的提炼、生效、修订与退役](principle-lifecycle.md)，表的形态见 [数据模型与 Drive 布局](data-model.md)。

## 清单 `manifest.yaml`

```yaml
version: 1
drive_root: examined-life          # Drive 中的顶层文件夹名，下面的路径都相对于它
domains:
  - id: assets
    title: 资产
    status: active                 # active | planned
    contract_version: 1            # 对应 Skill 中 domains/assets/contract.md 文件头的 version
    drive:
      records: assets
      raw: _raw/assets
    records:
      - name: ledger
        kind: sheets               # sheets | markdown
        file: assets-ledger
  - id: health
    title: 健康
    status: planned
  - id: career
    title: 教育与职业
    status: planned
```

模板见 [清单模板](../templates/manifest.yaml)。

## 校验

- `check_skill.py`：检查 Skill 内的相对链接全部可达；每个 `domains/<id>/` 都包含 `domain.md` 和 `contract.md`；`templates/` 下的模板齐全。
- `check_me.py <个人记录路径>`：检查清单、启用领域的原则与摘要、契约版本、日志文件名与文件头。验证 `links` 的库内路径可达、`reviews` 指向已有决策，以及 `insight_state`（如填写）的取值。不判断正文是否真实或证据是否充分。
- `privacy_scan.py`：Skill 仓库中不得出现真实金额、账号、私有链接或私有仓库的内容。
- 资产领域账本校验沿用 finance-os 的脚本。账本可从 Drive 导出 xlsx 后在本地运行；网页版 ChatGPT 中由 AI 按 `contract.md` 的规则人工核对。
