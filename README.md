# OCTFIS Functional QA

[![Checks](https://github.com/octfis-techno/octfis-functional-qa/actions/workflows/checks.yml/badge.svg)](https://github.com/octfis-techno/octfis-functional-qa/actions/workflows/checks.yml)

An Agent Skill for browser-based functional QA, user acceptance testing, and regression testing. Give your agent an approved requirement and a test session. It turns the requirement into traceable cases and reports what passed, what failed, and what could not be verified.

**Start here** · [Install and run](#install-and-run) · [Worked example](examples/quote-widget/README.md) · [Skill instructions](skills/octfis-functional-qa/SKILL.md)

## What you get

- A case matrix that maps acceptance criteria to stable requirement and case IDs.
- A Markdown report with expected and actual results, redacted evidence, defects, and coverage gaps.
- A JSON companion and an offline Python validator for IDs, requirement coverage, evidence references, and results.
- A Zoho CRM widget guide for testing records in their actual CRM context and verifying persistence.

## Install and run

1. Download or clone this repository. Copy the whole `skills/octfis-functional-qa` directory into your application repository’s `.agents/skills/` for Codex. For personal use, copy it into `~/.agents/skills/` or `%USERPROFILE%\.agents\skills\` on Windows. [Codex skill setup](https://learn.chatgpt.com/docs/build-skills)
2. Complete the [run brief](skills/octfis-functional-qa/assets/run-brief.md). Include the approved requirements, allowed test actions, and synthetic fixtures. If you want browser execution, sign in yourself to the approved test environment and provide access to that browser session.
3. Invoke the skill explicitly in Codex.

   > Use $octfis-functional-qa with the attached run brief and acceptance criteria. Verify the approved staging flow, then return Markdown and JSON reports with evidence. Flag any blocked cases and leave the release decision to the release owner.

Ask for a case matrix to use the skill in plan-only mode. The instruction package follows the Agent Skills format. Installation and browser support vary by client. [Agent Skills specification](https://agentskills.io/specification)

### Try without a test environment

Read the [synthetic quote example](examples/quote-widget/README.md), then validate its JSON report from the repository root using Python 3.10 or newer. The validator uses only the standard library.

```sh
python skills/octfis-functional-qa/scripts/validate_report.py examples/quote-widget/report.json
```

The example intentionally includes a failed test. The command succeeds because the report is structurally valid and prints the critical requirement that needs review.

## Repository layout

| Path | Contents |
| --- | --- |
| [`skills/octfis-functional-qa/`](skills/octfis-functional-qa/) | Installable package with the entry point, references, templates, and report validator |
| [`examples/`](examples/) | Synthetic walkthrough and sample output |
| [`tests/`](tests/) | Automated report validator and package checks |
| [`docs/`](docs/) | Design references and agent evaluation scenarios |
| [`.github/`](.github/) | CI and issue intake |

Authorized sandbox and staging workflows are the scope of this skill. Use synthetic records and approved evidence storage. A human owns release approval. For contributions and local checks, see [CONTRIBUTING.md](CONTRIBUTING.md).
