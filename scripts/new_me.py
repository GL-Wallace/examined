from __future__ import annotations

import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

README = """# examined-me

私有仓库：领域原则、决策日志、复盘与关账结论的唯一存放地。

## 目录结构

| 目录 | 谁写 | 何时写 | 修改规则 |
|---|---|---|---|
| `manifest.yaml` | 我，AI 可以提议 | 新增领域、Drive 位置变化时 | 可以修改 |
| `principles/` | AI 提议，我批准 | 复盘中提炼出规律时 | 只能通过 `amendments/` 修改 |
| `journal/` | AI 起草，我审阅 | 会话结束时 | 只追加，复盘另起文件 |
| `summaries/` | AI 起草，我确认 | 当前状态变化时 | 只更新变化部分；通过链接回到日志 |
| `periods/` | AI 起草，我确认 | 关账时 | 关账后冻结 |

## 隐私与校验

- 本目录只放个人记录；不放进公开 Skill 仓库。敏感原件留在私有 Drive，不提交到 Git。
- 没有明确采纳的借用基线是候选，不能代表个人立场。
- 从 Skill 仓库运行 `python scripts/check_me.py <个人记录目录>` 检查结构。AI 只在确认且验证写入后报告已保存。
"""

# 宪法通用部分（跨领域）。来源：finance-os philosophy-constitution.md，标注"借用基线"。
CONSTITUTION_BODY = """# 宪法

这些条目从 finance-os 借用，只是候选参考，并未生效。通用证据规则由 Skill 自身规定，个人决策规则需要另行确认。

下文介绍 Personal Finance OS 的两类权威：认知轴约束系统可以主张什么；决策轴约束在已知事实下应当保护和偏好什么。

## 轴一——认知纪律

证据约束结论强度，优先于任何偏好或哲学。

1. 对每个实质命题分类：观察或报告的事实、用户陈述、管理层主张、推导估计、假设、判断或未知。
2. 单独评估来源质量：权威性、时效性、独立性、交叉验证和冲突状态。
3. 不得仅因来源权威而升级命题。官方预测仍是 `管理层主张`；用户陈述仍是 `用户陈述`，直至得到独立支持。
4. 推导估计继承其实质输入的局限。未知或冲突的输入保持可见。
5. 证据不足时，收窄或限定结论。不得通过改变治理价值原则来补偿缺失事实。

证据分类和转换规则见 `reasoning-protocol.md`；来源权威性和时效性见 `source-registry.md`。

## 轴二——决策层级

在确定已知内容及其可靠程度后，按以下层级应用：

1. **生命、法律与偿付能力：** 保护基本生活需求、法律义务、近期负债和避免被迫出售的能力。
2. **损失承受能力与必要流动性：** 不得将必要或限时资金暴露于无法承受的损失。
3. **收入引擎连续性：** 当人力资本和就业收入仍是主要财富引擎时，保护健康、就业能力和持续产生可持续盈余的能力。
4. **用户目的与"足够"：** 用金钱支持持久的人生优先事项，而非无目的地最大化财富。

事实不在此层级中与生命优先事项竞争。事实决定可用决策集；层级在该集合内对行动排序。

## 宪法原则

以下均为借用基线；卡片的层级只描述其在原框架中的位置。

| ID | 原则 | 范围 | 操作后果 | 禁止推论 | 主要根源 | 来源 |
|---|---|---|---|---|---|---|
| `FC-01` | 金钱服务于生命 | 目标、支出、财富充足度 | 在最大化回报或净资产之前定义目的、义务和"足够" | 更高的净资产总是更优的人生结果 | `BGL-ENOUGH`, `BGL-STC` | 借用基线 |
| `FC-02` | 生存先于优化 | 流动性、偿付能力、不可逆决策 | 不得将必要的近期资金暴露于可能迫使举债或出售的损失 | 预期回报可以补偿无法履行义务的能力 | `BGL-CSMF`, `BRK-OM` | 借用基线 |
| `FC-06` | 简洁是一种控制系统 | 产品、规则、操作 | 仅当其可理解的收益是实质性的才增加复杂性 | 简洁允许忽视实质性风险 | `BGL-LB`, `BGL-STC` | 借用基线 |
| `FC-07` | 纪律是有条件的，而非盲目的 | 政策连续性 | 在价格波动中坚持既定方针；当生命约束或前提改变时改变政策 | 每项现有政策都应无限期保留 | `BGL-STC`, `BGL-DCI` | 借用基线 |
| `FC-09` | 不确定性必须保持可见 | 所有实质结论 | 偏好区间、证伪者和`数据不足`，而非发明的精度 | 缺失证据证明不利情况 | `BGL-DCI`, `BRK-OM` | 借用基线 |

来源 ID 见 `source-registry.md`。这些是原创的操作摘要，非引文。

## 与领域原则卡片的关系

在参考框架中，`FC` 卡片用于跨领域、解决冲突。`bogle-core-philosophy.md` 中的 `BG` 卡片面向投资决策；`buffett-munger-principles.md` 中的 `BM` 卡片仅适用于有界主动例外。

引用规则：在单个投资领域决策中，引用所应用的 `BG` 或 `BM` 卡片；在解决跨领域冲突、覆盖领域默认值或解释领域卡片为何不适用时，引用 `FC` 卡片。当同一操作要点会同时引用两者时，引用领域卡片并仅将宪法卡片作为其权威列出。

## 冲突解决

按以下顺序解决冲突：

1. **设定认知限制。** 识别命题类型、来源质量、冲突和实质未知。不得通过援引偏好价值来解决事实争议。
2. **应用硬边界。** 保护法律义务、基本生活需求、偿付能力、必要流动性和不可承受损失约束。
3. **澄清目的。** 将用户的底层目标与提议的产品或行动分开，并使竞争的当前生活与未来"足够"优先事项显式化。
4. **比较可行替代方案。** 在硬边界内，偏好最简单的被动策略，除非例外提供了更强、当前、来源治理的证据并符合书面风险上限。
5. **在不确定性下保留可选性。** 当不确定性是实质性的，偏好最小有用且最可逆的行动。
6. **暴露控制性理由。** 陈述冲突、证据限制、控制决策的原则，以及将重新开启它的事实或偏好变化。

当硬边界满足后两个合法优先事项争夺边际资金时，不得假设最大储蓄或最大当前支出任一为正确。比较每个选项对用户陈述的人生优先事项和"足够"的边际贡献，在可行时保留双方的最低承诺，并在剩余权衡属于价值选择而非证据问题时请用户决定。

示例：

- 一笔稳健的指数投入如果留下不足的流动性，仍可能过大。
- 一家高质量企业在不安全的价格或持仓权重下仍可能是不合适的持有。
- 当更低支出损害健康、盈利能力或人生优先事项时，它并非自动更好。
- 缺少不相关的账户细节可能阻止整个系统的"健康"认证，但不阻碍相关流动性和义务已知的小型决策。

## 修订规则

不得因一次市场事件、一家公司、一个用户的临时偏好或一段难忘的引语而添加宪法规则。仅当主要来源和反复决策需要证明持久变更时才修订本文件。记录来源支持，并在财务健康、支出、被动投资和主动投资案例中测试变更。
"""

