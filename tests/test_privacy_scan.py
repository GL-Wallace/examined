from __future__ import annotations

import subprocess
from pathlib import Path

from privacy_scan import scan_paths


def tracked_files(root: Path) -> list[str]:
    return subprocess.check_output(
        ["git", "-C", str(root), "ls-files"], text=True
    ).splitlines()


def test_clean_repo(skill_root):
    assert scan_paths(skill_root, tracked_files(skill_root)) == []


def test_me_path_flagged(skill_root):
    issues = scan_paths(skill_root, ["me/manifest.yaml"])
    assert any("me/" in p for p in issues)


def test_unlisted_xlsx_flagged(skill_root):
    assert scan_paths(skill_root, ["tests/x.xlsx"]) != []
