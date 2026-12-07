# Fictional Visit workflow lab

Use this standalone browser fixture to practice the workflow-to-report handoff. These requirements describe the fixture in this directory. Each real project supplies its own rules.

## Sample requirements

| ID | Critical | Requirement |
| --- | --- | --- |
| VIS-R01 | Yes | An outcome is required before a Visit can be saved. A rejected submission leaves the stored Visit unchanged. |
| VIS-R02 | Yes | An approved outcome can be saved and remains attached to the same Visit and Account after reloading. |
| VIS-R03 | No | Cancel discards a pending edit and restores the last saved outcome. |

Fixture: Visit `DEMO-VISIT-01` on Account `DEMO-ACCOUNT-01`. The local lab permits edits to this synthetic record. It has no sign-in, external communications, location, or integrations. It uses browser session storage.

## Open the lab

Open [`visit-lab.html`](visit-lab.html) in a browser. If your browser tool requires HTTP, serve this directory locally:

```sh
python -m http.server 8766 --bind 127.0.0.1 --directory examples/zoho-crm-visit
```

Open [the lab on localhost](http://127.0.0.1:8766/visit-lab.html) and use the sample requirements above. Start in a new browser tab for an empty session. Use [the first-run prompt](../../docs/first-run.md), identify the local fixture, and ask for a case matrix followed by browser execution and a report. Stop the server when finished.

See the [observed browser report](report.md) and [JSON companion](report.json) for a completed run on this fixture.
