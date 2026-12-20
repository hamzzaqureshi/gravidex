#!/usr/bin/env python3
"""Unit tests for Real Engineering Retained Specialist capability."""

import os
import re
import unittest
from pathlib import Path

REAL_ENG_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = REAL_ENG_DIR / "SKILL.md"
REFERENCES_DIR = REAL_ENG_DIR / "references"
PROVENANCE_FILE = REAL_ENG_DIR / "provenance.yaml"

EMOJI_REGEX = re.compile(
    r"[\U0001F300-\U0001FAFF]|[\u26D4\u26A1\u2764\u2728\u2705\u274C\u2B50\u2753\u27A1]"
)

EXPECTED_ENGINEERING = [
    "ask-matt",
    "code-review",
    "codebase-design",
    "diagnosing-bugs",
    "domain-modeling",
    "grill-with-docs",
    "implement",
    "implement-spec",
    "improve-codebase-architecture",
    "pr",
    "prototype",
    "research",
    "retro",
    "setup-matt-pocock-skills",
    "tdd",
    "to-spec",
    "to-tickets",
    "triage",
    "wayfinder",
    "wizard",
]

EXPECTED_PRODUCTIVITY = [
    "grill-me",
    "grilling",
    "handoff",
    "teach",
    "to-questionnaire",
    "wait-what",
    "writing-for-agents",
]

EXPECTED_IN_PROGRESS = [
    "claude-handoff",
    "ea",
    "loop-me",
    "perfect-docs",
    "setup-ts-deep-modules",
    "software-factory",
    "writing-beats",
    "writing-fragments",
    "writing-shape",
]

EXPECTED_MISC = [
    "git-guardrails-claude-code",
    "migrate-to-shoehorn",
    "scaffold-exercises",
]


class TestRealEngineering(unittest.TestCase):
    """Test suite verifying Real Engineering capability structure and compliance."""

    def test_skill_md_exists_and_valid_frontmatter(self):
        """Verify SKILL.md has valid name and description."""
        self.assertTrue(SKILL_MD.is_file(), "SKILL.md must exist in real-engineering capability")
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"), "SKILL.md must begin with YAML frontmatter")
        match = re.search(r"^name:\s*real-engineering\s*$", content, re.MULTILINE)
        self.assertIsNotNone(match, "Frontmatter 'name' must be 'real-engineering'")
        desc_match = re.search(r"^description:\s*(.+)$", content, re.MULTILINE)
        self.assertIsNotNone(desc_match, "Frontmatter 'description' must be present")

    def test_four_failure_modes_presence(self):
        """Verify the 4 failure mode solutions are documented in SKILL.md."""
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("1. **Misalignment", content)
        self.assertIn("2. **Verbosity", content)
        self.assertIn("3. **Broken Code", content)
        self.assertIn("4. **Architectural Entropy", content)

    def test_complete_39_skills_in_references(self):
        """Verify all 39 skills exist with SKILL.md in references directory."""
        eng_dir = REFERENCES_DIR / "engineering"
        prod_dir = REFERENCES_DIR / "productivity"
        inp_dir = REFERENCES_DIR / "in-progress"
        misc_dir = REFERENCES_DIR / "misc"

        for s in EXPECTED_ENGINEERING:
            skill_file = eng_dir / s / "SKILL.md"
            self.assertTrue(skill_file.is_file(), f"Missing engineering skill: {s}")

        for s in EXPECTED_PRODUCTIVITY:
            skill_file = prod_dir / s / "SKILL.md"
            self.assertTrue(skill_file.is_file(), f"Missing productivity skill: {s}")

        for s in EXPECTED_IN_PROGRESS:
            skill_file = inp_dir / s / "SKILL.md"
            self.assertTrue(skill_file.is_file(), f"Missing in-progress skill: {s}")

        for s in EXPECTED_MISC:
            skill_file = misc_dir / s / "SKILL.md"
            self.assertTrue(skill_file.is_file(), f"Missing misc skill: {s}")

        total_count = len(EXPECTED_ENGINEERING) + len(EXPECTED_PRODUCTIVITY) + len(EXPECTED_IN_PROGRESS) + len(EXPECTED_MISC)
        self.assertEqual(total_count, 39, "Expected exactly 39 skills across references")

    def test_provenance_validity(self):
        """Verify provenance.yaml exists and maps to upstream source."""
        self.assertTrue(PROVENANCE_FILE.is_file(), "provenance.yaml must exist")
        content = PROVENANCE_FILE.read_text(encoding="utf-8")
        self.assertIn("mattpocock/skills", content)
        self.assertIn("6634aff3416b6cd9cc6ac825ab68349096ff35eb", content)

    def test_zero_emojis_in_capability(self):
        """Verify strict zero-emoji compliance across all capability files."""
        for root, _, files in os.walk(REAL_ENG_DIR):
            for f in files:
                if f.endswith((".md", ".py", ".yaml", ".json", ".sh")):
                    p = Path(root) / f
                    text = p.read_text(encoding="utf-8", errors="ignore")
                    match = EMOJI_REGEX.search(text)
                    self.assertIsNone(match, f"Forbidden emoji character detected in {p}")


if __name__ == "__main__":
    unittest.main()

