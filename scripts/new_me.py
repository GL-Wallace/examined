from __future__ import annotations

import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

README = """# examined-me

Private repository: the sole home for domain principles, decision journals, reviews, and period-close conclusions.

## Directory Structure

| Directory | Author | When | Update Rules |
|---|---|---|---|
| `manifest.yaml` | Me; AI may propose | When adding a domain or changing Drive locations | Editable |
| `principles/` | AI proposes; I approve | When reviews reveal recurring patterns | Change only through `amendments/` |
| `journal/` | AI drafts; I review | At the end of a session | Append only; write reviews in separate files |
| `summaries/` | AI drafts; I confirm | When the current state changes | Update only changed parts; link back to the journal |
| `periods/` | AI drafts; I confirm | At period close | Frozen after closing |

## Privacy and Validation

- Keep personal records here, outside the public skill repository. Keep sensitive originals in private Drive storage and out of Git.
- Borrowed baselines remain candidates until explicitly adopted; they do not represent a personal position.
- Run `python scripts/check_me.py <personal-records-directory>` from the skill repository to validate the structure. AI reports a record as saved only after confirmation and verification of the write.
"""

# General constitution across domains, from finance-os philosophy-constitution.md; borrowed baseline.
CONSTITUTION_BODY = """# Constitution

These entries are borrowed from finance-os as candidate references and are not in force. The skill defines general evidence rules; personal decision rules require separate confirmation.

Personal Finance OS distinguishes two forms of authority: the epistemic axis limits what the system may claim; the decision axis governs what to protect and prefer given the known facts.

## Axis One: Epistemic Discipline

Evidence limits the strength of conclusions and takes precedence over preferences or philosophy.

1. Classify each material proposition as an observed or reported fact, user statement, management claim, derived estimate, assumption, judgment, or unknown.
2. Assess source quality separately: authority, recency, independence, corroboration, and conflicts.
3. Do not upgrade a proposition solely because its source is authoritative. An official forecast remains a `management claim`; a user statement remains a `user statement` until independently supported.
4. Derived estimates inherit the limitations of their material inputs. Keep unknown or conflicting inputs visible.
5. Narrow or qualify conclusions when evidence is insufficient. Do not compensate for missing facts by changing governing value principles.

See `reasoning-protocol.md` for evidence classification and transition rules, and `source-registry.md` for source authority and recency.

## Axis Two: Decision Hierarchy

After establishing what is known and how reliable it is, apply this hierarchy:

1. **Life, law, and solvency:** Protect basic living needs, legal obligations, near-term liabilities, and the ability to avoid forced sales.
2. **Loss capacity and required liquidity:** Do not expose essential or time-bound funds to unaffordable losses.
3. **Income continuity:** When human capital and employment income remain the main sources of wealth, protect health, employability, and the ability to generate sustainable surplus.
4. **User purpose and "enough":** Use money to support lasting life priorities rather than maximizing wealth without a purpose.

Facts do not compete with life priorities in this hierarchy. Facts determine the available decisions; the hierarchy ranks actions within that set.

## Constitutional Principles

All entries below are borrowed baselines; card levels describe only their place in the source framework.

| ID | Principle | Scope | Operational Consequence | Prohibited Inference | Main Roots | Source |
|---|---|---|---|---|---|---|
| `FC-01` | Money serves life | Goals, spending, wealth sufficiency | Define purpose, obligations, and "enough" before maximizing returns or net worth | Higher net worth always means a better life outcome | `BGL-ENOUGH`, `BGL-STC` | Borrowed baseline |
| `FC-02` | Survival before optimization | Liquidity, solvency, irreversible decisions | Do not expose essential near-term funds to losses that could force borrowing or sales | Expected returns compensate for inability to meet obligations | `BGL-CSMF`, `BRK-OM` | Borrowed baseline |
| `FC-06` | Simplicity is a control system | Products, rules, operations | Add complexity only when its understandable benefits are material | Simplicity permits ignoring material risks | `BGL-LB`, `BGL-STC` | Borrowed baseline |
| `FC-07` | Discipline is conditional, not blind | Policy continuity | Stay the course through price fluctuations; change policy when life constraints or premises change | Every existing policy should be retained indefinitely | `BGL-STC`, `BGL-DCI` | Borrowed baseline |
| `FC-09` | Uncertainty must remain visible | All material conclusions | Prefer ranges, falsifiers, and `insufficient data` over invented precision | Missing evidence proves an adverse condition | `BGL-DCI`, `BRK-OM` | Borrowed baseline |

See `source-registry.md` for source IDs. These are original operational summaries, not quotations.

## Relationship to Domain Principle Cards

In the reference framework, `FC` cards apply across domains and resolve conflicts. The `BG` cards in `bogle-core-philosophy.md` address investment decisions; the `BM` cards in `buffett-munger-principles.md` apply only to bounded active exceptions.

Citation rule: for a decision within the investment domain, cite the applicable `BG` or `BM` card. Cite `FC` cards when resolving conflicts across domains, overriding a domain default, or explaining why a domain card does not apply. When the same operational point would cite both, cite the domain card and list the constitutional card only as its authority.

## Conflict Resolution

Resolve conflicts in this order:

1. **Set epistemic limits.** Identify proposition types, source quality, conflicts, and material unknowns. Do not resolve factual disputes by appealing to value preferences.
2. **Apply hard boundaries.** Protect legal obligations, basic living needs, solvency, required liquidity, and limits on unaffordable losses.
3. **Clarify purpose.** Separate the user's underlying goal from the proposed product or action, and make competing priorities for current life and future "enough" explicit.
4. **Compare feasible alternatives.** Within hard boundaries, prefer the simplest passive strategy unless an exception offers stronger, current evidence governed by source rules and meets written risk limits.
5. **Preserve options under uncertainty.** When uncertainty is material, prefer the smallest useful and most reversible action.
6. **Expose the controlling reasons.** State the conflict, evidence limits, governing principles, and changes in facts or preferences that would reopen the decision.

When two legitimate priorities compete for marginal funds after hard boundaries are satisfied, do not assume either maximum saving or maximum current spending is correct. Compare each option's marginal contribution to the user's stated life priorities and "enough", preserve minimum commitments to both where feasible, and ask the user to decide when the remaining trade-off is a value choice rather than an evidence question.

Examples:

- A sound index investment may still be too large if it leaves insufficient liquidity.
- A high-quality business may still be an unsuitable holding at an unsafe price or portfolio weight.
- Lower spending is not automatically better when it harms health, earning capacity, or life priorities.
- Missing unrelated account details may prevent certifying the whole system as "healthy", but need not block a small decision whose relevant liquidity and obligations are known.

## Amendment Rules

Do not add constitutional rules because of one market event, one company, a temporary user preference, or a memorable quotation. Amend this file only when primary sources and repeated decision needs justify a lasting change. Record source support and test changes against financial health, spending, passive investment, and active investment cases.
"""

