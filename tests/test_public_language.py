from __future__ import annotations

import re
import subprocess


HAN_CHARACTERS = re.compile(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U000323af]")
TEXT_SUFFIXES = {".md", ".py", ".txt", ".yaml", ".yml", ".json"}


def test_tracked_public_text_has_no_han_characters(skill_root):
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=skill_root, text=True)
    findings = []
    for filename in tracked.split("\0"):
        path = skill_root / filename
        if path.suffix not in TEXT_SUFFIXES or not path.is_file():
            continue
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if HAN_CHARACTERS.search(line):
                findings.append(f"{filename}:{line_number}")
    assert not findings, "Public text contains Han characters:\n" + "\n".join(findings)
