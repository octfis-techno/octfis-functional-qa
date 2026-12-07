import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_run.py"
EXAMPLE = ROOT / "examples" / "contract-run"


class CheckRunTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.work = Path(self.directory.name)
        self.contract = self.load("contract.json")
        self.report = self.load("report.json")
        self.checkpoint = self.load("checkpoint.json")
        self.in_progress = self.load("in-progress.json")

    @staticmethod
    def load(filename):
        return json.loads((EXAMPLE / filename).read_text(encoding="utf-8"))

    def write(self, name, value):
        path = self.work / name
        path.write_text(json.dumps(value), encoding="utf-8")
        return str(path)

    def invoke(self, *args):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), *args],
            capture_output=True, text=True, encoding="utf-8", timeout=10,
        )

    def validate(self, *options):
        return self.invoke(
            "validate", self.write("contract.json", self.contract),
            self.write("report.json", self.report), *options,
        )

    def authorize(self, prior):
        return self.invoke(
            "checkpoint", self.write("contract.json", self.contract),
            self.write("checkpoint.json", self.checkpoint),
            "--previous-report", self.write("previous.json", prior),
        )

    def test_valid_report_renders_same_results_without_overwrite(self):
        markdown = self.work / "report.md"
        result = self.validate("--markdown", str(markdown), "--require-ready")
        self.assertEqual(result.returncode, 0, result.stderr)
        document = markdown.read_text(encoding="utf-8")
        self.assertIn("pass 3, fail 0, blocked 0, not_tested 0", document)
        self.assertTrue(all(case["id"] in document for case in self.report["cases"]))
        self.assertEqual(self.validate("--markdown", str(markdown)).returncode, 1)
        self.assertEqual(markdown.read_text(encoding="utf-8"), document)

    def test_cannot_drop_approved_requirement_or_substitute_one(self):
        self.report["cases"].pop()
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("Approved requirements missing from the case matrix: VIS-R03", result.stderr)
        self.report["cases"][0]["requirements"] = ["UNAPPROVED"]
        self.assertIn("unapproved requirement", self.validate().stderr)

    def test_pass_cannot_contradict_a_recorded_comparison(self):
        self.report["cases"][0]["checks"][0]["observed"] = "No validation"
        self.assertIn("verdict contradicts", self.validate().stderr)
        self.report["cases"][0]["status"] = "fail"
        self.assertEqual(self.validate().returncode, 0)
        self.assertEqual(self.validate("--require-ready").returncode, 2)

    def test_plan_cannot_report_execution(self):
        self.contract["mode"] = self.report["mode"] = "plan_only"
        self.contract["allowed_writes"] = []
        for field in ("preflight", "evidence", "write_log"):
            self.report.pop(field)
        self.assertIn("executed verdict requires", self.validate().stderr)
        for case in self.report["cases"]:
            case["status"] = "not_tested"
            case["reason"] = "Plan-only case."
            case.pop("checks")
        self.assertEqual(self.validate().returncode, 0)
        self.assertEqual(self.validate("--require-ready").returncode, 2)

    def test_intake_accepts_missing_requirements_without_executed_results(self):
        self.contract = {
            "version": 1, "run_id": "INTAKE", "mode": "intake",
            "requirements_revision": "pending", "requirements": [],
        }
        self.report = {key: value for key, value in self.contract.items() if key != "requirements"}
        self.report.update(cases=[], open_questions=["Supply the approved Visit requirement."])
        result = self.validate("--require-ready")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Supply the approved Visit requirement.", result.stdout)

    def test_missing_and_outside_evidence_paths_fail(self):
        row = self.report["evidence"][0]
        row["kind"] = "artifact"
        for path in ("missing.txt", "../outside.txt", "https://example.invalid/file", "C:/outside.txt"):
            with self.subTest(path=path):
                row["path"] = path
                self.assertEqual(self.validate().returncode, 1)
        row["path"] = "redacted.txt"
        (self.work / "redacted.txt").write_text("Fictional redacted observation.", encoding="utf-8")
        self.assertEqual(self.validate().returncode, 0)

    def test_wrong_evidence_fixture_cannot_support_a_case(self):
        self.contract["target"]["fixture_ids"].append("DEMO-OTHER")
        self.report["preflight"]["fixture_ids"].append("DEMO-OTHER")
        self.report["evidence"].append({
            **self.report["evidence"][0], "id": "OTHER-EVIDENCE", "fixture_id": "DEMO-OTHER",
        })
        self.report["cases"][0]["checks"][0]["evidence"] = ["OTHER-EVIDENCE"]
        self.assertIn("different case fixture", self.validate().stderr)

    def test_requires_reconciliation_for_uncertain_write_and_unknown_priority(self):
        self.report["write_log"][1]["outcome"] = "uncertain"
        self.contract["requirements"][0]["critical"] = None
        result = self.validate("--require-ready")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Write VIS-W02 remains uncertain.", result.stdout)
        self.assertIn("has unknown criticality", result.stdout)

    def test_execution_with_no_executed_verdict_cannot_be_ready(self):
        for requirement in self.contract["requirements"]:
            requirement["critical"] = False
        for case in self.report["cases"]:
            case["status"] = "blocked"
            case["reason"] = "Fixture unavailable."
            case.pop("checks")
        self.report["write_log"] = []
        result = self.validate("--require-ready")
        self.assertEqual(result.returncode, 2)
        self.assertIn("No case has an executed verdict", result.stdout)

    def test_checkpoint_matches_only_approved_scope_and_first_attempt(self):
        self.assertEqual(self.authorize(self.in_progress).returncode, 0)
        for key, wrong in {
            "url": "http://127.0.0.1:8766/other-module.html", "organization_id": "Wrong tenant",
            "role": "Other role", "fixture_id": "Wrong record", "action": "Send notification",
            "id": "UNKNOWN",
        }.items():
            with self.subTest(field=key):
                approved = self.checkpoint[key]
                self.checkpoint[key] = wrong
                try:
                    self.assertEqual(self.authorize(self.in_progress).returncode, 1)
                finally:
                    self.checkpoint[key] = approved
        self.report["write_log"][0]["outcome"] = "uncertain"
        result = self.authorize(self.report)
        self.assertEqual(result.returncode, 1)
        self.assertIn("already attempted", result.stderr)
        earlier = self.report["write_log"].pop(0)
        later = self.report["write_log"].pop()
        self.report["write_log"].append(earlier)
        self.checkpoint = {key: later[key] for key in self.checkpoint}
        self.assertIn("earlier write on this fixture is uncertain", self.authorize(self.report).stderr)

    def test_report_rejects_duplicate_write_attempt(self):
        self.report["write_log"].append(copy.deepcopy(self.report["write_log"][0]))
        self.assertIn("Duplicate ID in write log", self.validate().stderr)
