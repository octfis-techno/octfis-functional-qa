"""Check a QA v1 run against its approved contract and render the report offline."""

import argparse
import html
import json
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

from validate_report import present, reject_duplicate_fields, reject_non_json_constant, strings


MODES = {"intake", "plan_only", "execute", "retest"}
EXECUTION = {"execute", "retest"}
OUTCOMES = ("pass", "fail", "blocked", "not_tested")
SCOPE_KEYS = ("url", "organization_id", "role")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(
        path.read_text(encoding="utf-8-sig"),
        object_pairs_hook=reject_duplicate_fields,
        parse_constant=reject_non_json_constant,
    )


def text_fields(row, fields, label):
    require(isinstance(row, dict), f"{label} must be an object.")
    for field in fields:
        require(present(row.get(field)), f"{label}.{field} must be nonblank text.")


def index_rows(rows, label):
    require(isinstance(rows, list), f"{label} must be a list.")
    found = {}
    for row in rows:
        text_fields(row, ("id",), label)
        key = row["id"]
        require(key == key.strip(), f"{label} ID has surrounding whitespace: {key!r}.")
        require(key not in found, f"Duplicate ID in {label}: {key}.")
        found[key] = row
    return found


def origin(url):
    parts = urlsplit(url)
    local = parts.hostname in {"localhost", "127.0.0.1", "::1"}
    require(
        parts.hostname and not parts.username and not parts.password and "@" not in parts.netloc
        and (parts.scheme == "https" or (parts.scheme == "http" and local))
        and "\\" not in url and not any(character.isspace() for character in url),
        "Use an HTTPS target URL or loopback HTTP for a fixture.",
    )
    return parts.scheme, parts.hostname, parts.port or (443 if parts.scheme == "https" else 80)


def timestamp(row, label):
    text_fields(row, ("at",), label)
    value = row["at"]
    value = value[:-1] + "+00:00" if value.endswith("Z") else value
    require(datetime.fromisoformat(value).utcoffset() is not None, f"{label}.at needs a time zone.")


def check_contract(contract):
    text_fields(contract, ("run_id", "requirements_revision", "mode"), "contract")
    require(type(contract.get("version")) is int and contract["version"] == 1, "Expected contract version 1.")
    mode = contract["mode"]
    require(mode in MODES, "Unknown run mode.")
    requirements = index_rows(contract.get("requirements"), "approved requirements")
    require(bool(requirements) or mode == "intake", "Approved requirements are required outside intake.")
    require(not requirements or mode != "intake", "Use plan_only once requirements are approved.")
    for row in requirements.values():
        text_fields(row, ("statement",), f"requirement {row['id']}")
        require("critical" in row and (row["critical"] is None or type(row["critical"]) is bool),
                f"{row['id']}.critical must be true, false, or null.")

    writes = index_rows(contract.get("allowed_writes", []), "allowed writes")
    if mode not in EXECUTION:
        require(not writes, "Writes require execute or retest mode.")
        return requirements, writes

    target = contract.get("target")
    text_fields(contract, ("build", "review_owner"), "contract")
    if mode == "retest":
        text_fields(contract, ("baseline_run_id",), "contract")
    text_fields(target, SCOPE_KEYS, "approved target")
    approved_origin = origin(target["url"])
    fixtures = target.get("fixture_ids")
    require(strings(fixtures) and len(set(fixtures)) == len(fixtures), "Specify distinct approved fixture IDs.")
    write_keys = set()
    for row in writes.values():
        text_fields(row, ("url", "fixture_id", "action", "isolation"), f"write {row['id']}")
        require(origin(row["url"]) == approved_origin, f"Write {row['id']} is outside the approved origin.")
        require(row["fixture_id"] in fixtures, f"Write {row['id']} uses an unapproved fixture.")
        key = (row["fixture_id"], row["action"])
        require(key not in write_keys, f"Duplicate approved fixture/action pair: {key}.")
        write_keys.add(key)
    return requirements, writes


def check_scope(observed, approved, url, label):
    text_fields(observed, SCOPE_KEYS, label)
    timestamp(observed, label)
    require(
        observed["url"] == url and observed["organization_id"] == approved["organization_id"]
        and observed["role"] == approved["role"],
        f"{label} does not match the approved URL, organization and role.",
    )


