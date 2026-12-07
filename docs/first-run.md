# Run QA on a new project

Start a fresh agent chat for the project. Invoke the installed skill and give the agent the requirements in chat or as an attached document. Use the [run brief](../assets/run-brief.md) when the project needs a written record of access, scope, and evidence. The skill uses the requirements supplied for that run.

## Copy into the agent

> Use the **OCTFIS Functional QA** skill. Use the requirements in this chat or attachment as the source of truth. Identify the approved rules and draft traceable cases with independently stated expected outcomes. Mark assumptions and ask only for missing information that affects results.
>
> - **Product and entry point** [Zoho CRM, Zoho Books, or an approved integration]
> - **Approved test organization and browser tab** [identify the tenant and provide access]
> - **Test role, synthetic fixtures, and allowed actions** [read-only unless specific test writes are listed]
> - **Isolated or excluded side effects** [notifications, workflows, payments, cross-system sync, or other effects]
> - **Mode** [plan only / execute and report / retest against the attached baseline]
> - **Report location and time zone** [approved destination and zone]
>
> Before execution, record the approved requirements and scope in a separate run contract. Verify the test tenant and role. Check each approved write against the contract and current attempt log. Reopen records where persistence matters, then deliver checked JSON and Markdown with evidence. If a case depends on missing access, supervision, a device, or an unclear requirement, report that dependency. Keep customer data out of evidence.

## First Zoho CRM Visit run

1. Identify whether “Visit” means a custom module or widget, a Meeting with mobile check-in, or a website visit. Provide the exact module, button, or view and the approved requirement.
2. Identify the synthetic Account, Contact, Meeting, or Visit record and the test role. Specify whether the agent may create, edit, associate, or advance synthetic records. Confirm which downstream effects are isolated.
3. Give the agent access to the correct test browser tab. If physical check-in is in scope, identify the approved tester/device and any resulting CRM record to verify.
4. Ask for the approved [run contract](../references/run-contract.md) and case matrix, then an evidence-backed report when execution is authorized.

For the first session, start with a tenant and role smoke check, one high-value business path, one required validation check, and a persistence check. Expand coverage according to the client's rules and affected workflows. [Visit test guide](../references/zoho-crm-visits.md)
