import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "octfis-functional-qa"


class SkillPackageTests(unittest.TestCase):
    def test_skill_name_matches_installable_directory(self):
        content = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        _, metadata, body = content.split("---\n", 2)
        self.assertIn(f"name: {SKILL.name}", metadata.splitlines())
        description = re.search(r"^description: (.+)$", metadata, re.MULTILINE)
        self.assertIsNotNone(description)
        self.assertLessEqual(len(description.group(1)), 1024)
        self.assertTrue(body.strip())

    def test_package_references_resolve_inside_skill(self):
        for document in SKILL.rglob("*.md"):
            content = document.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", content):
                if "://" in target or target.startswith("#"):
                    continue
                with self.subTest(document=document.name, target=target):
                    path = (document.parent / target.split("#", 1)[0]).resolve()
                    self.assertTrue(path.is_relative_to(SKILL))
                    self.assertTrue(path.is_file())
