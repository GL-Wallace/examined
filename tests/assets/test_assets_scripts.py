from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

from check_skill import read_frontmatter


def run(cwd: Path, *args: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, *map(str, args)], cwd=cwd, capture_output=True, text=True
    )


@pytest.mark.parametrize("script", ["validate_template.py", "validate_fixture.py", "validate_references.py"])
def test_asset_script_passes(skill_root, script):
    r = run(skill_root, skill_root / "scripts/assets" / script)
    assert r.returncode == 0, r.stdout + r.stderr


def test_validate_ledger_on_template(skill_root):
    # Preserve finance-os behavior: a blank template has no real snapshot date, exit=1.
    r = run(
        skill_root,
        skill_root / "scripts/assets/validate_ledger.py",
        skill_root / "domains/assets/ledger-template.xlsx",
    )
    assert r.returncode == 1, r.stdout + r.stderr
    assert "balance-sheet snapshot date must be a real date" in r.stdout + r.stderr


def test_contract_version(skill_root):
    assert read_frontmatter(skill_root / "domains/assets/contract.md")["version"] == 2


def test_references_count(skill_root):
    assert len(list((skill_root / "domains/assets/references").glob("*.md"))) == 16
