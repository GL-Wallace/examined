from __future__ import annotations

from datetime import date
from pathlib import Path

import pytest
import yaml

from check_me import check_me, main
from new_me import new_me

DECISION_CONTENT = """---
type: decision
title: An asset allocation decision
date: "2026-01-01"
domains: ["assets"]
status: open
links: []
review_on: "2026-02-01"
---

# An Asset Allocation Decision

## Context

We need to decide this quarter's asset allocation.

## Decision

Keep the current allocation without changes.
"""

REVIEW_CONTENT = """---
type: review
title: Review of an asset allocation decision
date: "2026-01-15"
domains: ["assets"]
status: final
links: []
reviews: "journal/decisions/2026/2026-01-01-some-decision.md"
---

# Review of an Asset Allocation Decision

## Outcome

The outcome broadly matched expectations.

## Lessons

Keeping the allocation was a reasonable choice.
"""

INSIGHT_CONTENT = """---
type: insight
title: An insight about passive investing
date: "2026-01-01"
domains: ["assets"]
status: final
links: []
---

# An Insight About Passive Investing

## Previous View

I thought frequent adjustments were necessary for returns.

## Current View

Passively holding broad market indexes requires less attention.

## Why It Changed

Review showed that frequent adjustments did not produce excess returns.
"""


@pytest.fixture
def life(tmp_path: Path, skill_root: Path) -> Path:
    dst = tmp_path / "life"
    new_me(dst, skill_root, date(2026, 10, 30))
    (dst / "journal" / "decisions" / "2026" / "2026-01-01-some-decision.md").write_text(
        DECISION_CONTENT, encoding="utf-8"
    )
    (dst / "journal" / "reviews" / "2026" / "2026-01-15-some-review.md").write_text(
        REVIEW_CONTENT, encoding="utf-8"
    )
    (dst / "journal" / "insights" / "2026" / "2026-01-01-some-insight.md").write_text(
        INSIGHT_CONTENT, encoding="utf-8"
    )
    return dst


def set_manifest(life: Path, **overrides) -> None:
    """Override top-level manifest keys; supply the complete list for domains."""
    path = life / "manifest.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    for key, value in overrides.items():
        data[key] = value
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")


def set_domain_field(life: Path, domain_id: str, **overrides) -> None:
    """Override fields for the specified domain."""
    path = life / "manifest.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    for domain in data["domains"]:
        if domain["id"] == domain_id:
            for key, value in overrides.items():
                if value is None:
                    domain.pop(key, None)
                else:
                    domain[key] = value
            break
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")


def test_valid_life_passes(life: Path, skill_root: Path) -> None:
    assert check_me(life, skill_root) == []


def test_unicode_personal_records_remain_valid(life: Path, skill_root: Path) -> None:
    title = "Allocation \u8d44\u4ea7 review"
    body = "Keep the baseline. \u4fdd\u6301\u5f53\u524d\u914d\u7f6e\u3002"
    path = life / "journal/decisions/2026/2026-01-01-some-decision.md"
    text = DECISION_CONTENT.replace("An asset allocation decision", title)
    text = text.replace("Keep the current allocation without changes.", body)
    path.write_text(text, encoding="utf-8")
    set_domain_field(life, "assets", title="Assets \u8d44\u4ea7")

    assert check_me(life, skill_root) == []
    assert title in path.read_text(encoding="utf-8")
    assert body in path.read_text(encoding="utf-8")
    manifest = yaml.safe_load((life / "manifest.yaml").read_text(encoding="utf-8"))
    assert next(d for d in manifest["domains"] if d["id"] == "assets")["title"] == "Assets \u8d44\u4ea7"


def test_public_demo_has_valid_record_chain(skill_root: Path) -> None:
    assert check_me(skill_root / "examples/demo-me", skill_root) == []


@pytest.mark.parametrize(
    ('links', 'valid'),
    [
        (['journal/decisions/2026/2026-01-01-some-decision.md'], True),
        (['journal/decisions/2026/missing.md'], False),
        (['../outside.md'], False),
        (['/outside.md'], False),
        (['https://example.org/source'], False),
        (['journal/decisions/2026'], False),
        ([None], False),
        ('journal/decisions/2026/2026-01-01-some-decision.md', False),
    ],
)
def test_insight_links(life: Path, skill_root: Path, links, valid: bool) -> None:
    path = life / 'journal/insights/2026/2026-01-01-some-insight.md'
    path.write_text(
        INSIGHT_CONTENT.replace('links: []', f'links: {yaml.safe_dump(links, default_flow_style=True).splitlines()[0]}'),
        encoding='utf-8',
    )
    problems = check_me(life, skill_root)
    if valid:
        assert problems == []
    else:
        assert any(path.name in p and 'links' in p for p in problems)


