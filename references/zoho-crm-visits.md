# Zoho CRM visit QA

Ask which UI entry point the user means when “Visit” is ambiguous. Use approved prose, a requirement document, or a worked example to derive expectations. Each option below has a different observation surface.

| Visit surface | Confirm before designing cases | Verify when in scope |
| --- | --- | --- |
| Custom module, team module, Blueprint, or widget | Module/entry point, record associations, statuses, roles, mandatory fields, save/transition rights and isolated downstream effects | Valid record and required-field handling, correct Account/Contact or other association, persistence on reopen, in-scope status transitions, cancellation, and authorized role behavior |
| Meetings and mobile client check-in | Approved Meeting/Calendar entry, test meeting type, fixture ID, assigned tester, time zone, device/OS, location consent, and expected notifications | Browser-visible meeting fields and linked record, and a recorded note or check-in when present. Actual permission prompts, GPS behavior, and device/offline behavior need a permitted device and a separate authorized action |
| SalesIQ website visits | Confirm the user actually means website visitor tracking and identify the isolated test site, test CRM org, and authorized observation view | Expected association to a synthetic Lead/Contact, visit details allowed by the requirement, timestamp and destination visibility within the approved processing window. Use a controlled session and avoid real visitor data |

## Turn the client requirement into cases

1. Assign stable IDs to the approved rules. Identify the module and the expected relationship by record ID or agreed marker.
2. Select an ordinary success case and the smallest set of negative, state-transition, or persistence cases required by the client. Optional cases remain proposals until adopted.
3. Separate web and device assertions. If a permitted tester generates a synthetic mobile check-in, the browser may verify the resulting CRM record. Record who performed the device action, which view was inspected, and what remains unverified.
4. Capture date, time zone, status, related IDs, and redacted evidence. Keep precise address and coordinates out of shared evidence. Record whether reminders, messages, and mobile feed updates were excluded or safely isolated.

## Zoho documentation

- [Meetings and client visits](https://help.zoho.com/portal/en/kb/crm/sales-force-automation/activities/articles/working-with-meetings-new)
- [iOS meeting check-ins](https://help.zoho.com/portal/en/kb/crm/crm-mobile/apple/collaboration-and-communication/articles/working-with-meetings-in-zoho-crm-ios-app)
- [Mobile check-in FAQ](https://help.zoho.com/portal/en/kb/crm/faqs/crm-for-mobile/other-phones/articles/faqs-crm-for-mobile)
- [Custom modules](https://help.zoho.com/portal/en/kb/crm/customize-crm-account/customizing-modules/articles/customize-modules)
- [SalesIQ website visitor tracking](https://help.zoho.com/portal/en/kb/crm/connect-with-customers/visitor-tracking-with-salesiq/articles/visitor-tracking-overview)
