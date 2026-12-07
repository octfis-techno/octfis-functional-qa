# Functional QA report: quote widget

- **Run** QA-DEMO-001 · Training sandbox · build demo-1 · requirement revision v1
- **Role and fixture** QA Sales · DEMO-QUOTE-01 · synthetic observations
- **Coverage** 3 planned · 1 pass · 1 fail · 1 blocked · 0 not tested
- **Review recommendation** Retest after fixing persistence and resetting the fixture.

| Case | Requirement | Expected result | Actual result | Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| QA-01 | R-01 | 3 × 250 displays 750. | The widget displayed 750. | Pass | DEMO-QUOTE-01, widget Line Total shows 750 before save. |
| QA-02 | R-02 | Reopened quote shows 750. | Reopened quote showed 500 after a success message. | Fail | DEMO-QUOTE-01, reopened quote Line Total shows 500. |
| QA-03 | R-03 | Quantity 0 is rejected and the stored total remains 500. | A fresh approved fixture was unavailable after QA-02. | Blocked | Fixture availability was recorded in the run notes. |

## Defect D-01

Using the QA Sales role, open DEMO-QUOTE-01, enter quantity 3 at unit price 250, save, and reopen the quote. The saved value shown in the reopened view is 500 although the editor showed 750. The displayed quote may give reviewers a stale business total. This sample records a single save and reopen.

## Release review

R-02 requires review because its persistence case failed. QA-03 requires a fresh synthetic quote. The last observed state of DEMO-QUOTE-01 was a displayed total of 500. Release decision owner is the product owner.
