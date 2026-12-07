# Legacy JSON report contract

For new runs, use the [versioned run contract and report](run-contract.md). This format remains compatible with reports created by v3.1 and earlier.

Write one UTF-8 JSON object per run. Use stable, nonblank text for `run_id`, `environment`, `build`, and `requirements_revision`. Use an explicit value such as `"unknown"` for unavailable metadata. Extra fields are allowed.

| Field | Contract |
| --- | --- |
| `requirements` | Nonempty list. Each row has a unique string `id` and `critical` of `true`, `false`, or `null`. Use `null` when criticality was unspecified. |
| `cases` | Nonempty list. Each row has a unique string `id`, nonempty `requirements` list of distinct known requirement IDs, and a valid `status`. Every requirement must be mapped. |
| `pass` or `fail` | Requires nonblank `expected` and `actual` strings and nonempty lists of nonblank `steps` and `evidence` strings. |
| `blocked` or `not_tested` | Requires a nonblank `reason`. Include known expectations and observations when they explain the blocker. |

An evidence entry should identify a reviewable redacted artifact or a reproducible observation with the synthetic record, view, and visible result. Keep paths relative to the approved evidence location where practical. A link or a screenshot alone may need context to support a verdict.

Run `python scripts/validate_report.py path/to/report.json` from the skill directory. Exit 0 means the report passed structural validation, including when the run has failed or blocked cases. Exit 1 indicates an invalid or unreadable report. The command prints case counts, critical requirements needing review, and requirements with unknown criticality. It runs offline and never changes the input. The Markdown report should use the same IDs, outcomes, and counts.
