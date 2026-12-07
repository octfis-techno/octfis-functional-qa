import argparse
import json
import sys
from collections import Counter
from pathlib import Path

STATUSES = ("pass", "fail", "blocked", "not_tested")


def present(value):
    return isinstance(value, str) and bool(value.strip())


def strings(value):
    return isinstance(value, list) and bool(value) and all(present(x) for x in value)


def validate(data):
    errors, critical, counts = [], set(), Counter()
    if not isinstance(data, dict):
        return ["Root must be a JSON object."], critical, counts
    for field in ("run_id", "environment", "build", "requirements_revision"):
        if not present(data.get(field)):
            errors.append(f"Missing {field}; use an explicit unknown value if unavailable.")
    reqs = {}
    raw = data.get("requirements")
    if not isinstance(raw, list) or not raw:
        errors.append("requirements must be a nonempty list.")
        raw = []
    for pos, item in enumerate(raw, 1):
        if not isinstance(item, dict) or not present(item.get("id")):
            errors.append(f"Requirement row {pos}: missing requirement ID.")
            continue
        if "critical" not in item or (item["critical"] is not None and type(item["critical"]) is not bool):
            errors.append(f"Requirement row {pos}: critical must be true, false, or null.")
            continue
        key = item["id"]
        if key in reqs:
            errors.append(f"Duplicate requirement ID: {key}.")
            continue
        reqs[key] = item["critical"]
    raw = data.get("cases")
    if not isinstance(raw, list) or not raw:
        errors.append("cases must be a nonempty list.")
        raw = []
    seen, covered = set(), set()
    for pos, item in enumerate(raw, 1):
        if not isinstance(item, dict) or not present(item.get("id")):
            errors.append(f"Case row {pos}: missing case ID.")
            continue
        key, status = item["id"], item.get("status")
        if key in seen:
            errors.append(f"Duplicate case ID: {key}.")
        seen.add(key)
        if not isinstance(status, str) or status not in STATUSES:
            errors.append(f"{key}: invalid status.")
        else:
            counts[status] += 1
        ids = item.get("requirements")
        if not strings(ids):
            errors.append(f"{key}: missing requirement mapping.")
        else:
            unique_ids = dict.fromkeys(ids)
            if len(unique_ids) != len(ids):
                errors.append(f"{key}: duplicate requirement mapping.")
            for req in unique_ids:
                if req not in reqs:
                    errors.append(f"{key}: unknown requirement {req}.")
                else:
                    covered.add(req)
                    if reqs[req] and status != "pass":
                        critical.add(req)
        if status in ("pass", "fail"):
            for field in ("expected", "actual"):
                if not present(item.get(field)):
                    errors.append(f"{key}: missing {field}.")
            for field in ("evidence", "steps"):
                if not strings(item.get(field)):
                    errors.append(f"{key}: missing {field}.")
        elif status in ("blocked", "not_tested") and not present(item.get("reason")):
            errors.append(f"{key}: missing reason.")
    for req in sorted(reqs.keys() - covered):
        errors.append(f"{req}: no mapped case.")
        if reqs[req]:
            critical.add(req)
    return errors, critical, counts


def reject_duplicate_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON field: {key}.")
        result[key] = value
    return result


def reject_non_json_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}.")


def main():
    parser = argparse.ArgumentParser(description="Validate an OCTFIS Functional QA JSON report offline.")
    parser.add_argument("report", type=Path, help="path to the UTF-8 JSON report")
    args = parser.parse_args()
    try:
        report = json.loads(
            args.report.read_text(encoding="utf-8-sig"),
            object_pairs_hook=reject_duplicate_fields,
            parse_constant=reject_non_json_constant,
        )
    except (OSError, ValueError, RecursionError) as exc:
        print(f"Cannot read JSON report: {exc}", file=sys.stderr)
        return 1
    errors, critical, counts = validate(report)
    for error in errors:
        print(error)
    print("Counts: " + ", ".join(f"{s}={counts[s]}" for s in STATUSES))
    if critical:
        print("Critical requirements needing review: " + ", ".join(sorted(critical)))
    if not errors:
        unknown = sorted(row["id"] for row in report["requirements"] if row["critical"] is None)
        if unknown:
            print("Requirements with unknown criticality: " + ", ".join(unknown))
    print("Invalid report." if errors else "Report structure valid; human review is required.")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
