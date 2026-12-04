from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from typing import Any

import yaml

from check_skill import read_frontmatter

ROOT = Path(__file__).resolve().parents[1]

STATUS_BY_TYPE: dict[str, set[str]] = {
    "decision": {"open", "reviewed"},
    "insight": {"final"},
    "review": {"final"},
    "principles": {"current"},
    "amendment": {"proposed", "approved", "rejected"},
    "summary": {"current"},
    "period": {"closed"},
}

REQUIRED_FIELDS: tuple[str, ...] = ("type", "title", "date", "domains", "status", "links")

EXTRA_REQUIRED: dict[str, tuple[str, ...]] = {
    "decision": ("review_on",),
    "review": ("reviews",),
}

DOMAIN_STATUSES = {"active", "planned"}
INSIGHT_STATES = {"open", "reflection", "confirmed_change"}

ACTIVE_DOMAIN_KEYS = ("contract_version", "drive", "records")

# 文件名正则（检查项 4）
JOURNAL_FILENAME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.md$")
PERIOD_FILENAME_RE = re.compile(r"^\d{4}-\d{2}\.md$")

# 检查项 3 扫描的顶层目录
SCAN_DIRS = ("principles", "journal", "summaries", "periods")


def _load_manifest(life: Path) -> dict[str, Any] | None:
    """读取并解析 manifest.yaml；缺失或非映射时返回 None。"""
    path = life / "manifest.yaml"
    if not path.is_file():
        return None
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError:
        return None
    if not isinstance(data, dict):
        return None
    return data


def check_manifest(life: Path, skill: Path) -> list[str]:
    """检查项 1：manifest.yaml 的结构。"""
    problems: list[str] = []
    data = _load_manifest(life)
    if data is None:
        problems.append("manifest.yaml: 缺失或无法解析")
        return problems

    for key in ("version", "drive_root", "domains"):
        if key not in data:
            problems.append(f"manifest.yaml: 缺少 {key}")

    domains = data.get("domains")
    if not isinstance(domains, list):
        problems.append("manifest.yaml: domains 不是列表")
        return problems

    for idx, domain in enumerate(domains):
        if not isinstance(domain, dict):
            problems.append(f"manifest.yaml: 第 {idx + 1} 个领域不是映射")
            continue
        did = domain.get("id", f"第 {idx + 1} 个领域")
        for key in ("id", "title", "status"):
            if key not in domain:
                problems.append(f"manifest.yaml: 领域 {did} 缺少 {key}")
        status = domain.get("status")
        if status is not None and status not in DOMAIN_STATUSES:
            problems.append(f"manifest.yaml: 领域 {did} 的 status 不合法: {status}")
        if status == "active":
            if "contract_version" not in domain:
                problems.append(f"manifest.yaml: 领域 {did} 缺少 contract_version")
            drive = domain.get("drive")
            if not isinstance(drive, dict):
                problems.append(f"manifest.yaml: 领域 {did} 缺少 drive")
            else:
                for dkey in ("records", "raw"):
                    if dkey not in drive:
                        problems.append(f"manifest.yaml: 领域 {did} 缺少 drive.{dkey}")
            if "records" not in domain:
                problems.append(f"manifest.yaml: 领域 {did} 缺少 records")

    return problems


def check_active_domains(life: Path, skill: Path) -> list[str]:
    """检查项 2：active 领域的原则、摘要、契约文件与版本一致性。"""
    problems: list[str] = []
    data = _load_manifest(life)
    if data is None:
        return problems

    domains = data.get("domains")
    if not isinstance(domains, list):
        return problems

    for domain in domains:
        if not isinstance(domain, dict):
            continue
        if domain.get("status") != "active":
            continue
        did = domain.get("id")
        if not did:
            continue

        principles_path = life / "principles" / "domains" / f"{did}.md"
        if not principles_path.is_file():
            problems.append(f"principles/domains/{did}.md: 缺失")

        summary_path = life / "summaries" / f"{did}.md"
        if not summary_path.is_file():
            problems.append(f"summaries/{did}.md: 缺失")

        contract_path = skill / "domains" / did / "contract.md"
        if not contract_path.is_file():
            problems.append(f"domains/{did}/contract.md: 缺失")
            continue

        try:
            contract_meta = read_frontmatter(contract_path)
        except (ValueError, yaml.YAMLError):
            problems.append(f"domains/{did}/contract.md: 文件头无法解析")
            continue

        contract_v = contract_meta.get("version")
        manifest_v = domain.get("contract_version")
        if manifest_v is None:
            continue  # check_manifest 已报缺少 contract_version
        if contract_v is None:
            problems.append(f"domains/{did}/contract.md: 缺少 version")
        elif manifest_v != contract_v:
            problems.append(
                f"manifest.yaml: {did} 的 contract_version 为 {manifest_v}，"
                f"Skill 契约为 {contract_v}"
            )

    return problems