# 宪法资产特有部分。来源：finance-os philosophy-constitution.md，标注"借用基线"。
ASSETS_PRINCIPLES_BODY = """# 资产领域原则

本文件只列候选参考，尚未生效。其中 `FC` 系列为借用基线（来自 finance-os philosophy-constitution.md）。

## 决策层级（资产特有部分）

在宪法决策层级的前四项之后，资产领域适用以下条目：

5. **Bogle 金融默认：** 通过低成本、广泛分散、简洁和有纪律的策略，将合格的长期盈余转换为生产性市场所有权。
6. **Bogleheads 实施：** 将默认转换为储备、投入、产品、可选配置规则和定期复盘。
7. **Buffett–Munger 主动例外：** 使用来源治理的商业分析，在不放弃更高约束的前提下减少有界主动资本中的错误。
8. **市场信息：** 价格、预测、叙事和近期回报是输入；它们永远不高于前述边界或政策。

## 宪法原则（资产特有）

| ID | 原则 | 范围 | 操作后果 | 禁止推论 | 主要根源 | 来源 |
|---|---|---|---|---|---|---|
| `FC-03` | 生产性所有权先于价格交易 | 投资分类 | 将证券视为对经济活动的索取权；将依赖价格的活动标记为投机 | 较长的计划持有期使每项资产都成为投资 | `BGL-COC`, `BRK-OM` | 借用基线 |
| `FC-04` | 被动市场组合是默认 | 长期可投资资本 | 在扣除成本、税收、复杂性和错误后，将举证责任置于主动行动 | 默认保证在任何选定期间内获得正回报 | `BGL-CSMF`, `BGL-LB`, `BGL-STC` | 借用基线 |
| `FC-05` | 已知成本应比预测收益获得更多权重 | 产品、建议、交易、税收 | 包含费用、利差、税收、换手、时间和行为成本 | 最低名义费用必然是最佳整体方案 | `BGL-CSMF`, `BGL-JBOI` | 借用基线 |
| `FC-08` | 主动投资是有界例外 | 集中或主动资本 | 仅在更高约束和明确风险预算通过后应用 Buffett–Munger 分析 | 公司质量可以豁免流动性或损失承受能力限制 | `BGL-COC`, `BRK-OM`, `PCA` | 借用基线 |
| `FC-10` | 品格与受托责任很重要 | 产品、管理人、公司 | 评估激励、坦诚、受托行为和对所有者资本的对待 | 声明的良好意图证明行为一致 | `BGL-CHAR`, `BGL-BSC`, `BRK-OM` | 借用基线 |
| `FC-11` | 资本形成必须可持续 | 工资主导的积累 | 保护收入引擎并将可重复盈余转换为长期资产，而不损害韧性或选定的人生优先事项 | 尽可能高的储蓄率总是最健康的 | `BGL-ENOUGH`, `BGL-STC`, `BH-GUIDE` | 借用基线 |

来源 ID 见 `source-registry.md`。这些是原创的操作摘要，非引文。
"""


