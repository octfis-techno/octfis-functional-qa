# Contract and report example

These fictional JSON files demonstrate strict validation and the browser write checkpoint. They are illustrative fixture data. For the separately observed browser rehearsal, see [the Visit lab report](../zoho-crm-visit/report.md).

From the repository root:

```sh
python scripts/check_run.py checkpoint examples/contract-run/contract.json examples/contract-run/checkpoint.json --previous-report examples/contract-run/in-progress.json
python scripts/check_run.py validate examples/contract-run/contract.json examples/contract-run/report.json --require-ready
```

Repeat the first command with `--previous-report examples/contract-run/report.json` to see an already-attempted action rejected. Add `--markdown path/to/new-report.md` to the validate command to render the same data. The output directory must already exist.

Use the [run contract guide](../../references/run-contract.md) when creating your own approved requirements and run records.
