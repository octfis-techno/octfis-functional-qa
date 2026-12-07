# Worked example: quote widget

This example illustrates the output using fictional requirements and observations. It can be used for plan-only evaluation without a browser.

## Run brief

- **Run** QA-DEMO-001, Training sandbox, build demo-1, requirement revision v1.
- **Entry point** Quotes → DEMO-QUOTE-01 → Edit Line Items, using a QA Sales role. The record starts with a stored total of 500.
- **Approved actions** Read the quote, edit its synthetic line, and save or cancel inside the approved sandbox. External integrations are excluded.
- **Review owner** The fictional product owner reviews the run and decides whether to release.

| Requirement | Priority | Expected result |
| --- | --- | --- |
| R-01 | Critical | A quantity of 3 at 250 per unit displays a line total of 750. |
| R-02 | Critical | Saving the edited record persists the total of 750 after reopening. |
| R-03 | Standard | Quantity 0 is rejected and the stored total stays at the starting value of 500. |

The sample run records a calculation pass, a persistence failure, and a blocked invalid-input case because a fresh fixture was unavailable. See the [Markdown report](report.md) and [JSON companion](report.json).
