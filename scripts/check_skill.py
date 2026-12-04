from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

# Paths relative to templates/.
REQUIRED_TEMPLATES: tuple[str, ...] = (
    "manifest.yaml",
    "decision.md",
    "insight.md",
    "review.md",
    "principles.md",
    "amendment.md",
    "summary.md",
    "period.md",
    "domain/domain.md",
    "domain/contract.md",
)

# Core files that the SKILL.md body must link to.
REQUIRED_CORE_FILES: tuple[str, ...] = (
    "triage.md",
    "ai-roles.md",
    "data-model.md",
    "decision-flow.md",
    "principle-lifecycle.md",
    "domain-contract.md",
)

# Top-level directories excluded from link checks.
SKIP_DIRS = {"me", "docs", ".git", ".superpowers"}

LINK_RE = re.compile(r"\]\(([^)#\s]+)")


def read_frontmatter(path: Path) -> dict:
    """Parse YAML between the opening --- delimiters.

    Raise ValueError for missing delimiters or a non-mapping header, and
    yaml.YAMLError for invalid YAML syntax.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing frontmatter")
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            meta = yaml.safe_load("\n".join(lines[1:i]))
            if not isinstance(meta, dict):
                raise ValueError("frontmatter is not a key-value mapping")
            return meta
    raise ValueError("frontmatter is missing the closing ---")


def check_links(root: Path) -> list[str]:
    """Check that relative Markdown links point to existing files."""
    problems = []
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if rel.parts[0] in SKIP_DIRS:
            continue
        text = path.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if "://" in target:
                continue
            if not (path.parent / target).exists():
                problems.append(f"{rel.as_posix()}: broken link {target}")
    return problems


def check_domains(root: Path) -> list[str]:
    """Check that each domain directory has domain.md and contract.md."""
    problems = []
    domains = root / "domains"
    if not domains.is_dir():
        return problems
    for d in sorted(p for p in domains.iterdir() if p.is_dir()):
        for name in ("domain.md", "contract.md"):
            if not (d / name).is_file():
                problems.append(f"domains/{d.name}: missing {name}")
    return problems


def check_templates(root: Path) -> list[str]:
    """Check that every template in REQUIRED_TEMPLATES exists."""
    return [
        f"templates/{name}: missing template"
        for name in REQUIRED_TEMPLATES
        if not (root / "templates" / name).is_file()
    ]


def check_entry(root: Path) -> list[str]:
    """Validate the SKILL.md frontmatter and body links.

    - name == "examined"
    - description starts with "Use when"
    - the body links to all six required core/ files
    """
    problems: list[str] = []
    skill = root / "SKILL.md"
    if not skill.is_file():
        return ["SKILL.md: missing file"]
    try:
        meta = read_frontmatter(skill)
    except (ValueError, yaml.YAMLError) as e:
        return [f"SKILL.md: frontmatter error {e}"]
    if meta.get("name") != "examined":
        problems.append("SKILL.md: name is not examined")
    desc = meta.get("description", "")
    if not isinstance(desc, str) or not desc.startswith("Use when"):
        problems.append("SKILL.md: description does not start with 'Use when'")

    # Check only the body, excluding frontmatter.
    lines = skill.read_text(encoding="utf-8").splitlines()
    end = 0
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            end = i + 1
            break
    body = "\n".join(lines[end:])
    targets = LINK_RE.findall(body)
    for name in REQUIRED_CORE_FILES:
        if not any(t.endswith(f"core/{name}") for t in targets):
            problems.append(f"SKILL.md: missing link to core/{name}")
    return problems


def main(argv: list[str] | None = None) -> int:
    problems = (
        check_links(ROOT)
        + check_domains(ROOT)
        + check_templates(ROOT)
        + check_entry(ROOT)
    )
    for line in problems:
        print(line)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
