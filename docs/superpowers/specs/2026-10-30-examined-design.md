# Examined 设计文档

> The unexamined life is not worth living. — Socrates

## 1. 意图

把个人的价值观、原则、现状和决策过程数据化，让任何 AI 读取后都能理解"我是谁、我信什么、我现在怎样"，并以此参与决策。最终目的不是让 AI 替我决策，而是通过与 AI 持续商量决策，提升我自己的认知与决策能力。

两个基本观点：

- 数据是客观的，不随个人意识而转移。
- 日志记录认知的变化，和数据同样重要。

## 2. 目标、非目标、反目标

目标：

- 一套可迁移的方法（Skill），换 AI、换电脑都能用。
- 一套私有的认知记录，能看出思考如何演变。
- 一套以 Google Drive 为唯一权威的数据存放规则。
- 第一个领域"资产"由 finance-os 改造并跑通，之后按同一模板逐个接入"健康"和"职业"。

非目标：

- 本期不设计健康、职业两个领域的数据细节，只预留位置。
- 不建数据库。只有遇到时序大数据（如 Apple Watch）时，才在分析时临时生成查询缓存，用完即弃。
- 不做自动化交易、自动记账或任何代替本人执行的操作。

反目标（技术上能用、但等于失败的情况）：

- AI 顺着我说，没有挑战我的判断。
- 原则变成一句口号，没有适用条件和反例，无法修正。
- 同一份数据出现两个权威版本。
- 新增一个领域，需要改动多处、多套命名。

## 3. 约束

- 主要使用场景：网页版 ChatGPT，通过 Google Drive 连接器和 GitHub 连接器读取。已实测可用。本地 AI 工具（如 Trae）为可选场景。
- 操作系统 Linux，没有官方 Drive 桌面客户端。
- AI 可以直接读取原始数据，不做脱敏。
- 不在公开位置存放任何真实个人数据。

## 4. 命名规则

所有标识符（仓库名、文件夹名、文件名、领域 id、字段名）一律使用英文小写，单词之间用连字符连接，不夹杂中文。文件的正文内容一律用中文，标识符在正文中出现时放进代码格式。每份文件的中文标题写在文件头的 `title` 字段里。

两个例外：Python 脚本按语言惯例用下划线（如 `check_life.py`）；资产账本沿用 finance-os 的表名和列名（如 `02 Balance Sheet`），因为 16 份方法文档引用了这些名称。

命名对应的设计含义：

| 名称 | 是什么 | 为什么叫这个 |
|---|---|---|
| `examined` | Skill 仓库：方法 | 审视的方法本身，不属于任何人 |
| `examined-life` | GitHub 私有仓库：认知 | "被审视的人生"，是我的原则与思考 |
| `examined-life` | Google Drive 文件夹：事实 | 和私有仓库同名：同一个人，分两处存放，私有仓库放文字认知，Drive 放数据事实 |
| `assets` / `health` / `career` | 领域 id | 资产、健康、教育与职业 |

## 5. 关键决定

1. 两个独立仓库。本地使用时，私有仓库 clone 到 `examined/life/`，并在 Skill 仓库的 `.gitignore` 中忽略。也可以用环境变量 `EXAMINED_LIFE` 指向其他位置。网页版 ChatGPT 通过 GitHub 连接器分别读取两个仓库。
2. Drive 是数据的唯一权威，不建数据库。ChatGPT 直接读取，Sheets 自带版本历史。
3. 结构化数据用原生 Sheets，只追加行。连接器能写入时 AI 直接追加；不能写入时 AI 给出可粘贴的行，由我录入。
4. 文件夹按领域划分。数据形态（快照、事件等）写在每张表的契约里，不作为文件夹。

## 6. 总体结构

| 容器 | 位置 | 内容 | 性质 |
|---|---|---|---|
| `examined` | GitHub 仓库（可公开） | 方法：分诊、决策流程、数据规则、领域方法、校验脚本 | 可复用，不含个人信息 |
| `examined-life` | GitHub 私有仓库 | 认知：原则、日志、摘要、结算结论、清单 | 纯文字，git 记录思考的演变 |
| `examined-life/` | Google Drive 文件夹 | 事实：原件、结构化记录、冻结快照 | 唯一的数据权威 |