# Asset-specific constitution, from finance-os philosophy-constitution.md; borrowed baseline.
ASSETS_PRINCIPLES_BODY = """# Asset Domain Principles

This file lists candidate references only; they are not in force. The `FC` series is a borrowed baseline from finance-os philosophy-constitution.md.

## Decision Hierarchy: Asset-Specific Entries

After the first four entries in the constitutional decision hierarchy, apply these entries to the asset domain:

5. **Bogle financial default:** Convert eligible long-term surplus into productive market ownership through low costs, broad diversification, simplicity, and discipline.
6. **Bogleheads implementation:** Translate the default into reserves, contributions, products, optional allocation rules, and periodic reviews.
7. **Buffett-Munger active exception:** Use business analysis governed by source rules to reduce mistakes within bounded active capital without abandoning higher constraints.
8. **Market information:** Prices, forecasts, narratives, and recent returns are inputs; they never outrank the preceding boundaries or policies.

## Constitutional Principles: Asset-Specific Entries

| ID | Principle | Scope | Operational Consequence | Prohibited Inference | Main Roots | Source |
|---|---|---|---|---|---|---|
| `FC-03` | Productive ownership before price trading | Investment classification | Treat securities as claims on economic activity; label price-dependent activity as speculation | A longer planned holding period makes every asset an investment | `BGL-COC`, `BRK-OM` | Borrowed baseline |
| `FC-04` | The passive market portfolio is the default | Long-term investable capital | Put the burden of proof on active action after costs, taxes, complexity, and mistakes | The default guarantees positive returns over any chosen period | `BGL-CSMF`, `BGL-LB`, `BGL-STC` | Borrowed baseline |
| `FC-05` | Known costs deserve more weight than forecast returns | Products, advice, trading, taxes | Include fees, spreads, taxes, turnover, time, and behavioral costs | The lowest nominal fee is necessarily the best overall choice | `BGL-CSMF`, `BGL-JBOI` | Borrowed baseline |
| `FC-08` | Active investing is a bounded exception | Concentrated or active capital | Apply Buffett-Munger analysis only after higher constraints and an explicit risk budget pass | Company quality exempts a holding from liquidity or loss-capacity limits | `BGL-COC`, `BRK-OM`, `PCA` | Borrowed baseline |
| `FC-10` | Character and fiduciary duty matter | Products, managers, companies | Assess incentives, candor, fiduciary conduct, and treatment of owners' capital | Stated good intentions prove consistent behavior | `BGL-CHAR`, `BGL-BSC`, `BRK-OM` | Borrowed baseline |
| `FC-11` | Capital formation must be sustainable | Wage-led accumulation | Protect the income engine and convert repeatable surplus into long-term assets without harming resilience or chosen life priorities | The highest possible savings rate is always the healthiest | `BGL-ENOUGH`, `BGL-STC`, `BH-GUIDE` | Borrowed baseline |

See `source-registry.md` for source IDs. These are original operational summaries, not quotations.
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
    """Create the personal record directory scaffold and copy the manifest template."""
    if target.exists() and any(target.iterdir()):
        raise RuntimeError(f"Target directory is not empty; refusing to overwrite: {target}")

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

    # Constitution: general principles.
    (target / "principles" / "constitution.md").write_text(
        _principles_frontmatter(title="Constitution", date_str=date_str, domains=[])
        + CONSTITUTION_BODY,
        encoding="utf-8",
    )

    # Asset domain principles: asset-specific entries.
    (target / "principles" / "domains" / "assets.md").write_text(
        _principles_frontmatter(title="Asset Domain Principles", date_str=date_str, domains=["assets"])
        + ASSETS_PRINCIPLES_BODY,
        encoding="utf-8",
    )

    # Trade-offs across domains.
    trade_offs_template = (skill / "templates" / "trade-offs.md").read_text(encoding="utf-8")
    (target / "principles" / "trade-offs.md").write_text(
        _render_template(trade_offs_template, title="Trade-offs Across Domains", date=date_str),
        encoding="utf-8",
    )

    # Summaries.
    summary_template = (skill / "templates" / "summary.md").read_text(encoding="utf-8")
    (target / "summaries" / "overview.md").write_text(
        _render_summary(summary_template, title="Overview", date_str=date_str, domains=[]),
        encoding="utf-8",
    )
    (target / "summaries" / "assets.md").write_text(
        _render_summary(summary_template, title="Assets", date_str=date_str, domains=["assets"]),
        encoding="utf-8",
    )


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if not argv:
        print("Usage: new_me <target-path>", file=sys.stderr)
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