@pytest.mark.parametrize('state', ['open', 'reflection', 'confirmed_change'])
def test_explicit_insight_state(life: Path, skill_root: Path, state: str) -> None:
    path = life / 'journal/insights/2026/2026-01-01-some-insight.md'
    path.write_text(INSIGHT_CONTENT.replace('links: []', f'links: []\ninsight_state: {state}'), encoding='utf-8')
    assert check_me(life, skill_root) == []


def test_invalid_insight_state(life: Path, skill_root: Path) -> None:
    path = life / 'journal/insights/2026/2026-01-01-some-insight.md'
    path.write_text(INSIGHT_CONTENT.replace('links: []', 'links: []\ninsight_state: [confirmed_change]'), encoding='utf-8')
    assert any(path.name in p and 'insight_state' in p for p in check_me(life, skill_root))


def test_review_cannot_reference_file_outside_repository(life: Path, skill_root: Path) -> None:
    outside = life.parent / 'outside.md'
    outside.write_text(DECISION_CONTENT, encoding='utf-8')
    (life / 'journal/decisions/2026/alias.md').symlink_to(outside)
    path = life / 'journal/reviews/2026/2026-01-15-some-review.md'
    path.write_text(REVIEW_CONTENT.replace('2026-01-01-some-decision.md', 'alias.md'), encoding='utf-8')
    assert any(path.name in p and 'reviews' in p for p in check_me(life, skill_root))


def test_review_requires_at_least_one_decision(life: Path, skill_root: Path) -> None:
    path = life / 'journal/reviews/2026/2026-01-15-some-review.md'
    path.write_text(
        REVIEW_CONTENT.replace('reviews: "journal/decisions/2026/2026-01-01-some-decision.md"', 'reviews: []'),
        encoding='utf-8',
    )
    assert any(path.name in p and 'reviews' in p for p in check_me(life, skill_root))


def test_planned_domain_needs_nothing(life: Path, skill_root: Path) -> None:
    assert not any("health" in p for p in check_me(life, skill_root))


def test_missing_manifest_reported(life: Path, skill_root: Path) -> None:
    (life / "manifest.yaml").unlink()
    probs = check_me(life, skill_root)
    assert any("manifest.yaml" in p for p in probs)


def test_missing_version_reported(life: Path, skill_root: Path) -> None:
    set_manifest(life, version=None)
    # YAML writes None as null, so remove the key explicitly.
    path = life / "manifest.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data.pop("version", None)
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("missing version" in p for p in probs)


def test_missing_drive_root_reported(life: Path, skill_root: Path) -> None:
    path = life / "manifest.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data.pop("drive_root", None)
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("missing drive_root" in p for p in probs)


def test_missing_domains_reported(life: Path, skill_root: Path) -> None:
    path = life / "manifest.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data.pop("domains", None)
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("missing domains" in p for p in probs)


def test_active_domain_missing_contract_version(life: Path, skill_root: Path) -> None:
    set_domain_field(life, "assets", contract_version=None)
    probs = check_me(life, skill_root)
    assert any("assets" in p and "contract_version" in p for p in probs)


def test_active_domain_missing_drive(life: Path, skill_root: Path) -> None:
    set_domain_field(life, "assets", drive=None)
    probs = check_me(life, skill_root)
    assert any("assets" in p and "missing drive" in p for p in probs)


def test_active_domain_missing_drive_records(life: Path, skill_root: Path) -> None:
    path = life / "manifest.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    for domain in data["domains"]:
        if domain["id"] == "assets":
            domain["drive"].pop("records", None)
            break
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("assets" in p and "drive.records" in p for p in probs)


def test_active_domain_missing_drive_raw(life: Path, skill_root: Path) -> None:
    path = life / "manifest.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    for domain in data["domains"]:
        if domain["id"] == "assets":
            domain["drive"].pop("raw", None)
            break
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("assets" in p and "drive.raw" in p for p in probs)


