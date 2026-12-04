#!/usr/bin/env python3
"""Static assets-domain reference and keyword validation.

Retains the assets-specific checks from the former validate_skill.py:
- REQUIRED_* terms in their migrated domain.md / contract.md / references locations
- Complete references/ links from domain.md, compared with the actual file set
- Principle cards in the philosophy files

check_skill.py already covers link reachability and structure.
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

# Mission and routing terms migrated from the former SKILL.md to domain.md.
REQUIRED_DOMAIN_TERMS: tuple[str, ...] = (
    "wage-led capital accumulation",
    "human capital",
    "financial capital",
    "domain routes control the minimum reference set",
    "at most once per task",
)

# v0.8 contract terms from SKILL.md and ledger-and-net-worth.md, now in contract.md.
REQUIRED_CONTRACT_TERMS: tuple[str, ...] = (
    "three-sheet",
    "native-currency",
    "04 Investment Flow",
    "monthly passive",
)

# Guardrail terms in the reference files.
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
    """Check REQUIRED_* terms in their corresponding migrated locations."""
    issues: list[str] = []
    domain_text = DOMAIN_MD.read_text(encoding="utf-8")
    contract_text = CONTRACT_MD.read_text(encoding="utf-8")
    ledger_text = (REFERENCES_DIR / "ledger-and-net-worth.md").read_text(encoding="utf-8")

    for term in REQUIRED_DOMAIN_TERMS:
        if term not in domain_text:
            issues.append(f"domains/assets/domain.md: missing required term {term}")

    combined_contract = contract_text + "\n" + ledger_text
    for term in REQUIRED_CONTRACT_TERMS:
        if term.lower() not in combined_contract.lower():
            issues.append(f"domains/assets/contract.md: missing v0.8 contract term {term}")

    for rel_path, terms in REQUIRED_GUARDRAILS.items():
        text = (ASSETS / rel_path).read_text(encoding="utf-8").lower()
        for term in terms:
            if term.lower() not in text:
                issues.append(f"domains/assets/{rel_path}: missing guardrail term {term}")

    return issues


def check_references_completeness() -> list[str]:
    """Compare domain.md reference links with files and report missing or extra links."""
    issues: list[str] = []
    domain_text = DOMAIN_MD.read_text(encoding="utf-8")
    linked = set(REFERENCE_LINK_RE.findall(domain_text))
    actual = {path.name for path in REFERENCES_DIR.glob("*.md")}

    for name in sorted(actual - linked):
        issues.append(f"domains/assets/references/{name}: not directly linked from domain.md")
    for name in sorted(linked - actual):
        issues.append(f"domains/assets/domain.md: links to nonexistent references/{name}")
    return issues


def check_philosophy_files() -> list[str]:
    """Check that all three philosophy files and FC/BG/BM principle cards exist."""
    issues: list[str] = []
    texts: list[str] = []
    for rel_path in PHILOSOPHY_FILES:
        path = ASSETS / rel_path
        if not path.is_file():
            issues.append(f"domains/assets/{rel_path}: philosophy file does not exist")
        else:
            texts.append(path.read_text(encoding="utf-8"))
    if not texts:
        return issues
    combined = "\n".join(texts)
    for pid in EXPECTED_PRINCIPLE_IDS:
        if combined.count(f"`{pid}`") < 1:
            issues.append(f"domains/assets/references: missing principle card {pid}")
    return issues


def main(argv: list[str] | None = None) -> int:
    issues = check_required_terms() + check_references_completeness() + check_philosophy_files()
    for line in issues:
        print(line)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
