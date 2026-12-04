#!/usr/bin/env python3
"""资产领域引用与关键词静态校验。

承接原 validate_skill.py 中资产特有的检查：
- REQUIRED_* 关键词（按迁入位置改查 domain.md / contract.md / references）
- references/ 引用齐全（从 domain.md 抽取链接，与实际文件集合比对）
- 哲学文件原则卡片检查

链接可达性与结构检查已由 check_skill.py 覆盖，此处不重复。
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "domains" / "assets"
DOMAIN_MD = ASSETS / "domain.md"
CONTRACT_MD = ASSETS / "contract.md"
REFERENCES_DIR = ASSETS / "references"

# 原 SKILL.md 使命与路由规则关键词，内容迁入 domain.md（已译为中文）
REQUIRED_DOMAIN_TERMS: tuple[str, ...] = (
    "工资主导的资本积累",  # wage-led capital accumulation
    "人力资本",  # human capital
    "金融资本",  # financial-capital
    "路由控制最少要读的文档",  # domain routes above control the minimum reference set
    "最多读一次",  # at most once per task
)

# 原 SKILL.md + ledger-and-net-worth.md 的 v0.8 契约术语，契约迁入 contract.md
REQUIRED_CONTRACT_TERMS: tuple[str, ...] = (
    "three-sheet",
    "native-currency",
    "04 Investment Flow",
    "monthly passive",
)

# references 各文件护栏术语（原文未改，保持英文）
REQUIRED_GUARDRAILS: dict[str, tuple[str, ...]] = {
    "references/reasoning-protocol.md": (
        "Acquisition and validation failure",
        "affected sheet, row, or reconciliation",
    ),
    "references/active-investment-workflow.md": (
        "not authorization to buy or add",
        "traceable source and as-of date",
    ),
    "references/capital-accumulation.md": (
        "sustainable monthly surplus",
        "without imposing a universal observation window",
    ),
    "references/ledger-and-net-worth.md": (
        "monthly cash-flow contract is CNY-based",
        "obligation currency",
    ),
}

PHILOSOPHY_FILES: tuple[str, ...] = (
    "references/philosophy-constitution.md",
    "references/bogle-core-philosophy.md",
    "references/buffett-munger-principles.md",
)

EXPECTED_PRINCIPLE_IDS: tuple[str, ...] = (
    *(f"FC-{i:02d}" for i in range(1, 12)),
    *(f"BG-{i:02d}" for i in range(1, 11)),
    *(f"BM-{i:02d}" for i in range(1, 11)),
)

REFERENCE_LINK_RE = re.compile(r"references/([a-z0-9-]+\.md)")


def check_required_terms() -> list[str]:
    """检查 REQUIRED_* 关键词是否按迁入位置出现在对应文件中。"""
    issues: list[str] = []
    domain_text = DOMAIN_MD.read_text(encoding="utf-8")
    contract_text = CONTRACT_MD.read_text(encoding="utf-8")
    ledger_text = (REFERENCES_DIR / "ledger-and-net-worth.md").read_text(encoding="utf-8")

    for term in REQUIRED_DOMAIN_TERMS:
        if term not in domain_text:
            issues.append(f"domains/assets/domain.md: 缺少关键词 {term}")

    combined_contract = contract_text + "\n" + ledger_text
    for term in REQUIRED_CONTRACT_TERMS:
        if term.lower() not in combined_contract.lower():
            issues.append(f"domains/assets/contract.md: 缺少 v0.8 契约术语 {term}")

    for rel_path, terms in REQUIRED_GUARDRAILS.items():
        text = (ASSETS / rel_path).read_text(encoding="utf-8").lower()
        for term in terms:
            if term.lower() not in text:
                issues.append(f"domains/assets/{rel_path}: 缺少护栏术语 {term}")

    return issues


def check_references_completeness() -> list[str]:
    """从 domain.md 抽取 references/*.md 链接，与实际文件集合比对，报告缺漏与多余。"""
    issues: list[str] = []
    domain_text = DOMAIN_MD.read_text(encoding="utf-8")
    linked = set(REFERENCE_LINK_RE.findall(domain_text))
    actual = {path.name for path in REFERENCES_DIR.glob("*.md")}

    for name in sorted(actual - linked):
        issues.append(f"domains/assets/references/{name}: 未被 domain.md 直接引用")
    for name in sorted(linked - actual):
        issues.append(f"domains/assets/domain.md: 引用了不存在的 references/{name}")
    return issues


def check_philosophy_files() -> list[str]:
    """检查三份哲学文件存在且原则卡片 FC/BG/BM 齐全。"""
    issues: list[str] = []
    texts: list[str] = []
    for rel_path in PHILOSOPHY_FILES:
        path = ASSETS / rel_path
        if not path.is_file():
            issues.append(f"domains/assets/{rel_path}: 哲学文件不存在")
        else:
            texts.append(path.read_text(encoding="utf-8"))
    if not texts:
        return issues
    combined = "\n".join(texts)
    for pid in EXPECTED_PRINCIPLE_IDS:
        if combined.count(f"`{pid}`") < 1:
            issues.append(f"domains/assets/references: 缺少原则卡片 {pid}")
    return issues


def main(argv: list[str] | None = None) -> int:
    issues = check_required_terms() + check_references_completeness() + check_philosophy_files()
    for line in issues:
        print(line)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