def resolve_local_file(root: Path, value: Any) -> Path | None:
    if not isinstance(value, str) or not value.strip() or "\\" in value:
        return None
    target = Path(value)
    if target.is_absolute() or ".." in target.parts or "://" in value:
        return None
    try:
        resolved = (root / target).resolve()
        if resolved.is_relative_to(root) and resolved.is_file():
            return resolved
    except (OSError, RuntimeError, ValueError):
        pass
    return None


def check_record_links(root: Path, rel: str, meta: dict) -> list[str]:
    problems: list[str] = []
    if "links" in meta:
        links = meta["links"]
        if not isinstance(links, list):
            problems.append(f"{rel}: links 必须是路径列表")
        else:
            for target in links:
                if resolve_local_file(root, target) is None:
                    problems.append(f"{rel}: links 不指向库内文件: {target!r}")

    if meta.get("type") != "review" or "reviews" not in meta:
        return problems

    reviews = meta["reviews"]
    targets = reviews if isinstance(reviews, list) else [reviews]
    if not targets:
        problems.append(f"{rel}: reviews 至少需要一条决策路径")
    for target in targets:
        target_path = resolve_local_file(root, target)
        if target_path is None:
            problems.append(f"{rel}: reviews 指向的决策不存在或不在库内: {target!r}")
            continue
        try:
            target_meta = read_frontmatter(target_path)
        except (ValueError, yaml.YAMLError):
            problems.append(f"{rel}: reviews 指向的文件无合法文件头: {target!r}")
            continue
        if target_meta.get("type") != "decision":
            problems.append(f"{rel}: reviews 指向的文件不是决策: {target!r}")
    return problems


def check_markdown_files(life: Path, manifest_domains: set[str]) -> list[str]:
    """检查 Markdown 文件头、文件名和关联记录。"""
    problems: list[str] = []
    root = life.resolve()

    for top in SCAN_DIRS:
        base = life / top
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            rel = path.relative_to(life).as_posix()
            parts = path.relative_to(life).parts

            # 检查项 4：文件名
            if parts[0] == "journal" or (
                parts[0] == "principles"
                and len(parts) >= 2
                and parts[1] == "amendments"
            ):
                if not JOURNAL_FILENAME_RE.match(path.name):
                    problems.append(f"{rel}: 文件名不合规")
            elif parts[0] == "periods":
                if not PERIOD_FILENAME_RE.match(path.name):
                    problems.append(f"{rel}: 文件名不合规")

            # 检查项 3：文件头
            source = resolve_local_file(root, rel)
            if source is None:
                problems.append(f"{rel}: 不指向库内文件")
                continue
            try:
                meta = read_frontmatter(source)
            except (ValueError, yaml.YAMLError) as e:
                problems.append(f"{rel}: 文件头{e}")
                continue

            for field in REQUIRED_FIELDS:
                if field not in meta:
                    problems.append(f"{rel}: 缺少 {field}")

            ftype = meta.get("type")
            if ftype in EXTRA_REQUIRED:
                for field in EXTRA_REQUIRED[ftype]:
                    if field not in meta:
                        problems.append(f"{rel}: 缺少 {field}")

            status = meta.get("status")
            if ftype in STATUS_BY_TYPE and status is not None:
                if status not in STATUS_BY_TYPE[ftype]:
                    problems.append(f"{rel}: status 不合法: {status}")

            if ftype == "insight" and "insight_state" in meta:
                state = meta["insight_state"]
                if not isinstance(state, str) or state not in INSIGHT_STATES:
                    problems.append(f"{rel}: insight_state 不合法: {state!r}")

            domains = meta.get("domains")
            if isinstance(domains, list):
                for did in domains:
                    if did not in manifest_domains:
                        problems.append(f"{rel}: 未知领域 {did}")

            problems.extend(check_record_links(root, rel, meta))
    return problems


def check_me(life: Path, skill: Path) -> list[str]:
    """校验私有仓库，返回问题列表。"""
    problems: list[str] = []
    problems += check_manifest(life, skill)
    problems += check_active_domains(life, skill)

    manifest_domains: set[str] = set()
    data = _load_manifest(life)
    if data is not None:
        domains = data.get("domains")
        if isinstance(domains, list):
            for domain in domains:
                if isinstance(domain, dict):
                    did = domain.get("id")
                    if did:
                        manifest_domains.add(did)

    problems += check_markdown_files(life, manifest_domains)
    return problems


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if argv:
        life = Path(argv[0])
    else:
        env = os.environ.get("EXAMINED_ME")
        life = Path(env) if env else ROOT / "me"
    skill = ROOT
    problems = check_me(life, skill)
    for line in problems:
        print(line)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
