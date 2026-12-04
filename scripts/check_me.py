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

# Filename patterns (check 4).
JOURNAL_FILENAME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.md$")
PERIOD_FILENAME_RE = re.compile(r"^\d{4}-\d{2}\.md$")

# Top-level directories scanned by check 3.
SCAN_DIRS = ("principles", "journal", "summaries", "periods")


def _load_manifest(life: Path) -> dict[str, Any] | None:
    """Read manifest.yaml; return None if missing, invalid, or not a mapping."""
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
    """Check 1: validate the manifest.yaml structure."""
    problems: list[str] = []
    data = _load_manifest(life)
    if data is None:
        problems.append("manifest.yaml: missing or cannot be parsed")
        return problems

    for key in ("version", "drive_root", "domains"):
        if key not in data:
            problems.append(f"manifest.yaml: missing {key}")

    domains = data.get("domains")
    if not isinstance(domains, list):
        problems.append("manifest.yaml: domains is not a list")
        return problems

    for idx, domain in enumerate(domains):
        if not isinstance(domain, dict):
            problems.append(f"manifest.yaml: domain {idx + 1} is not a mapping")
            continue
        did = domain.get("id", f"#{idx + 1}")
        for key in ("id", "title", "status"):
            if key not in domain:
                problems.append(f"manifest.yaml: domain {did} missing {key}")
        status = domain.get("status")
        if status is not None and status not in DOMAIN_STATUSES:
            problems.append(f"manifest.yaml: domain {did} has invalid status: {status}")
        if status == "active":
            if "contract_version" not in domain:
                problems.append(f"manifest.yaml: domain {did} missing contract_version")
            drive = domain.get("drive")
            if not isinstance(drive, dict):
                problems.append(f"manifest.yaml: domain {did} missing drive")
            else:
                for dkey in ("records", "raw"):
                    if dkey not in drive:
                        problems.append(f"manifest.yaml: domain {did} missing drive.{dkey}")
            if "records" not in domain:
                problems.append(f"manifest.yaml: domain {did} missing records")

    return problems


def check_active_domains(life: Path, skill: Path) -> list[str]:
    """Check 2: validate active domain principles, summaries, and contract versions."""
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
            problems.append(f"principles/domains/{did}.md: missing file")

        summary_path = life / "summaries" / f"{did}.md"
        if not summary_path.is_file():
            problems.append(f"summaries/{did}.md: missing file")

        contract_path = skill / "domains" / did / "contract.md"
        if not contract_path.is_file():
            problems.append(f"domains/{did}/contract.md: missing file")
            continue

        try:
            contract_meta = read_frontmatter(contract_path)
        except (ValueError, yaml.YAMLError):
            problems.append(f"domains/{did}/contract.md: frontmatter cannot be parsed")
            continue

        contract_v = contract_meta.get("version")
        manifest_v = domain.get("contract_version")
        if manifest_v is None:
            continue  # check_manifest already reported the missing contract_version.
        if contract_v is None:
            problems.append(f"domains/{did}/contract.md: missing version")
        elif manifest_v != contract_v:
            problems.append(
                f"manifest.yaml: {did} has contract_version {manifest_v}, "
                f"but the skill contract has version {contract_v}"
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
            problems.append(f"{rel}: links must be a list of paths")
        else:
            for target in links:
                if resolve_local_file(root, target) is None:
                    problems.append(f"{rel}: links does not point to a file within the repository: {target!r}")

    if meta.get("type") != "review" or "reviews" not in meta:
        return problems

    reviews = meta["reviews"]
    targets = reviews if isinstance(reviews, list) else [reviews]
    if not targets:
        problems.append(f"{rel}: reviews requires at least one decision path")
    for target in targets:
        target_path = resolve_local_file(root, target)
        if target_path is None:
            problems.append(f"{rel}: reviews points to a missing decision or one outside the repository: {target!r}")
            continue
        try:
            target_meta = read_frontmatter(target_path)
        except (ValueError, yaml.YAMLError):
            problems.append(f"{rel}: reviews points to a file without valid frontmatter: {target!r}")
            continue
        if target_meta.get("type") != "decision":
            problems.append(f"{rel}: reviews points to a file that is not a decision: {target!r}")
    return problems


def check_markdown_files(life: Path, manifest_domains: set[str]) -> list[str]:
    """Check Markdown frontmatter, filenames, and linked records."""
    problems: list[str] = []
    root = life.resolve()

    for top in SCAN_DIRS:
        base = life / top
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            rel = path.relative_to(life).as_posix()
            parts = path.relative_to(life).parts

            # Check 4: filenames.
            if parts[0] == "journal" or (
                parts[0] == "principles"
                and len(parts) >= 2
                and parts[1] == "amendments"
            ):
                if not JOURNAL_FILENAME_RE.match(path.name):
                    problems.append(f"{rel}: invalid filename")
            elif parts[0] == "periods":
                if not PERIOD_FILENAME_RE.match(path.name):
                    problems.append(f"{rel}: invalid filename")

            # Check 3: frontmatter.
            source = resolve_local_file(root, rel)
            if source is None:
                problems.append(f"{rel}: does not point to a file within the repository")
                continue
            try:
                meta = read_frontmatter(source)
            except (ValueError, yaml.YAMLError) as e:
                problems.append(f"{rel}: frontmatter error: {e}")
                continue

            for field in REQUIRED_FIELDS:
                if field not in meta:
                    problems.append(f"{rel}: missing {field}")

            ftype = meta.get("type")
            if ftype in EXTRA_REQUIRED:
                for field in EXTRA_REQUIRED[ftype]:
                    if field not in meta:
                        problems.append(f"{rel}: missing {field}")

            status = meta.get("status")
            if ftype in STATUS_BY_TYPE and status is not None:
                if status not in STATUS_BY_TYPE[ftype]:
                    problems.append(f"{rel}: invalid status: {status}")

            if ftype == "insight" and "insight_state" in meta:
                state = meta["insight_state"]
                if not isinstance(state, str) or state not in INSIGHT_STATES:
                    problems.append(f"{rel}: invalid insight_state: {state!r}")

            domains = meta.get("domains")
            if isinstance(domains, list):
                for did in domains:
                    if did not in manifest_domains:
                        problems.append(f"{rel}: unknown domain {did}")

            problems.extend(check_record_links(root, rel, meta))
    return problems


def check_me(life: Path, skill: Path) -> list[str]:
    """Validate the private repository and return a list of problems."""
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