def check_write(contract, writes, checkpoint):
    text_fields(checkpoint, ("id", "fixture_id", "action"), "write checkpoint")
    approved = writes.get(checkpoint["id"])
    require(approved is not None, "Write checkpoint uses an unapproved write ID.")
    check_scope(checkpoint, contract["target"], approved["url"], "write checkpoint")
    require(
        all(checkpoint[field] == approved[field] for field in ("fixture_id", "action")),
        "Write checkpoint does not match the approved fixture and action.",
    )


def check_evidence(evidence, fixtures, evidence_root):
    for item in evidence.values():
        label = f"evidence {item['id']}"
        text_fields(item, ("kind", "view", "fixture_id", "summary"), label)
        timestamp(item, label)
        require(item["fixture_id"] in fixtures, f"{label} uses an unapproved fixture.")
        if item["kind"] == "observation":
            require("path" not in item, f"{label}: use kind artifact for a local file.")
            continue
        require(item["kind"] == "artifact", f"{label} has an unknown kind.")
        text_fields(item, ("path",), label)
        path = item["path"]
        relative = PurePosixPath(path)
        require(not relative.is_absolute() and "\\" not in path and ":" not in path
                and ".." not in relative.parts and relative.parts,
                f"{label} needs a relative artifact path inside the evidence directory.")
        actual = (evidence_root / relative).resolve()
        require(actual.is_relative_to(evidence_root) and actual.is_file() and actual.stat().st_size,
                f"{label} does not identify a nonempty file inside the evidence directory.")


def check_cases(cases, requirements, evidence, mode, fixtures):
    covered = set()
    readiness = []
    for case_id, case in cases.items():
        text_fields(case, ("title", "status"), f"case {case_id}")
        linked = case.get("requirements")
        require(strings(linked) and len(set(linked)) == len(linked), f"{case_id}: use distinct requirement IDs.")
        require(set(linked) <= requirements.keys(), f"{case_id}: references an unapproved requirement.")
        covered.update(linked)
        status = case["status"]
        require(status in OUTCOMES, f"{case_id}: unknown status.")
        if status in {"pass", "fail"}:
            require(mode in EXECUTION, f"{case_id}: executed verdict requires execute or retest mode.")
            require(strings(case.get("steps")), f"{case_id}: supply the actual test steps.")
            case_fixtures = case.get("fixture_ids")
            require(strings(case_fixtures) and set(case_fixtures) <= set(fixtures),
                    f"{case_id}: supply approved fixture IDs for the executed case.")
            checks = case.get("checks")
            require(isinstance(checks, list) and checks, f"{case_id}: no observed checks.")
            outcomes = []
            for check in checks:
                text_fields(check, ("label", "expected", "observed"), f"check in {case_id}")
                references = check.get("evidence")
                require(strings(references) and set(references) <= evidence.keys(),
                        f"{case_id}: each check needs known evidence IDs.")
                require(all(evidence[key]["fixture_id"] in case_fixtures for key in references),
                        f"{case_id}: evidence refers to a different case fixture.")
                outcomes.append(check["expected"] == check["observed"])
            require(status == ("pass" if all(outcomes) else "fail"),
                    f"{case_id}: verdict contradicts the recorded comparisons.")
        else:
            text_fields(case, ("reason",), f"case {case_id}")
            require("checks" not in case, f"{case_id}: put any partial observation in the reason.")
            planned = case.get("planned_checks", [])
            require(isinstance(planned, list), f"{case_id}: planned_checks must be a list.")
            for check in planned:
                text_fields(check, ("label", "expected"), f"planned check in {case_id}")
        if status != "pass" and any(requirements[key]["critical"] is True for key in linked):
            readiness.append(f"Critical case {case_id} is {status}.")
    missing = sorted(requirements.keys() - covered)
    require(not missing, "Approved requirements missing from the case matrix: " + ", ".join(missing))
    return readiness


