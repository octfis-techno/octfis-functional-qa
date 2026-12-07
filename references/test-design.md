# Test design and regression

## Select cases with a decision in mind

| Requirement type | Choose cases that distinguish outcomes |
| --- | --- |
| Calculation | Use independently calculated inputs and expected output. Test rounding, currency precision, or thresholds only when the requirement defines them. |
| Required field or range | Try an ordinary valid value, the boundary, and the adjacent invalid value when each produces a distinct outcome. Use ordinary business inputs. |
| State transition | Verify the starting state, the visible outcome, and the persisted result on reopen when authorized. Cover cancellation if specified. |
| Role-specific behavior | Use the designated account for each role and its ordinary UI. Record which roles were actually tested. |
| Cross-system outcome | Verify the observation surfaces named in the run brief. Exclude actions with unconfirmed external effects. |

Capture the requirement revision and expected state before execution. Starting state, input, and final observation should let a reviewer repeat the test without importing a session or accessing customer data. If a transient state affects the result, wait for an observable condition where possible and record any remaining uncertainty.

## Retest after a fix

Keep the case ID when the test intent is unchanged. Record the new build and whether requirements, role, and fixtures match the baseline. A prior failure followed by a comparable pass is fixed. A comparable failure that repeats is still failing. A comparable pass that becomes a failure is newly failing. A blocked, unattempted, or materially different run leaves the prior result unverified. Report new cases without inventing a prior result.