def test_active_domain_missing_records(life: Path, skill_root: Path) -> None:
    set_domain_field(life, "assets", records=None)
    probs = check_me(life, skill_root)
    assert any("assets" in p and "missing records" in p for p in probs)


def test_invalid_domain_status_reported(life: Path, skill_root: Path) -> None:
    set_domain_field(life, "assets", status="bogus")
    probs = check_me(life, skill_root)
    assert any("invalid status" in p for p in probs)


def test_domain_missing_id_reported(life: Path, skill_root: Path) -> None:
    path = life / "manifest.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data["domains"][0].pop("id", None)
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("missing id" in p for p in probs)


def test_contract_version_mismatch(life: Path, skill_root: Path) -> None:
    set_domain_field(life, "assets", contract_version=1)
    probs = check_me(life, skill_root)
    assert "manifest.yaml: assets has contract_version 1, but the skill contract has version 2" in probs


def test_active_domain_missing_summary(life: Path, skill_root: Path) -> None:
    (life / "summaries" / "assets.md").unlink()
    probs = check_me(life, skill_root)
    assert any("summaries/assets.md" in p for p in probs)


def test_active_domain_missing_principles(life: Path, skill_root: Path) -> None:
    (life / "principles" / "domains" / "assets.md").unlink()
    probs = check_me(life, skill_root)
    assert any("principles/domains/assets.md" in p for p in probs)


def test_bad_frontmatter_reported_not_raised(life: Path, skill_root: Path) -> None:
    (life / "journal" / "insights" / "2026").mkdir(parents=True, exist_ok=True)
    (life / "journal" / "insights" / "2026" / "2026-10-30-broken.md").write_text(
        "---\ntype: [\n", encoding="utf-8"
    )
    probs = check_me(life, skill_root)
    assert any("frontmatter" in p for p in probs)


def test_invalid_status(life: Path, skill_root: Path) -> None:
    path = life / "journal" / "insights" / "2026" / "2026-01-01-some-insight.md"
    text = path.read_text(encoding="utf-8").replace("status: final", "status: open")
    path.write_text(text, encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("invalid status" in p for p in probs)


def test_decision_missing_review_on(life: Path, skill_root: Path) -> None:
    path = life / "journal" / "decisions" / "2026" / "2026-01-01-some-decision.md"
    lines = path.read_text(encoding="utf-8").splitlines()
    lines = [ln for ln in lines if not ln.startswith("review_on:")]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("review_on" in p for p in probs)


def test_bad_filename(life: Path, skill_root: Path) -> None:
    path = life / "journal" / "decisions" / "2026" / "Mortgage.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\n"
        "type: decision\n"
        "title: Mortgage decision\n"
        'date: "2026-01-01"\n'
        'domains: ["assets"]\n'
        "status: open\n"
        "links: []\n"
        'review_on: "2026-02-01"\n'
        "---\n",
        encoding="utf-8",
    )
    probs = check_me(life, skill_root)
    assert any("invalid filename" in p for p in probs)


def test_unknown_domain_in_header(life: Path, skill_root: Path) -> None:
    path = life / "journal" / "insights" / "2026" / "2026-01-01-some-insight.md"
    text = path.read_text(encoding="utf-8").replace(
        'domains: ["assets"]', 'domains: ["nope"]'
    )
    path.write_text(text, encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("nope" in p and "domain" in p for p in probs)


def test_review_points_to_missing_decision(life: Path, skill_root: Path) -> None:
    path = life / "journal" / "reviews" / "2026" / "2026-01-15-some-review.md"
    text = path.read_text(encoding="utf-8").replace(
        "journal/decisions/2026/2026-01-01-some-decision.md",
        "journal/decisions/2026/2026-01-01-nope.md",
    )
    path.write_text(text, encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("points to a missing decision" in p for p in probs)


def test_review_points_to_non_decision(life: Path, skill_root: Path) -> None:
    path = life / "journal" / "reviews" / "2026" / "2026-01-15-some-review.md"
    text = path.read_text(encoding="utf-8").replace(
        "journal/decisions/2026/2026-01-01-some-decision.md",
        "journal/insights/2026/2026-01-01-some-insight.md",
    )
    path.write_text(text, encoding="utf-8")
    probs = check_me(life, skill_root)
    assert any("reviews" in p and "not a decision" in p for p in probs)


def test_main_uses_env(life: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("EXAMINED_ME", str(life))
    assert main([]) == 0