def check_report(contract, report, evidence_root):
    requirements, writes = check_contract(contract)
    text_fields(report, ("run_id", "requirements_revision", "mode"), "report")
    require(type(report.get("version")) is int and report["version"] == 1, "Expected report version 1.")
    for field in ("run_id", "requirements_revision", "mode"):
        require(report[field] == contract[field], f"Report {field} differs from the approved contract.")
    require("requirements" not in report, "Requirements belong in the approved contract only.")
    cases = index_rows(report.get("cases"), "cases")
    evidence = index_rows(report.get("evidence", []), "evidence")
    attempts = index_rows(report.get("write_log", []), "write log")
    notes = report.get("open_questions", [])
    require(notes == [] or strings(notes), "open_questions must contain nonblank text.")
    test_data = report.get("test_data", [])
    require(test_data == [] or strings(test_data), "test_data must contain nonblank text.")
    findings = index_rows(report.get("findings", []), "findings")
    for row in findings.values():
        text_fields(row, ("title", "severity", "impact"), f"finding {row['id']}")
        require(row["severity"] in {"critical", "high", "medium", "low"}, "Invalid finding severity.")
        links = row.get("case_ids")
        require(strings(links) and all(key in cases and cases[key]["status"] == "fail" for key in links),
                f"Finding {row['id']} must link to failed cases.")
    mode = contract["mode"]
    readiness = []
    if mode in EXECUTION:
        target = contract["target"]
        preflight = report.get("preflight")
        check_scope(preflight, target, target["url"], "browser preflight")
        require(preflight.get("fixture_ids") == target["fixture_ids"],
                "Browser preflight must record the approved fixture IDs in contract order.")
        check_evidence(evidence, target["fixture_ids"], evidence_root.resolve())
        uncertain_fixtures = set()
        for attempt in attempts.values():
            check_write(contract, writes, attempt)
            require(attempt["fixture_id"] not in uncertain_fixtures,
                    f"Another write follows an uncertain attempt on {attempt['fixture_id']}.")
            require(attempt.get("outcome") in ("confirmed", "uncertain"), "Record a write outcome.")
            refs = attempt.get("evidence")
            require(strings(refs) and set(refs) <= evidence.keys(), "A write log entry needs evidence.")
            require(all(evidence[ref]["fixture_id"] == attempt["fixture_id"] for ref in refs),
                    "Write evidence must identify the checkpoint fixture.")
            if attempt["outcome"] == "uncertain":
                uncertain_fixtures.add(attempt["fixture_id"])
                readiness.append(f"Write {attempt['id']} remains uncertain.")
        if not any(case.get("status") in ("pass", "fail") for case in cases.values()):
            readiness.append("No case has an executed verdict.")
    else:
        require(not evidence and not attempts and "preflight" not in report,
                "Intake and plan-only runs cannot claim browser preflight, evidence or writes.")
        readiness.append(f"The run mode is {mode}.")
    fixtures = contract["target"]["fixture_ids"] if mode in EXECUTION else []
    readiness.extend(check_cases(cases, requirements, evidence, mode, fixtures))
    readiness.extend(f"Requirement {key} has unknown criticality."
                     for key, row in requirements.items() if row["critical"] is None)
    readiness.extend(f"Finding {row['id']} is {row['severity']}."
                     for row in findings.values() if row["severity"] in {"critical", "high"})
    readiness.extend(notes)
    return readiness


def inline(value):
    cleaned = html.escape(value.replace("\r", " ").replace("\n", " "))
    for marker in "\\`*_[]|":
        cleaned = cleaned.replace(marker, "\\" + marker)
    return cleaned


