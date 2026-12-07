# Zoho Books functional QA

## Establish the accounting test context

Confirm the approved test organization, edition and region, role, branch or location if used, base and transaction currencies, time zone, and relevant locked dates. Zoho documents Books Sandbox as an early-access capability. Verify availability in the approved account. An independently isolated test organization is an alternative when approved. Verify the fixture is synthetic and that tax submission, invoicing communications, connected banks, and gateways are isolated or excluded for affected flows.

Ask for an approved worked example for financial expectations. Record decimal precision, rounding stage, exchange-rate date and direction, discount basis, tax-inclusive/exclusive treatment, and how credits or withholding affect the balance if relevant. Use decimal arithmetic. Confirm actual tax treatment and jurisdiction assumptions with the client's finance owner. Product defaults and region-specific examples can differ from the requirement.

## Build cases around observable outcomes

| Workflow | Check these outcomes when the brief includes them |
| --- | --- |
| Quote or sales order to invoice | Original and destination IDs, copied fields, item quantities, customer, currency, tax basis, totals, and linked-document state. Compare source and target rather than assuming conversion carries every field. |
| Invoice draft and approval | Correct customer, dates and numbering behavior, line totals, tax/discount math, saved values, configured approval state and reviewer, and permitted follow-up actions. Treat sending as a separate operation. |
| Payment allocation | Use an already-authorized synthetic payment record or offline test entry in the isolated organization. Reopen the invoice and verify the payment link, amount, currency, outstanding balance, and expected status. Distinguish recording a test entry from moving funds. |
| Credit note | Verify applicable invoice, currency, applied amount, remaining credit, and new invoice balance. Credit application and refund are separate flows. Use read-only evidence for live refunds or payment gateways. |
| Purchases and vendor credits | Check the relevant purchase order, bill, vendor credit and payment records, their links, quantities, dates, and outstanding amounts wherever in scope. |
| Banking and reconciliation | Use preloaded synthetic statement lines. Verify date window, opening/closing balances, matched or categorized line IDs, and reconciliation difference in an approved view. Keep live bank connections and funds movement outside execution. |
| Reporting, period locks, and audit | Apply the same date, currency, branch, and reporting basis to source records and reports. Verify the relevant normal UI result for a locked period; document the approved view of transaction history. |

When accounting effects are in scope, use both the individual transaction and the named ledger, aging, tax, or activity view available to the authorized role. Use invoice numbers as displayed references rather than assuming they are gap-free or identical across organizations. Avoid emailing documents, triggering real gateway payments, refunds, e-invoicing or returns, changing finance settings, unlocking periods, or sending portal invitations.

## Zoho documentation

- [Books sandbox availability](https://www.zoho.com/books/api/v3/sandbox/)
- [Invoices and payment recording](https://www.zoho.com/us/books/help/invoice/record-payment-for-invoice.html)
- [Applying credit notes](https://www.zoho.com/in/books/help/credit-note/apply-credits.html)
- [Transaction approvals](https://www.zoho.com/in/books/help/transaction-approval/)
- [Currency configuration](https://www.zoho.com/uk/books/help/settings/currencies.html) and [India tax configuration](https://www.zoho.com/in/books/help/settings/taxes.html)
- [Bank reconciliation](https://www.zoho.com/us/books/help/banking/reconciliation.html), [period locks](https://www.zoho.com/in/books/help/accountant/transaction-lock.html), and [activity reports](https://www.zoho.com/books/help/reports/activity.html)
