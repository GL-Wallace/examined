from __future__ import annotations

from datetime import date
from pathlib import Path

from check_me import check_me
from new_me import main, new_me


def test_refuses_non_empty_target(tmp_path: Path, skill_root: Path) -> None:
    life = tmp_path / "life"
    life.mkdir()
    (life / "x").write_text("keep me", encoding="utf-8")
    assert main([str(life)]) == 1
    assert (life / "x").read_text(encoding="utf-8") == "keep me"


def test_creates_structure(tmp_path: Path, skill_root: Path) -> None:
    life = tmp_path / "life"
    new_me(life, skill_root, date(2026, 10, 30))
    assert (life / "manifest.yaml").is_file()
    assert (life / "README.md").is_file()
    assert (life / "principles" / "constitution.md").is_file()
    assert (life / "principles" / "trade-offs.md").is_file()
    assert (life / "principles" / "domains").is_dir()
    assert (life / "principles" / "domains" / "assets.md").is_file()
    assert (life / "principles" / "amendments" / ".gitkeep").is_file()
    assert (life / "journal" / "decisions" / "2026" / ".gitkeep").is_file()
    assert (life / "journal" / "insights" / "2026" / ".gitkeep").is_file()
    assert (life / "journal" / "reviews" / "2026" / ".gitkeep").is_file()
    assert (life / "summaries" / "overview.md").is_file()
    assert (life / "summaries" / "assets.md").is_file()
    assert (life / "periods" / "assets").is_dir()


def test_new_me_passes_check(tmp_path: Path, skill_root: Path) -> None:
    life = tmp_path / "life"
    new_me(life, skill_root, date(2026, 10, 30))
    assert check_me(life, skill_root) == []


def test_constitution_marked_borrowed(tmp_path: Path, skill_root: Path) -> None:
    life = tmp_path / "life"
    new_me(life, skill_root, date(2026, 10, 30))
    text = (life / "principles" / "constitution.md").read_text(encoding="utf-8")
    assert "borrowed baseline" in text.lower()
