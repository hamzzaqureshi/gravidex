#!/usr/bin/env python3
"""Unit tests for Elephant-Goldfish Model (EGM) Retained Specialist capability."""

import os
import re
import unittest
from pathlib import Path

EGM_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = EGM_DIR / "SKILL.md"
REFERENCES_DIR = EGM_DIR / "references"
PROVENANCE_FILE = EGM_DIR / "provenance.yaml"

EMOJI_REGEX = re.compile(
    r"[\U0001F300-\U0001FAFF]|[\u26D4\u26A1\u2764\u2728\u2705\u274C\u2B50\u2753\u27A1]"
)

EXPECTED_SKILLS = [
    "egm-bootstrap",
    "egm-brainstorm",
    "egm-draft",
    "egm-drift-report",
    "egm-resolve",
    "egm-review",
    "egm-review-loop",
]

EXPECTED_AGENTS = [
    "bootstrap_orchestrator.md",
    "codebase_details.md",
    "comprehension.md",
    "design_critic.md",
    "implementation_readiness.md",
    "inventive_catalyst.md",
    "structural.md",
    "style.md",
    "synthesizer.md",
    "zoom_out.md",
]


class TestEGM(unittest.TestCase):
    """Test suite verifying EGM capability structure and compliance."""

    def test_skill_md_exists_and_valid_frontmatter(self):
        """Verify SKILL.md has valid name and description."""
        self.assertTrue(SKILL_MD.is_file(), "SKILL.md must exist in egm capability")
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"), "SKILL.md must begin with YAML frontmatter")
        match = re.search(r"^name:\s*egm\s*$", content, re.MULTILINE)
        self.assertIsNotNone(match, "Frontmatter 'name' must be 'egm'")
        desc_match = re.search(r"^description:\s*(.+)$", content, re.MULTILINE)
        self.assertIsNotNone(desc_match, "Frontmatter 'description' must be present")

    def test_core_roles_documented(self):
        """Verify core roles (Elephant, Goldfish, Human) are documented in SKILL.md."""
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("The Elephant", content)
        self.assertIn("The Goldfish", content)
        self.assertIn("Artifact-First Delivery", content)

    def test_skills_and_agents_in_references(self):
        """Verify all 7 skills and 10 agent personas exist in references."""
        skills_dir = REFERENCES_DIR / "skills"
        agents_dir = REFERENCES_DIR / "agents"

        for s in EXPECTED_SKILLS:
            skill_file = skills_dir / s / "SKILL.md"
            self.assertTrue(skill_file.is_file(), f"Missing EGM skill: {s}")

        for a in EXPECTED_AGENTS:
            agent_file = agents_dir / a
            self.assertTrue(agent_file.is_file(), f"Missing reviewer persona: {a}")

    def test_provenance_validity(self):
        """Verify provenance.yaml exists and maps to upstream source."""
        self.assertTrue(PROVENANCE_FILE.is_file(), "provenance.yaml must exist")
        content = PROVENANCE_FILE.read_text(encoding="utf-8")
        self.assertIn("google/elephant-goldfish-model", content)
        self.assertIn("e9e1f06aa4e26e95cd4ed37210a0632202c429e9", content)

    def test_zero_emojis_in_capability(self):
        """Verify strict zero-emoji compliance across all capability files."""
        for root, _, files in os.walk(EGM_DIR):
            for f in files:
                if f.endswith((".md", ".py", ".yaml", ".json", ".sh")):
                    p = Path(root) / f
                    text = p.read_text(encoding="utf-8", errors="ignore")
                    match = EMOJI_REGEX.search(text)
                    self.assertIsNone(match, f"Forbidden emoji character detected in {p}")


if __name__ == "__main__":
    unittest.main()