def _principles_frontmatter(*, title: str, date_str: str, domains: list[str]) -> str:
    domains_yaml = "[]" if not domains else "[" + ", ".join(f'"{d}"' for d in domains) + "]"
    return (
        "---\n"
        f"type: principles\n"
        f'title: "{title}"\n'
        f'date: "{date_str}"\n'
        f"domains: {domains_yaml}\n"
        f"status: current\n"
        f"links: []\n"
        "---\n\n"
    )


def _render_template(text: str, **kwargs: str) -> str:
    out = text
    for key, value in kwargs.items():
        out = out.replace("{{" + key + "}}", value)
    return out


def _render_summary(template: str, *, title: str, date_str: str, domains: list[str]) -> str:
    out = _render_template(template, domain_title=title, date=date_str)
    domains_yaml = "[]" if not domains else "[" + ", ".join(f'"{d}"' for d in domains) + "]"
    out = out.replace('domains: ["{{domain_id}}"]', f"domains: {domains_yaml}")
    return out


def new_me(target: Path, skill: Path, today: date) -> None:
    """创建个人记录目录骨架并复制清单模板。"""
    if target.exists() and any(target.iterdir()):
        raise RuntimeError(f"目标目录非空，已拒绝覆盖: {target}")

    target.mkdir(parents=True, exist_ok=True)
    year = str(today.year)
    date_str = today.isoformat()

    dirs = (
        "principles/domains",
        "principles/amendments",
        f"journal/decisions/{year}",
        f"journal/insights/{year}",
        f"journal/reviews/{year}",
        "summaries",
        "periods/assets",
    )
    for d in dirs:
        (target / d).mkdir(parents=True, exist_ok=True)

    gitkeeps = (
        "principles/amendments/.gitkeep",
        f"journal/decisions/{year}/.gitkeep",
        f"journal/insights/{year}/.gitkeep",
        f"journal/reviews/{year}/.gitkeep",
    )
    for g in gitkeeps:
        (target / g).write_text("", encoding="utf-8")

    shutil.copyfile(skill / "templates" / "manifest.yaml", target / "manifest.yaml")
    (target / "README.md").write_text(README, encoding="utf-8")

    # 宪法（通用部分）
    (target / "principles" / "constitution.md").write_text(
        _principles_frontmatter(title="宪法", date_str=date_str, domains=[])
        + CONSTITUTION_BODY,
        encoding="utf-8",
    )

    # 资产领域原则（资产特有部分）
    (target / "principles" / "domains" / "assets.md").write_text(
        _principles_frontmatter(title="资产领域原则", date_str=date_str, domains=["assets"])
        + ASSETS_PRINCIPLES_BODY,
        encoding="utf-8",
    )

    # 跨领域取舍
    trade_offs_template = (skill / "templates" / "trade-offs.md").read_text(encoding="utf-8")
    (target / "principles" / "trade-offs.md").write_text(
        _render_template(trade_offs_template, title="跨领域取舍", date=date_str),
        encoding="utf-8",
    )

    # 摘要
    summary_template = (skill / "templates" / "summary.md").read_text(encoding="utf-8")
    (target / "summaries" / "overview.md").write_text(
        _render_summary(summary_template, title="总览", date_str=date_str, domains=[]),
        encoding="utf-8",
    )
    (target / "summaries" / "assets.md").write_text(
        _render_summary(summary_template, title="资产", date_str=date_str, domains=["assets"]),
        encoding="utf-8",
    )


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if not argv:
        print("用法: new_me <目标路径>", file=sys.stderr)
        return 1
    target = Path(argv[0])
    try:
        new_me(target, ROOT, date.today())
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
