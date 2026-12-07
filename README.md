# OCTFIS Functional QA

[![Checks](https://github.com/octfis-techno/octfis-functional-qa/actions/workflows/checks.yml/badge.svg)](https://github.com/octfis-techno/octfis-functional-qa/actions/workflows/checks.yml)

An Agent Skill for browser-based functional QA, UAT, and regression testing in Zoho CRM and Zoho Books. Give your agent the requirements in a chat message or document and access to the approved test session. The skill turns those requirements into traceable cases, evidence-backed verdicts, and a report.

**Start here** · [Install for your agent](docs/installation.md) · [Copy the first-run prompt](docs/first-run.md) · [Skill instructions](SKILL.md)

## What you get

- A case matrix that maps acceptance criteria to stable requirement and case IDs.
- A Markdown report with expected and actual results, redacted evidence, defects, and coverage gaps.
- A versioned contract, checked JSON report, and Markdown export. The offline checker flags omitted approved requirements, contradictory verdicts, missing evidence files, and unresolved writes.
- An offline checkpoint compares each proposed write with the approved tenant, role, URL, fixture and action. Browser controls or supervision supply enforcement during execution.
- Zoho CRM guides for layouts, Blueprint, workflows, Visits, Meetings, and embedded widgets.
- Zoho Books guides for invoices, approvals, payment allocation, credits, reconciliation, and testing regional configuration. A cross-product guide covers CRM–Books field mapping, record matching, and delayed sync.

## Install and run

1. Follow the [installation guide](docs/installation.md) for Codex, Claude Code, Claude.ai, or Google Antigravity. Use a [packaged release](https://github.com/octfis-techno/octfis-functional-qa/releases) or build the current source with `python tools/build_skill.py dist/octfis-functional-qa.zip`.
2. Complete the [run brief](assets/run-brief.md). Include the approved requirements, allowed test actions, and synthetic fixtures. If you want browser execution, sign in yourself to the approved test environment and provide access to that browser session.
3. Invoke the skill in your client and use the [first-run prompt](docs/first-run.md).

   > Use OCTFIS Functional QA with the requirements I supplied. Verify the approved test flow and produce Markdown and JSON reports with evidence, coverage gaps, and blocked cases.

Ask for a case matrix to use the skill in plan-only mode. The instruction package follows the Agent Skills format. Installation and browser support vary by client. [Agent Skills specification](https://agentskills.io/specification)

### Try without a test environment

- [CRM Visit browser lab](examples/zoho-crm-visit/README.md) to practice form validation, persistence, and cancellation in a fictional local app.
- [Zoho Books worked case design](examples/zoho-books/README.md) for a draft invoice, an offline test payment, and credit allocation.
- [CRM widget report example](examples/quote-widget/README.md) with a report you can validate locally using Python 3.10 or newer.
- [Contract and report example](examples/contract-run/README.md) with run checks, a proposed write checkpoint, and a sample write log.

```sh
python scripts/validate_report.py examples/quote-widget/report.json
```

The example intentionally includes a failed test. The command succeeds because the report is structurally valid and prints the critical requirement that needs review.

## Repository layout

| Path | Contents |
| --- | --- |
| [`SKILL.md`](SKILL.md) | Skill entry point and QA workflow |
| [`assets/`](assets/) | Run brief and report templates |
| [`references/`](references/) | Zoho product guides, browser execution, and test and report contracts |
| [`scripts/`](scripts/) | Offline report validator |
| [`examples/`](examples/) | Fictional CRM and Books examples and a browser practice fixture |
| [`tools/`](tools/) | Builds the installable ZIP for all supported clients |
| [`tests/`](tests/) | Automated report validator and package checks |
| [`docs/`](docs/) | Client installation, first-run prompt, research notes, and evaluation scenarios |
| [`.github/`](.github/) | CI and issue intake |

Use authorized sandbox and staging workflows with synthetic records and approved evidence storage. A human owns release approval. See the [verification matrix](docs/evaluation.md) for tested surfaces and [contribution guide](CONTRIBUTING.md) for local checks. [MIT License](LICENSE)
