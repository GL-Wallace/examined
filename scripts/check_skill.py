from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

# 相对 templates/ 的路径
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

# SKILL.md 正文必须链接的 core/ 文件
REQUIRED_CORE_FILES: tuple[str, ...] = (
    "triage.md",
    "ai-roles.md",
    "data-model.md",
    "decision-flow.md",
    "principle-lifecycle.md",
    "domain-contract.md",
)

# 不参与链接检查的顶层目录
SKIP_DIRS = {"me", "docs", ".git", ".superpowers"}

LINK_RE = re.compile(r"\]\(([^)#\s]+)")


def read_frontmatter(path: Path) -> dict:
    """解析文件开头 --- 与 --- 之间的 YAML。无文件头、缺结尾或不是映射时抛 ValueError；YAML 语法错误抛 yaml.YAMLError。"""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("缺少文件头")
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            meta = yaml.safe_load("\n".join(lines[1:i]))
            if not isinstance(meta, dict):
                raise ValueError("文件头不是键值映射")
            return meta
    raise ValueError("文件头缺少结尾 ---")


def check_links(root: Path) -> list[str]:
    """检查 Markdown 相对链接是否指向存在的文件。"""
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
                problems.append(f"{rel.as_posix()}: 链接不可达 {target}")
    return problems


def check_domains(root: Path) -> list[str]:
    """检查每个领域目录都有 domain.md 与 contract.md。"""
    problems = []
    domains = root / "domains"
    if not domains.is_dir():
        return problems
    for d in sorted(p for p in domains.iterdir() if p.is_dir()):
        for name in ("domain.md", "contract.md"):
            if not (d / name).is_file():
                problems.append(f"domains/{d.name}: 缺少 {name}")
    return problems


def check_templates(root: Path) -> list[str]:
    """检查 REQUIRED_TEMPLATES 中的模板都存在。"""
    return [
        f"templates/{name}: 缺少模板"
        for name in REQUIRED_TEMPLATES
        if not (root / "templates" / name).is_file()
    ]


def check_entry(root: Path) -> list[str]:
    """校验 SKILL.md 文件头与正文链接。

    - name == "examined"
    - description 以 "Use when" 开头
    - 正文链接 core/ 下六份文件全部出现
    """
    problems: list[str] = []
    skill = root / "SKILL.md"
    if not skill.is_file():
        return ["SKILL.md: 缺少文件"]
    try:
        meta = read_frontmatter(skill)
    except (ValueError, yaml.YAMLError) as e:
        return [f"SKILL.md: 文件头错误 {e}"]
    if meta.get("name") != "examined":
        problems.append("SKILL.md: name 不是 examined")
    desc = meta.get("description", "")
    if not isinstance(desc, str) or not desc.startswith("Use when"):
        problems.append("SKILL.md: description 不以 'Use when' 开头")

    # 只检查正文（去掉文件头）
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
            problems.append(f"SKILL.md: 缺少指向 core/{name} 的链接")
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
