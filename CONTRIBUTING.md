# Contributing

Use GitHub issues for reproducible defects and workflow proposals. Use synthetic examples and omit private URLs, credentials, customer data, and raw session artifacts.

1. Keep the skill entry point short. Add platform-specific procedures to `references/` and copyable report or input templates to `assets/`.
2. Preserve existing JSON contracts when possible. Document any changes and cover the affected behavior in validator tests.
3. Run the following from the repository root with Python 3.10 or later.

   ```sh
   python -B -m unittest discover -s tests -v
   python -B scripts/validate_report.py examples/quote-widget/report.json
   python -B scripts/validate_report.py examples/zoho-crm-visit/report.json
   ```

4. For changes to agent decisions, exercise the relevant [evaluation scenarios](docs/evaluation.md). Include the agent/client version, scenario, and observed result in the pull request.

Keep live application evidence in the location approved for your test run. The examples in this repository use fictional data.