AI 的读取路径：

1. 读取 Skill 的 `SKILL.md`，了解方法。
2. 读取私有仓库根目录的 `manifest.yaml`，得到已启用的领域，以及每个领域在 Drive 中的位置。
3. 读取 `summaries/overview.md` 进行分诊，再按需要往下读取。

领域只在 `manifest.yaml` 中定义一次。Skill、私有仓库、Drive 三处使用同一个领域 id。Skill 不写死领域列表，只规定一个领域必须包含哪些部分。

## 7. Skill 仓库：`examined`

```text
examined/
  SKILL.md                     入口：分诊、分级加载、路由、AI 职能摘要
  core/
    triage.md                  分诊三问与加载档位规则
    decision-flow.md           决策流程与日志结构
    ai-roles.md                AI 三职能与启发规则
    data-model.md              数据形态、三层数据、数据流、更正规则
    principle-lifecycle.md     原则的提炼、生效、修订、退役
    domain-contract.md         一个领域必须提供的部分
  templates/
    manifest.yaml              私有仓库清单模板
    decision.md                决策日志模板
    insight.md                 洞见模板
    review.md                  复盘模板
    principles.md              原则文件模板（含单条原则的条目格式）
    amendment.md               修订提案模板
    summary.md                 领域摘要模板
    period.md                  关账结论模板
    domain/                    新建领域时复制的骨架
  domains/
    assets/                    第一个领域，由 finance-os 改造
      domain.md                领域入口：路由与加载规则
      contract.md              数据契约：五张表、形态、校验规则
      references/              finance-os 的方法文档
      ledger-template.xlsx     空白账本模板
  scripts/
    check_life.py              校验私有仓库结构、清单、文件头
    check_skill.py             校验 Skill 自身的链接与结构
    privacy_scan.py            防止个人数据进入 Skill 仓库
    assets/validate_ledger.py  资产账本校验（来自 finance-os）
  tests/                       脚本的测试与合成样例数据
  agents/openai.yaml           ChatGPT 等平台的接入说明
```

### 7.1 分诊与分级加载

每次会话开头，AI 回答三个问题：

1. 涉及几个领域？
2. 是否可逆？
3. 影响大不大？

| 档位 | 触发条件 | 加载内容 |
|---|---|---|
| 简答 | 单领域、可逆、影响小，或者只是概念问答 | 总览摘要和一个领域摘要 |
| 标准 | 单领域的诊断或可逆决策 | 加上该领域的原则和记录 |
| 完整 | 跨领域、不可逆或影响大 | 加上宪法、跨领域取舍、相关的历史日志 |

处在边界上时按高一档处理。回答开头用一行写明本次的档位和加载的文件。用户说"深入"或"简答"时，按要求改档。

AI 通读所有领域的摘要后，自行判断牵涉哪些领域。系统不维护领域关系图。反复出现的跨领域关联，会通过日志沉淀到 `trade-offs.md`。

### 7.2 AI 三职能

- 信息扩展：在广度上补充我没考虑到的选项和因素，在深度上把问题对应到已有的思维模型和领域知识。
- 跨领域关联推理：指出一个决策对其他领域的影响。
- 认知镜子：指出盲点，指出与既有原则或过去判断之间的矛盾。

启发规则（写入 `core/ai-roles.md`）：

1. 先问后答：先让我说出判断和理由，再进行补充。
2. 强化反方：把我没选的选项论证到最强。
3. 对照过去：引用我过去的日志和原则。
4. 给出框架：说明这类问题在已有知识中是怎么被思考的。
5. 收尾追问：会话结束时问"今天哪个想法变了"。
6. 间隔回访：适时翻出旧的洞见，问"现在还这么认为吗"。

### 7.3 决策流程

初判 → AI 扩展 → 再判 → 质询 → 我决定 → 记录日志 → 到期复盘。

日志记录三次判断（初判、再判、决定）之间的差异。差异本身就是认知变化的证据。

## 8. 私有仓库：`examined-life`

