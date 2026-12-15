# Examined

*The unexamined life is not worth living.*

I'm building Examined as a personal intelligence skill. The idea is simple: AI should do more than answer questions or execute tasks. It should help us think better, make better decisions, and understand ourselves more deeply.

I envision a system that:

- **Understands my context:** my background, goals, values, experiences, and constraints.
- **Thinks across domains:** connects relevant ideas from science, finance, psychology, technology, and other fields.
- **Challenges my assumptions:** puts evidence and sound reasoning ahead of agreement.
- **Supports better decisions:** helps me weigh trade-offs, risks, opportunities, and long-term consequences.
- **Helps me learn:** brings useful concepts and mental models into the discussion.
- **Tracks intellectual evolution:** preserves how my beliefs, principles, and decisions change, and why.

The most important part is not remembering *what I think today*. It is understanding **how I came to think this way, and how my thinking evolves**.

I don't want AI to think for me. I want it to help me become a better thinker.
The [Skill and its references](SKILL.md) define how the assistant puts these principles into practice.

**Examined is an attempt to build an AI companion for a more examined life.**

## Quick Start

The first release provides a workflow for examining decisions and tracing changes in judgment. It includes a fictional budgeting case and one fully documented domain: assets.

Open this repository in an AI assistant that can read local files and give it this prompt:

> Read SKILL.md. Use only the fictional records in examples/demo-me. Do not read other personal directories, connect to Drive, or write files. Start with the overview: What was the original judgment, and what changed it? Which priority stayed the same? What does the review establish, and what is still unknown?

[Open the fictional demo](examples/demo-me/README.md). No real account, cloud connection, or personal data is required.

Read the [Health Domain Philosophy](docs/health-philosophy.md) for the design approach to nutrition, training, and recovery. The document does not activate the health domain.

## Start Your Own Records

1. Create a personal records directory outside the skill repository. Start with the [templates](templates/), or install `PyYAML` in a Python 3.10+ environment and run `python scripts/new_me.py ../examined-me`. The script refuses to overwrite a nonempty directory and neither creates nor pushes a remote repository.
2. Tell the assistant which personal records directory it may read. Local scripts also accept `EXAMINED_ME`. Access depends on your host's permissions. With no records, the assistant can give general analysis but should not assume you adopted any reference principles.
3. Confirm drafts before saving. Run `python scripts/check_me.py ../examined-me` to check structure and links. It does not judge the truth or quality of the content.

Public skill materials are in English. Your personal records and original evidence can be in English, Chinese, or both. Keep existing records and source wording as they are; no translation or migration is required.

## Storage Boundaries

| Storage | Purpose |
|---|---|
| This public repository | The skill, templates, validation tools, and wholly fictional examples |
| Personal records directory | Your principles, summaries, insights, decisions, and reviews; keep it local or manage sync permissions separately |
| Private Google Drive | Original reports, statements, exports, and any records specified by a domain contract; use only the necessary facts and source references in your journal |

Grant access only to what the current question needs. Do not turn a real case into a public example by changing names or numbers. Keep personal data out of issues, pull requests, tests, screenshots, commit messages, and release attachments.

## Verification and Release

```sh
python -m pip install PyYAML openpyxl pytest
python -m pytest -q
python scripts/check_skill.py
python scripts/check_me.py examples/demo-me
python scripts/privacy_scan.py --current-tree
python scripts/privacy_scan.py --git-history
```

Run these checks on the exact checkout you plan to publish. The privacy scan is a screening step; review commit metadata and binary attachments separately. See the [first-release notes and checklist](docs/release-v0.1.0.md).

## Attribution

Parts of the assets module are adapted from [Personal Finance OS](https://github.com/GL-Wallace/personal-finance-os) and retain its [MIT copyright and license notice](licenses/personal-finance-os.txt). That notice applies to materials from that project.
