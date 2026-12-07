# Zoho CRM functional QA

## Establish the CRM context

Record the organization, sandbox label, module, layout, approved tester profile and role, and synthetic owner or record. Sandbox access, production-derived fixtures, and effective roles can differ. Zoho documents a default administrator role/profile fallback for certain sandbox users when a requested role/profile is missing. Verify the actual tester and check that connected functions, scheduled jobs, outbound messaging, and webhooks are isolated before an authorized save or transition.

## Choose coverage from the requirement

| Workflow | Verify through approved CRM views |
| --- | --- |
| Create or edit a record | Correct layout, defaults, conditional fields, lookup to the exact fixture, required-field behavior, and final values on reopen. For validation, verify the ordinary form rejects the input and preserve the previously stored state if the brief permits observation. |
| Relationships and assignment | Confirm Account, Contact, Deal, or custom record links by fixture ID. Compare the source record and named related list. Check ownership and visibility using only the designated test role. |
| Lead conversion | Verify only required target records, field mappings, pre-existing record match, owner, and related associations. Use an isolated fixture because conversion may affect several records and downstream automation. |
| Blueprint | Record the starting state and approved transition owner. Check action availability, transition inputs, resulting state, and observable after-transition effects. Verify each expected effect separately because a status change can succeed while a follow-up remains pending. |
| Workflows | Capture the entry criteria and trigger type, expected immediate or scheduled outcome, and observation window. Use an approved audit, activity, timeline, or related-record view when available. Avoid triggering callbacks, messages, or external jobs with unconfirmed isolation. |
| Widget or embedded UI | Use the real CRM entry point and verify the parent record and relevant related data after reopen. Follow the [widget guide](zoho-crm-widget.md). |

For role-dependent outcomes, the test contract must identify what each permitted role should see or be able to do in the regular UI. Separate role, profile, data-sharing, layout, and licensing hypotheses. Report only the observed behavior and cite the configured rule if an authorized view exposes it.

## Zoho documentation

- [Sandbox creation and permissions](https://help.zoho.com/portal/en/kb/crm/data-administration/sandbox/articles/creating-sandbox)
- [Validation rules](https://help.zoho.com/portal/en/kb/crm/customize-crm-account/validation-rules/articles/create-validation-rules)
- [Blueprint transitions](https://help.zoho.com/portal/en/kb/crm/process-management/blueprint/articles/design-a-blueprint)
- [Workflow criteria and actions](https://help.zoho.com/portal/en/kb/crm/automate-business-processes/workflows/articles/configuring-workflow-rules)
- [Data-sharing rules](https://help.zoho.com/portal/en/kb/crm/security-control/manage-data-sharing/articles/data-sharing-rules)