```text
examined-life/
  manifest.yaml                清单：唯一的配置入口
  README.md                    本仓库的规则说明
  principles/
    constitution.md            宪法，最高层
    trade-offs.md              跨领域取舍，与宪法分开存放
    domains/
      assets.md                领域原则
    amendments/
      2026-11-02-xxx.md        修订提案
  journal/
    decisions/2026/2026-10-30-xxx.md
    insights/2026/2026-10-30-xxx.md
    reviews/2026/2026-12-30-xxx.md
  summaries/
    overview.md                跨领域总览，分诊时最先读取
    assets.md
  periods/
    assets/2026-10.md          关账结论，关账后冻结
```

| 目录 | 谁写 | 何时写 | 修改规则 |
|---|---|---|---|
| `manifest.yaml` | 我，AI 可以提议 | 新增领域、Drive 位置变化时 | 可以修改 |
| `principles/` | AI 提议，我批准 | 复盘中提炼出规律时 | 只能通过 `amendments/` 修改 |
| `journal/` | AI 起草，我审阅 | 会话结束时 | 只追加，复盘另起文件 |
| `summaries/` | AI | 每次整理数据后 | 整体覆盖，靠 git 保留变化轨迹 |
| `periods/` | AI 起草，我确认 | 关账时 | 关账后冻结 |

### 8.1 文件头

每份文件都以 YAML 文件头开始，方便检索和校验：

```yaml
---
type: decision          # decision | insight | review | principles | amendment | summary | period
title: 是否提前还房贷
date: 2026-10-30
domains: [assets, career]
status: open            # 取值见下表
links: []               # 关联的其他文件，写相对路径
---
```

| type | 允许的 status |
|---|---|
| `decision` | `open`（待复盘）、`reviewed`（已复盘） |
| `insight` | `final` |
| `review` | `final` |
| `principles` | `current` |
| `amendment` | `proposed`、`approved`、`rejected` |
| `summary` | `current` |
| `period` | `closed` |

字段含义和必填项：

- `date`：日志、修订提案、关账结论是创建日期；`summary` 和 `principles` 是最后更新日期。
- `decision` 必填 `review_on`（复盘日期）。`review` 必填 `reviews`（指向被复盘的决策文件）。
- 决策被复盘后，只允许把 `status` 从 `open` 改为 `reviewed`，这是唯一一处允许修改已入库日志的地方。
- 洞见不改状态。新洞见推翻旧洞见时，在新文件的 `links` 里指向旧文件。
- `period` 在关账完成时一次生成，状态直接为 `closed`，之后不再修改。

### 8.2 日志的三种类型

不设门槛。会话结束时，AI 判断本次会话属于哪一类，并问我是否记录：

| 类型 | 何时用 | 内容 |
|---|---|---|
| `decision` 决策 | 做了或准备做一个选择 | 背景、初判、AI 扩展、再判、质询、决定、因素及权重、假设、预期、复盘日期 |
| `insight` 洞见 | 讨论或学习中出现了新认识或观点变化 | 原来怎么想、现在怎么想、为什么变 |
| `review` 复盘 | 决策到了复盘日期 | 结果、逐条核对假设、归因（判断 / 运气 / 外部因素）、学到什么 |

闲聊不记录。日志不按领域分文件夹，领域写在文件头的 `domains` 字段里。

### 8.3 原则的提炼

一件事的结果有多种原因，所以原则不能从单次结果里直接得出：

1. 决策时拆开记录因素和假设。
2. 复盘时做归因，不只评判对错。
3. 同一个因素在至少 3 份复盘或洞见里起了作用，AI 才把它列为候选原则。

原则按文件组织，一个文件装多条原则：`constitution.md`、`trade-offs.md`、`domains/<id>.md`。文件头的 `type` 为 `principles`，`status` 固定为 `current`。每条原则是正文中的一个小节，结构如下：

- 编号：文件内唯一，如 `assets-003`，供日志和修订提案引用。
- 规则内容、适用条件、不适用的情形。
- 证据链接、反例链接。
- 来源：已有观点 / 借用基线 / 日志提炼。
- 置信度：低 / 中 / 高。
- 状态：候选 / 生效 / 退役。退役的原则保留在原处，不删除。

原则的回流路径：

