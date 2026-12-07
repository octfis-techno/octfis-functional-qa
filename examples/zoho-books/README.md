# Fictional Zoho Books case design

This case design illustrates how to turn an approved calculation and allocation rule into testable outcomes. The example uses synthetic rules and amounts. Use the client's accounting settings and approved worked example for a real run.

## Sample brief

- Product and mode: Zoho Books, plan only until an isolated test organization and finance reviewer are confirmed.
- Invoice: synthetic customer `DEMO-BOOKS-C01`, one line with quantity 3 and unit price USD 125.00.
- Calculation assumptions: tax-excluded rate of 8%, two decimal places, no discount, withholding, or shipping. No tax filing, payment gateway, bank, or communication activity.
- Expected subtotal: USD 375.00. Expected tax: USD 30.00. Expected invoice total: USD 405.00.
- If an offline synthetic payment of USD 150.00 and an approved credit application of USD 55.00 are permitted, the expected open balance after both is USD 200.00.

| Requirement | Case | Evidence to collect on an approved run |
| --- | --- | --- |
| BOOK-R01 · draft shows approved calculation | BOOK-QA01 · compare line, tax, and total after reopening | Invoice number, fixture customer, currency, subtotal 375.00, tax 30.00, total 405.00 |
| BOOK-R02 · test payment is linked | BOOK-QA02 · verify payment and remaining balance of 255.00 | Approval for the synthetic entry, finance record reference, invoice status and outstanding balance |
| BOOK-R03 · applied credit reduces balance | BOOK-QA03 · verify credit reference and remaining balance of 200.00 | Applied credit note, remaining credit per approved input, invoice balance, and currency |

Use separate synthetic records or an agreed dependency order. If payment or credit setup is blocked, track the affected cases without claiming these balances appeared in Books. [Books QA guide](../../references/zoho-books.md)
