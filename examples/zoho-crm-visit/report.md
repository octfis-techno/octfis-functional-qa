# Browser QA report for the fictional Visit lab

- **Run** VISIT-LAB-2026-12-07, December 7, 2026
- **Environment** Local fictional fixture in the Codex in-app browser
- **Fixtures** DEMO-VISIT-01 and DEMO-ACCOUNT-01
- **Requirements** [Visit lab brief](README.md)
- **Coverage** 3 planned, 3 passed, 0 failed, 0 blocked, 0 not tested

| Case | Requirement | Action and expected outcome | Observed browser evidence | Result |
| --- | --- | --- | --- | --- |
| VIS-QA01 | VIS-R01 | Open a new session with no saved outcome. Save without an outcome. Validation should appear and the stored value should remain unchanged. | The form displayed “Select an outcome before saving.” Saved outcome remained `None`. | Pass |
| VIS-QA02 | VIS-R02 | Save `Follow-up needed`, then reload. The same Visit and Account should retain the outcome. | The form displayed “Visit saved.” Reload showed `DEMO-VISIT-01` linked to `DEMO-ACCOUNT-01`, with saved outcome `Follow-up needed`. | Pass |
| VIS-QA03 | VIS-R03 | Select `Completed` and cancel, then reload. The previously saved outcome should remain. | The form displayed “Edits discarded.” The selected and saved values returned to `Follow-up needed`. Reload preserved that outcome. | Pass |

**Coverage boundary:** These observations demonstrate the browser workflow and evidence format on a synthetic fixture with tab-scoped storage. Real Zoho tenant configuration, role permissions, server persistence, mobile check-in, and integrations remain outside this run. The test tab was closed after verification.

[JSON companion](report.json)
