# Zoho CRM and Zoho Books sync QA

Require an approved test organization on both sides and confirmation that the connection joins those exact environments. Keep the run read-only if the pair or external effects are uncertain. Never reconnect tenants, modify mappings, overwrite fixtures, or trigger a full sync as a fallback.

## Establish the integration contract

- Identify the source of truth, direction, module or view filters, selected field mappings, stable fixture key, duplicate handling, and documented arrival window.
- Organizations can configure Accounts, Contacts, customer matching, item matching, and sync direction differently. In Zoho's standard integration, transaction modules surfaced under Zoho Finance are distinct from native CRM inventory modules. Establish whether a record was created in Zoho Finance, Books, the native CRM module, or a client-specific integration.
- Confirm whether the requirement concerns record appearance, field updates, duplicate policy, links, or transactions. Verify resulting currency, totals, and references in Books when agreed in scope.

## Execute and report

1. Capture the source and target baseline using the approved fixture key or record ID; if duplicate handling is in scope, use a specifically prepared synthetic pair.
2. Perform the smallest explicitly permitted action in the designated source. Record source ID, timestamp/time zone, direction, module, and expected fields.
3. Check the expected target view and visible sync status/history where permitted. Verify the destination ID, mapping, link back if required, and record count. Keep periodic master-data synchronization and transaction timing separate.
4. Record the target result, a visible sync error, or a pending observation. If the expected window has not elapsed, report the case as Blocked pending sync with a follow-up owner. If the window has elapsed without a required result, compare against the approved timing rule before assigning Fail. Avoid repeating writes while the result is uncertain.

References: [Zoho Books CRM integration and mapping](https://www.zoho.com/in/books/help/integrations/crm-integration.html), [sync options and history](https://www.zoho.com/us/books/help/integrations/crm-integration.html).