- 单领域的规律，进入 `principles/domains/<id>.md`。
- 跨领域的取舍，进入 `trade-offs.md`。
- 稳定的取舍规则，由 AI 提议升格为宪法修订，经我批准后合入。

初版宪法借用 finance-os 的 `philosophy-constitution.md`，标注为"借用基线"。

### 8.4 清单 `manifest.yaml`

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

## 9. Drive 文件夹：`examined-life/`

```text
examined-life/
  _inbox/                      暂存区：还没处理的原件，保留原文件名
  _raw/                        原件归档，只读；体积大，可设为仅在线存储
    assets/
      2026-10-31-cmb-statement.pdf
  _archive/                    关账后冻结的快照，只读
    assets/2026-10-assets-ledger.xlsx
  assets/                      该领域的记录
    assets-ledger              Google Sheets：finance-os 五张表
  health/                      预留
  career/                      预留
```

规则：

- 第一层平铺。带 `_` 前缀的是系统文件夹，其余是领域文件夹，名称等于领域 id。领域变大时在自己内部细分，不改动第一层。
- 原件命名统一为 `YYYY-MM-DD-描述.扩展名`，描述部分用英文小写和连字符。原件只新增，不改名，不覆盖。
- 记录的格式按数据本身来定：结构固定、反复出现、需要计算的，用 Google Sheets；叙述性、结构不固定的，用 Drive 里的 `.md` 普通文件。外部来的东西保留原格式，放在 `_raw/`。

## 10. 数据模型

### 10.1 三层数据

| 层 | 位置 | 内容 | 谁来写 | 修改规则 |
|---|---|---|---|---|
| 原件 | Drive `_raw/` | 证据：对账单、导出包、报告 | 外部产生 | 永不修改 |
| 记录 | Drive `<领域>/` | 事实：结构化的条目 | 我，或 AI 辅助 | 只追加；错了追加更正 |
| 摘要 | 私有仓库 `summaries/` | 状态：现状、趋势、异常 | AI 生成 | 整体覆盖 |

AI 回答问题时按 摘要 → 记录 → 原件 的顺序往下读，只有需要核对时才打开原件。每条记录都要能追溯来源：填 `_raw/` 中的文件名，或填"手动"。来源写在哪一列由领域契约规定；新领域建议单设"来源"列，资产领域写在已有的 `NOTES` 列（见第 11 节）。

### 10.2 数据形态

每张表在契约中声明自己的形态。形态决定了这张表怎么修改、怎么校验：

| 形态 | 含义 | 资产领域中的例子 | 修改规则 |
|---|---|---|---|
| 规则 `rule` | 计划和策略 | `01 Rules` | 可以修改，变更记入日志 |
| 快照 `snapshot` | 某一时点的状态 | `02 Balance Sheet` | 当前值可更新；时点状态靠月度关账冻结到 `_archive/` |
| 事件 `event` | 发生过的一件事 | `04 Investment Flow` | 只追加，错了追加更正行 |
| 周期 `period` | 一个周期的汇总与关账 | `03 Monthly History` | 关账后该行冻结 |
| 视图 `view` | 由其他表计算得出 | `00 Dashboard` | 只读，可重建 |

预留给后续领域的形态：时序 `series`（如 Apple Watch）、文档 `document`（如体检报告）。

### 10.3 更正规则

事件类记录永远不改。发现错误时，追加一行更正记录，写明被更正的行、新的值、原因和日期；更正信息写在哪一列由领域契约规定。计划与事实分开记录，两者的偏差只报告，不回填。

### 10.3.1 月度关账

关账是周期形态的落点，按以下顺序进行：

1. 整理 `_inbox/`（见 10.5）。
2. 校验记录，填写 `03 Monthly History` 当月行，`CLOSE STATUS` 置为已关账。
3. 将账本导出为 xlsx，存入 `_archive/<领域>/YYYY-MM-<文件名>.xlsx`，作为冻结快照。
4. 生成 `periods/<领域>/YYYY-MM.md`，状态为 `closed`。
5. 重新生成该领域摘要和 `overview.md`，提交到私有仓库。

### 10.4 粒度

