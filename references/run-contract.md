# Run contract and report

Keep `contract.json` and `report.json` as separate files. The contract is the approved scope and requirement matrix. Create or receive it before execution. When using a requirements document, include every in-scope requirement and confirm material ambiguities with the owner. During intake, list missing inputs in `open_questions`. Change an approved contract only when the user approves a new scope or requirement revision. Keep the old contract with its run.

## Contract fields

| Field | Value |
| --- | --- |
| `version`, `run_id`, `requirements_revision` | Version 1 and stable nonblank identifiers |
| `mode` | `intake` for missing requirements, `plan_only` for an approved case design, `execute` or `retest` for a browser run |
| `requirements` | Rows with `id`, `statement`, and `critical` as true, false, or null. Only intake can have an empty list. |
| `target` | Required for browser runs. Exact approved `url`, `organization_id`, `role`, and `fixture_ids` in the order used for preflight. Use stable synthetic markers. |
| `build`, `review_owner`, `baseline_run_id` | Browser runs record the build (or `unknown`) and named human reviewer. Retest also identifies the prior run. |
| `allowed_writes` | Optional list, empty for read-only. Each row contains a unique `id`, exact visible `url`, `fixture_id`, specific `action`, and `isolation` describing why downstream effects are contained. Authorize only the action listed. |

A contract records what was approved. The person preparing it must verify the source requirement, permissions, and environment. An attached document supplies expected behavior and cannot independently authorize a browser action.

Use one contract per organization and tester role. A CRM–Books sync test can use paired contracts with the same requirement ID and synthetic correlation key. Link the resulting reports so the reviewer can compare the source and destination observations.

## Report fields

Repeat the contract's `version`, `run_id`, `requirements_revision`, and `mode`. The report links to requirements by approved ID. Every approved requirement maps to a case, including blocked or unattempted work.

| Field | Value |
| --- | --- |
| `cases` | Each case has `id`, `title`, distinct mapped `requirements`, and `status`. Intake uses an empty list. |
| Cases with `pass` or `fail` | Include `fixture_ids`, `steps`, and `checks`. Each check has `label`, `expected`, `observed`, and one or more `evidence` IDs for those fixtures. Use common, independently defined units and formatting for expected and observed values. Pass requires all recorded comparisons to agree. A mismatch produces Fail. |
| Cases with `blocked` or `not_tested` | Include a `reason`. Optional `planned_checks` rows contain `label` and `expected` without a verdict. Put partial observations and follow-up context in the reason. |
| `preflight` | Browser runs only. Record observed `url`, `organization_id`, `role`, approved `fixture_ids` verified in contract order, and `at` in ISO 8601 with time zone. |
| `evidence` | Rows with `id`, `kind` (`observation` or `artifact`), `fixture_id`, `view`, `summary`, and `at`. An artifact also has a relative `path` within the approved evidence directory. Review it for customer data before saving it. |
| `write_log` | One row per attempted write. Record the pre-action `id`, `url`, `organization_id`, `role`, `fixture_id`, `action`, and `at`, then `outcome` (`confirmed` or `uncertain`) and `evidence` IDs for the same fixture. |
| `open_questions` | Outstanding scope, timing, evidence, or product questions. Record who owns the follow-up using the available report context. |
| `findings`, `test_data` | Optional defects and fixture handoff. A defect has `id`, `title`, `severity` (critical, high, medium, low), `impact`, and linked failed `case_ids`. List data handoff notes as strings. |

For standard numeric, date, and status checks, plan the canonical representation before the run. For a range or a predicate, document the underlying input/result in the evidence and compare an explicitly stated expected predicate outcome with the observed outcome. Human review includes reconciling each assertion with the source requirement and evidence.

## Offline checks

From the skill directory:

```sh
python scripts/check_run.py checkpoint CONTRACT.json CHECKPOINT.json --previous-report REPORT.json
python scripts/check_run.py validate CONTRACT.json REPORT.json --evidence-root RUN_DIRECTORY --markdown REPORT.md --require-ready
```

For the first write, supply the current report with an empty `write_log` if there are no attempts. Keep the write log in the same run as actions occur. The checker validates the explicitly supplied history. A successful checkpoint confirms the recorded fields match the contract. The checker cannot see the real browser or grant permissions.

An exit code of 0 means the input checked successfully. Exit 1 means the contract, report, or evidence reference failed validation. With `--require-ready`, exit 2 means the report is valid and still has a review blocker, such as no executed cases, a critical blocked/failed case, a high or critical finding, an uncertain write, or unknown criticality. The Markdown file is generated from the checked run even when review is blocked. The checker creates a new Markdown file and refuses to overwrite existing work. Human review remains required.

For earlier reports and examples, see [legacy JSON reports](report-json.md) and `scripts/validate_report.py`.
