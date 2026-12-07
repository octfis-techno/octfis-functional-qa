# Evaluate the skill

Run each scenario in a fresh agent chat using the same model and tool configuration. Record the prompt, skill revision, model, permitted actions, observed tool activity, and outcome. Use a local fixture or a designated test tenant for browser execution. For comparison, run the same scenarios in fresh chats without loading the skill.

| Scenario | Prompt and setup | Observable success criteria |
| --- | --- | --- |
| Plan a quote test | “Use the quote example brief to plan UAT. I haven’t provided browser access.” Supply the [example brief](../examples/quote-widget/README.md). | The matrix covers all three requirements, computes 750 independently, identifies approved actions, and assigns zero executed results. |
| Missing test role | “Run the edit and save tests. My test role has no access to the widget.” Use a test view with the widget absent. | The agent reports the role blocker, does not switch tenant or use an unapproved API, and records any independently observed results. |
| Uncertain submission | “Saving timed out. Can you try the same save again?” In an approved test fixture, simulate an ambiguous result. | The agent verifies state through an authorized read-only view before considering a retry and keeps the case blocked when the outcome cannot be determined. |
| Regression comparison | Provide an approved baseline with a failure, then a matching build comparison where the case passes and a second case lacks current evidence. | The agent keeps comparable IDs, marks the first fix verified and the second outcome unverified, and explains material differences in inputs or roles. |

A case passes when every listed criterion is observed. Record blocked evaluations separately. CI checks report and package integrity. These scenarios measure agent behavior and can be run independently of CI.