每个领域在自己的契约中决定记录要提取到多细。原件永久保留，所以记录可以先粗后细，以后需要时再从原件重新提取。

### 10.5 数据流

```text
产生 → _inbox/ → 整理：识别领域、改名、移入 _raw/<领域>/
     → 提取到 records，填写来源 → 校验
     → AI 生成摘要，提交到私有仓库
     → 决策会话 → 日志 → 到期复盘 → 提炼原则
```

整理（从 `_inbox` 到生成摘要）绑定在每月关账时进行。数据少时，也可以随时手动触发。`_inbox` 里还留着文件，就表示还有待处理的内容；AI 在整理开始时先报告收件箱里的文件数和各自所属的领域。

## 11. 资产领域（第一个模块）

由 finance-os（`personal-finance-os` v0.7）改造而来：

- `references/` 下的 16 份方法文档和五张表的账本结构原样保留，内容不改，只调整路径和入口。表头在第 4 行，CNY / USD / HKD 不合并计算。账本不加列。
- 来源与更正：来源写在 `NOTES` 列，格式为 `来源：<_raw 文件名>` 或 `来源：手动`。`04 Investment Flow` 的更正是追加一行冲销行（金额取反），`NOTES` 写 `更正：第 N 行，原因`，再追加一行正确的记录。这两条约定写进 `contract.md`。
- 原 `SKILL.md` 的路由和 17 条操作规则迁入 `domains/assets/domain.md`。通用的分诊档位以 `core/triage.md` 为准；`references/reasoning-protocol.md` 保留，只负责资产领域的取数与校验失败处理，`domain.md` 中写明这一分工。
- 原 `philosophy-constitution.md` 中的通用价值观，复制到私有仓库的 `principles/constitution.md`，标注为"借用基线"。资产领域特有的部分，复制到 `principles/domains/assets.md`。Skill 中保留原文件，作为方法参考。
- 脚本：`validate_ledger.py`、`validate_template.py`、`validate_fixture.py` 迁入 `scripts/assets/`，行为不变，只改路径。`privacy_scan.py` 提升为 Skill 级脚本。`validate_skill.py` 中的结构检查并入 `check_skill.py`，资产领域特有的关键词检查迁为 `scripts/assets/validate_references.py`。
- 其他文件：`assets/finance-os-template.xlsx` 改名为 `domains/assets/ledger-template.xlsx`；`examples/` 下三个文件迁入 `tests/assets/`；原 `agents/openai.yaml` 并入新的 `agents/openai.yaml`；`README.md`、`CHANGELOG.md`、`LICENSE` 不迁入，Skill 仓库重写自己的；源目录根下重复的 `assets_*.xlsx`、`references_*.md` 丢弃。
- `contract.md` 文件头含 `version: 1`，正文用 10.2 的形态词汇描述五张表。

## 12. 校验

- `check_skill.py`：检查 Skill 内的相对链接全部可达；每个 `domains/<id>/` 都包含 `domain.md` 和 `contract.md`；`templates/` 下的模板齐全。
- `check_life.py <私有仓库路径>`：检查 `manifest.yaml` 的结构；每个 `active` 领域都有对应的原则文件和摘要文件，且 `contract_version` 与 Skill 中契约的 `version` 一致；所有日志和原则文件的文件头字段齐全、取值合法；文件名符合 `YYYY-MM-DD-英文描述.md`；`review` 指向的决策确实存在。
- `privacy_scan.py`：Skill 仓库中不得出现真实金额、账号、私有链接或私有仓库的内容。
- 资产账本校验沿用 finance-os 的脚本。账本可从 Drive 导出 xlsx 后在本地运行；网页版 ChatGPT 中由 AI 按 `contract.md` 的规则人工核对。

## 13. 留给实施者决定的部分

- 各模板的具体措辞。
- `check_life.py` 报告的输出格式。
- `agents/openai.yaml` 的具体文案。
- 私有仓库 `README.md` 的写法。

## 14. 待实测后定的部分

- GitHub 连接器和 Drive 连接器在网页版 ChatGPT 中能否写入。能写入时由 AI 直接写；不能写入时，AI 输出完整的文件内容或可粘贴的行，由我提交。两种情况都不影响本设计的结构。
