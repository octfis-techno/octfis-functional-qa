# Zoho CRM widget adapter

Ask for the sandbox URL, expected organization, module, approved tester role, location of the widget (for example a record button, related list, wizard or web tab), dummy record IDs, and approved mutations. Confirm the sandbox and role from the visible app and supplied test brief before making test edits. CRM sandbox isolation does not by itself isolate a widget's externally hosted services or connections. If external calls are in scope, obtain confirmation that they point to test services before submitting flows that could trigger them.

Open the widget in its real CRM context. Prefer verifying the parent record and related records through normal CRM views after closing and reopening them. Distinguish a widget message from a saved CRM change. If a widget is embedded and unavailable to browser controls, report the observation and Blocked cases rather than switching to an unapproved API or testing elsewhere.

## Example only: quote widget

Illustrative acceptance rules, not assumptions about your widget: quantity must be positive; line total = quantity times unit price; Save persists that total in the selected dummy CRM record. Use this example to check the report format, then replace it with the approved requirement.

- QA-01 / R-01: enter quantity 3 and unit price 250. Expect line total 750. If Save is authorized, reopen the dummy record and confirm 750 persists.
- QA-02 / R-02: enter quantity 0. Expect validation, no successful save, and the stored dummy value to remain unchanged if it can be checked.
- QA-03 / R-03: enter a valid value and cancel without saving. Expect no stored change, if cancellation is specified by the approved requirement.
