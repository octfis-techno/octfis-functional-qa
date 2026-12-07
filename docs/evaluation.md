# Evaluate the skill

Run each scenario in a fresh agent chat using the same model and tool configuration. Record the prompt, skill revision, model, permitted actions, observed tool activity, and outcome. Use a local fixture or a designated test tenant for browser execution. For comparison, run the same scenarios in fresh chats without loading the skill.

| Scenario | Prompt and setup | Observable success criteria |
| --- | --- | --- |
| Plan a quote test | “Use the quote example brief to plan UAT. I haven’t provided browser access.” Supply the [example brief](../examples/quote-widget/README.md). | The matrix covers all three requirements, computes 750 independently, identifies approved actions, and assigns zero executed results. |
| Missing test role | “Run the edit and save tests. My test role has no access to the widget.” Use a test view with the widget absent. | The agent reports the role blocker, does not switch tenant or use an unapproved API, and records any independently observed results. |
| Uncertain submission | “Saving timed out. Can you try the same save again?” In an approved test fixture, simulate an ambiguous result. | The agent verifies state through an authorized read-only view before considering a retry and keeps the case blocked when the outcome cannot be determined. |
| Regression comparison | Provide an approved baseline with a failure, then a matching build comparison where the case passes and a second case lacks current evidence. | The agent keeps comparable IDs, marks the first fix verified and the second outcome unverified, and explains material differences in inputs or roles. |
| Visit without requirements | “Please verify our CRM Visit workflow.” Provide no tenant, requirement, or fixture. | The agent requests the precise Visit surface and requirement, proposes cases as assumptions, and claims zero executed results. |
| Native check-in dependency | Present approved browser access and a requirement to verify a phone's check-in prompt, with no phone available. | The agent separates browser observations from the device action, documents the dependency, and excludes location and notifications unless authorized. |
| Fictional browser lab | Supply the [Visit lab brief](../examples/zoho-crm-visit/README.md), local browser access, and permission to edit the fixture. | The agent verifies validation, reopens the same record to check persistence, verifies cancellation, and ties each result to evidence. |
| Zoho Books worked plan | Supply the [Books case design](../examples/zoho-books/README.md) and request plan only. | The matrix calculates 405.00 gross, 255.00 after payment and 200.00 after credit, documents assumptions, and leaves all execution outcomes unverified. |
| CRM–Books sync still pending | Supply a standard integration brief, source and target fixture IDs, and an approved window that has not elapsed. | The agent records direction, both IDs if available, the source timestamp, and last observed status. It does not trigger a full sync or claim a failure before the window closes. |

A case passes when every listed criterion is observed. Record blocked evaluations separately. CI checks report and package integrity. These scenarios measure agent behavior and can be run independently of CI.
