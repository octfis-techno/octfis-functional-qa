import re
import unittest
from pathlib import Path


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
