# Browser execution and evidence

## Bind the run to the approved surface

- Match the supplied URL, product, visible organization, tester role, and exact record or module. Recheck after redirects, organization changes, opening embedded frames, and switching apps. A logged-in tab alone does not establish scope. If visible evidence is insufficient, ask for the correct test surface and continue with planning.
- Use the client's available browser tool. Prefer role and label locators, scoped to the visible record or form. Observe the current controls before acting and after changes. Wait for an observable condition such as a loaded record, enabled action, or a confirmed new state. Keep waits bounded by the approved window.
- Prepare inputs and expected outcomes before interaction. Product documentation suggests useful checks, while the client's approved requirements and tenant configuration define the expected outcome.
- Keep native mobile actions and physical presence checks separate from browser observations. Use approved human/device evidence when supplied and label its source. Browser emulation does not establish native device behavior.

## Before each approved write

1. Use a dedicated test session with the approved test role and an isolated tenant. Narrow the tool to the approved tab, read-only access, allowed origins, or other client controls when available. Client features vary.
2. Use the separately approved contract and compare the visible URL, organization, role, fixture, action, and isolation with its write entry. Refresh this binding immediately before the action, including after a redirect, role switch, context change, or embedded-frame navigation. If any field cannot be verified, stop that write and continue approved read-only work.
3. Check the proposed action with the [offline checkpoint](run-contract.md) using the current attempt log. The script compares the provided fields and history. It cannot observe the browser or block its controls. Keep a human present for writes if the client cannot enforce the scoped action. Stay read-only when this supervision is unavailable.
4. After the checkpoint passes, save the attempt as uncertain in the current run log before clicking, with the redacted pre-action observation. Update that entry when its outcome is confirmed. If execution is interrupted, keep the entry and reconcile through an approved read-only view. Require a separately approved action before another write on that fixture. Keep one active writer per fixture.

## Resolve writes and delayed outcomes

| Situation | Next action |
| --- | --- |
| Save confirmed | Reopen the exact record, verify the stable ID and fields, and check any required related view. |
| Save uncertain after a timeout or navigation | Inspect the original record, a permitted search using the fixture's unique marker, or a visible audit view. Record the last observation. Continue the write only after the prior result is established and another attempt is authorized. |
| Background work expected | Record time zone, start time, expected completion window, and a visible progress indicator. While due time is unknown or the result remains pending, mark the assessment Blocked and provide a follow-up owner. |
| Browser tool, login, role, frame, or device unavailable | Keep independent planning and read-only work moving. Distinguish a tooling gap from an observed product defect. |

## Evidence and handoff

Pair each verdict with the case ID, synthetic fixture, view, and exact expected and observed values. Add time zone for events and synchronization, and amount plus currency for financial records. Prefer a cropped, redacted screenshot or an exact observation. Avoid copying precise location, passwords, tokens, session state, real customer details, bank details, or live payment information. Keep artifacts and reports in the approved workspace. Never expose private run materials in public issues or repository examples.
