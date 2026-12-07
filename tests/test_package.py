import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL_DOCUMENTS = (
    ROOT / "SKILL.md",
    *sorted((ROOT / "assets").rglob("*.md")),
    *sorted((ROOT / "references").rglob("*.md")),
)
PACKAGE_DIRECTORIES = {"assets", "references", "scripts"}


class SkillPackageTests(unittest.TestCase):
    def test_root_skill_declares_the_installable_name(self):
        content = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        _, metadata, body = content.split("---\n", 2)
        self.assertIn("name: octfis-functional-qa", metadata.splitlines())
        description = re.search(r"^description: (.+)$", metadata, re.MULTILINE)
        self.assertIsNotNone(description)
        self.assertLessEqual(len(description.group(1)), 1024)
        self.assertTrue(body.strip())

    def test_package_references_resolve_inside_skill(self):
        for document in SKILL_DOCUMENTS:
            content = document.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", content):
                if "://" in target or target.startswith("#"):
                    continue
                with self.subTest(document=document.name, target=target):
                    path = (document.parent / target.split("#", 1)[0]).resolve()
                    relative = path.relative_to(ROOT)
                    self.assertIn(relative.parts[0], PACKAGE_DIRECTORIES | {"SKILL.md"})
                    self.assertTrue(path.is_file())

    def test_distribution_includes_installable_files_only(self):
        expected = {
            *SKILL_DOCUMENTS, ROOT / "LICENSE",
            ROOT / "scripts" / "check_run.py", ROOT / "scripts" / "validate_report.py",
        }
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "dist" / "skill.zip"
            command = [sys.executable, "-B", str(ROOT / "tools" / "build_skill.py"), str(destination)]
            subprocess.run(command, check=True, capture_output=True, timeout=10)
            with ZipFile(destination) as archive:
                members = {
                    f"octfis-functional-qa/{path.relative_to(ROOT).as_posix()}": path
                    for path in expected
                }
                self.assertCountEqual(archive.namelist(), members)
                for member, path in members.items():
                    self.assertEqual(archive.read(member), path.read_bytes().replace(b"\r\n", b"\n"))
            original = destination.read_bytes()
            duplicate = subprocess.run(command, capture_output=True, timeout=10)
            self.assertNotEqual(duplicate.returncode, 0)
            self.assertEqual(destination.read_bytes(), original)

            source = Path(temporary) / "copy"
            for path in expected | {ROOT / "tools" / "build_skill.py", ROOT / "tools" / "skill-files.txt"}:
                copy = source / path.relative_to(ROOT)
                copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, copy)
            (source / "assets" / "unpublished-draft.md").write_text("Fictional draft.", encoding="utf-8")
            other = Path(temporary) / "other.zip"
            subprocess.run(
                [sys.executable, "-B", str(source / "tools" / "build_skill.py"), str(other)],
                check=True, capture_output=True, timeout=10,
            )
            self.assertEqual(other.read_bytes(), original)