def markdown(contract, report, readiness):
    cases = report["cases"]
    lines = [
        "# Functional QA report",
        "",
        f"- Run **{inline(report['run_id'])}**",
        f"- Requirements revision **{inline(report['requirements_revision'])}**",
        f"- Mode **{report['mode']}**",
        "- Outcomes " + ", ".join(f"{status} {sum(case['status'] == status for case in cases)}" for status in OUTCOMES),
    ]
    if report["mode"] in EXECUTION:
        target = contract["target"]
        lines.extend([
            f"- Test organization **{inline(target['organization_id'])}**",
            f"- Tester role **{inline(target['role'])}**",
            f"- Build **{inline(contract['build'])}**",
            f"- Human reviewer **{inline(contract['review_owner'])}**",
        ])
        if report["mode"] == "retest":
            lines.append(f"- Baseline run **{inline(contract['baseline_run_id'])}**")
    if cases:
        lines.extend(["", "| Case | Requirements | Scenario | Verdict |", "| --- | --- | --- | --- |"])
        for case in cases:
            requirements = ", ".join(inline(key) for key in case["requirements"])
            lines.append(f"| {inline(case['id'])} | {requirements} | {inline(case['title'])} | {case['status']} |")
    for case in cases:
        lines.extend(["", f"## {inline(case['id'])} · {inline(case['title'])}", ""])
        if case["status"] in {"blocked", "not_tested"}:
            lines.append(inline(case["reason"]))
            for check in case.get("planned_checks", []):
                lines.append(f"- Planned · {inline(check['label'])} · expected **{inline(check['expected'])}**")
            continue
        for step in case["steps"]:
            lines.append(f"- Step · {inline(step)}")
        for check in case["checks"]:
            refs = ", ".join(inline(key) for key in check["evidence"])
            lines.append(f"- {inline(check['label'])} · expected **{inline(check['expected'])}**, "
                         f"observed **{inline(check['observed'])}** · evidence {refs}")
    if report.get("evidence"):
        lines.extend(["", "## Evidence", ""])
        for item in report["evidence"]:
            artifact = f" · {inline(item['path'])}" if item["kind"] == "artifact" else ""
            lines.append(f"- **{inline(item['id'])}** · {inline(item['fixture_id'])} · {inline(item['view'])} "
                         f"· {inline(item['at'])} · {inline(item['summary'])}{artifact}")
    if report.get("write_log"):
        lines.extend(["", "## Writes", ""])
        for item in report["write_log"]:
            lines.append(f"- **{inline(item['id'])}** · {inline(item['action'])} · "
                         f"{inline(item['fixture_id'])} · {item['outcome']}")
    if report.get("findings"):
        lines.extend(["", "## Defects", ""])
        for item in report["findings"]:
            links = ", ".join(inline(key) for key in item["case_ids"])
            lines.append(f"- **{inline(item['id'])}** · {inline(item['title'])} · {item['severity']} "
                         f"· {links} · {inline(item['impact'])}")
    if report.get("test_data"):
        lines.extend(["", "## Test data", ""])
        lines.extend(f"- {inline(note)}" for note in report["test_data"])
    lines.extend(["", "## Human review", ""])
    lines.extend(f"- {inline(reason)}" for reason in readiness)
    if not readiness:
        lines.append("The recorded cases meet the review criteria. A human must verify the evidence and decide.")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    validate = commands.add_parser("validate", help="check the full run report")
    checkpoint = commands.add_parser("checkpoint", help="check a proposed write checkpoint")
    for command in (validate, checkpoint):
        command.add_argument("contract", type=Path)
    checkpoint.add_argument("checkpoint", type=Path)
    checkpoint.add_argument("--previous-report", type=Path, required=True, help="current report containing prior write attempts")
    validate.add_argument("report", type=Path)
    validate.add_argument("--evidence-root", type=Path, help="defaults to the directory containing the report")
    validate.add_argument("--markdown", type=Path, help="write a new Markdown report from the checked JSON")
    validate.add_argument("--require-ready", action="store_true", help="exit 2 for outstanding review blockers")
    args = parser.parse_args()
    try:
        contract = read_json(args.contract)
        if args.command == "checkpoint":
            _, writes = check_contract(contract)
            proposed = read_json(args.checkpoint)
            check_write(contract, writes, proposed)
            previous = read_json(args.previous_report)
            text_fields(previous, ("run_id", "requirements_revision", "mode"), "previous report")
            require(all(previous[field] == contract[field] for field in ("run_id", "requirements_revision", "mode")),
                    "Previous report belongs to a different run.")
            check_scope(previous.get("preflight"), contract["target"], contract["target"]["url"], "browser preflight")
            require(previous["preflight"].get("fixture_ids") == contract["target"]["fixture_ids"],
                    "Browser preflight did not verify the approved fixtures.")
            attempted = index_rows(previous.get("write_log"), "previous write log")
            require(proposed["id"] not in attempted, "That write was already attempted. Reconcile read-only.")
            require(not any(row.get("fixture_id") == proposed["fixture_id"] and row.get("outcome") == "uncertain"
                            for row in attempted.values()),
                    "An earlier write on this fixture is uncertain. Reconcile read-only.")
            print("Checkpoint matches the contract. Browser controls and human authorization still apply.")
            return 0
        report = read_json(args.report)
        readiness = check_report(contract, report, args.evidence_root or args.report.parent)
        if args.markdown:
            require(args.markdown.suffix.lower() == ".md", "Use an .md output path.")
            with args.markdown.open("x", encoding="utf-8", newline="\n") as output:
                output.write(markdown(contract, report, readiness))
    except (OSError, ValueError, RecursionError) as exc:
        print(f"Invalid run: {exc}", file=sys.stderr)
        return 1
    print("Run contract and report check passed. Human evidence review is required.")
    for reason in readiness:
        print(f"Review blocker: {reason}")
    return 2 if args.require_ready and readiness else 0


if __name__ == "__main__":
    sys.exit(main())
