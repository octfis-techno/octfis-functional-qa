import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "octfis-functional-qa"
SCRIPT = SKILL / "scripts" / "validate_report.py"
EXAMPLE = ROOT / "examples" / "quote-widget" / "report.json"
SPEC = importlib.util.spec_from_file_location("validate_report", SCRIPT)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class ValidateReportTests(unittest.TestCase):
    def setUp(self):
        self.report = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_mixed_outcomes_are_valid_and_preserve_counts(self):
        errors, critical, counts = VALIDATOR.validate(self.report)
        self.assertEqual(errors, [])
        self.assertEqual(critical, {"R-02"})
        self.assertEqual(counts, {"pass": 1, "fail": 1, "blocked": 1})

    def test_executed_cases_require_observations_steps_and_evidence(self):
        for status in ("pass", "fail"):
            for field in ("expected", "actual", "steps", "evidence"):
                with self.subTest(status=status, missing=field):
                    case = self.report["cases"][0]
                    case["status"] = status
                    value = case.pop(field)
                    try:
                        errors, _, _ = VALIDATOR.validate(self.report)
                        self.assertIn(f"QA-01: missing {field}.", errors)
                    finally:
                        case[field] = value

    def test_blocked_and_not_tested_require_a_reason(self):
        case = self.report["cases"][2]
        case["reason"] = " "
        for status in ("blocked", "not_tested"):
            with self.subTest(status=status):
                case["status"] = status
                errors, _, _ = VALIDATOR.validate(self.report)
                self.assertIn("QA-03: missing reason.", errors)

    def test_duplicate_and_unknown_ids_and_uncovered_critical_requirement(self):
        self.report["requirements"].append({"id": "R-01", "critical": False})
        self.report["cases"][1]["requirements"] = ["R-01", "R-01", "R-99"]
        self.report["cases"][2]["id"] = "QA-01"
        errors, critical, _ = VALIDATOR.validate(self.report)
        self.assertIn("Duplicate requirement ID: R-01.", errors)
        self.assertIn("QA-02: duplicate requirement mapping.", errors)
        self.assertIn("QA-02: unknown requirement R-99.", errors)
        self.assertIn("Duplicate case ID: QA-01.", errors)
        self.assertIn("R-02: no mapped case.", errors)
        self.assertIn("R-02", critical)

    def test_criticality_accepts_explicit_unknown(self):
        self.report["requirements"][2]["critical"] = None
        result = self.run_cli(json.dumps(self.report), encoding="utf-8-sig")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("unknown criticality: R-03", result.stdout)

    def test_criticality_rejects_missing_and_numeric_values(self):
        requirement = self.report["requirements"][0]
        for fields in ({"id": "R-01"}, {"id": "R-01", "critical": 1}):
            with self.subTest(fields=fields):
                requirement.clear()
                requirement.update(fields)
                errors, _, _ = VALIDATOR.validate(self.report)
                self.assertIn("Requirement row 1: critical must be true, false, or null.", errors)

    def test_invalid_shape_is_reported_without_a_crash(self):
        self.assertIn("Root must be a JSON object.", VALIDATOR.validate([])[0])
        self.report["cases"][0]["status"] = ["pass"]
        errors, _, _ = VALIDATOR.validate(self.report)
        self.assertIn("QA-01: invalid status.", errors)

    def test_cli_rejects_malformed_json_duplicate_keys_and_non_json_constants(self):
        for fixture in ('{"cases":', '{"run_id": "first", "run_id": "second"}', '{"extra": NaN}'):
            with self.subTest(fixture=fixture):
                result = self.run_cli(fixture)
                self.assertEqual(result.returncode, 1)
                self.assertIn("Cannot read JSON report:", result.stderr)

    def run_cli(self, content, encoding="utf-8"):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "report.json"
            report.write_text(content, encoding=encoding)
            return subprocess.run(
                [sys.executable, "-B", str(SCRIPT), str(report)],
                capture_output=True,
                text=True,
                timeout=10,
            )


if __name__ == "__main__":
    unittest.main()
