from __future__ import annotations

import pytest

from check_skill import check_domains, check_entry, check_links, check_templates, main, read_frontmatter


def test_broken_link_reported(tmp_path):
    (tmp_path / "a.md").write_text("[x](missing.md)", encoding="utf-8")
    assert check_links(tmp_path) == ["a.md: broken link missing.md"]


def test_external_and_anchor_links_ignored(tmp_path):
    (tmp_path / "a.md").write_text("[x](https://e.com) [y](#top)", encoding="utf-8")
    assert check_links(tmp_path) == []


def test_link_resolved_relative_to_file(tmp_path):
    (tmp_path / "sub").mkdir()
    (tmp_path / "b.md").write_text("", encoding="utf-8")
    (tmp_path / "sub/a.md").write_text("[x](../b.md#part) [y](b.md)", encoding="utf-8")
    assert check_links(tmp_path) == ["sub/a.md: broken link b.md"]


def test_skipped_dirs_not_checked(tmp_path):
    for d in ("me", "docs", ".git", ".superpowers"):
        (tmp_path / d).mkdir()
        (tmp_path / d / "a.md").write_text("[x](missing.md)", encoding="utf-8")
    assert check_links(tmp_path) == []


def test_domain_missing_contract(tmp_path):
    (tmp_path / "domains/foo").mkdir(parents=True)
    (tmp_path / "domains/foo/domain.md").write_text("", encoding="utf-8")
    assert check_domains(tmp_path) == ["domains/foo: missing contract.md"]


def test_no_domains_dir_ok(tmp_path):
    assert check_domains(tmp_path) == []


def test_missing_template_reported(tmp_path):
    assert "templates/decision.md: missing template" in check_templates(tmp_path)


def test_main_passes_on_repo():
    assert main([]) == 0


def test_repo_templates_complete(skill_root):
    assert check_templates(skill_root) == []


def test_templates_have_valid_frontmatter(skill_root):
    for name, t in [("decision.md", "decision"), ("insight.md", "insight"), ("review.md", "review"),
                    ("principles.md", "principles"), ("amendment.md", "amendment"),
                    ("summary.md", "summary"), ("period.md", "period")]:
        meta = read_frontmatter(skill_root / "templates" / name)
        assert meta["type"] == t
    assert "review_on" in read_frontmatter(skill_root / "templates/decision.md")
    assert "reviews" in read_frontmatter(skill_root / "templates/review.md")


def test_whole_skill_links_ok(skill_root):
    assert check_links(skill_root) == []


def test_read_frontmatter_missing_end_raises(tmp_path):
    p = tmp_path / "a.md"
    p.write_text("---\ntype: decision\n", encoding="utf-8")
    with pytest.raises(ValueError):
        read_frontmatter(p)


def test_read_frontmatter_no_header_raises(tmp_path):
    p = tmp_path / "a.md"
    p.write_text("# Title\n", encoding="utf-8")
    with pytest.raises(ValueError):
        read_frontmatter(p)


def test_entry_frontmatter(skill_root):
    assert check_entry(skill_root) == []
