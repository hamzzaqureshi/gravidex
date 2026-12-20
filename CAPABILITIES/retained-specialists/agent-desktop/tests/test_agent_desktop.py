#!/usr/bin/env python3
"""Regression test suite for agent-desktop retained specialist capability.
Verifies CLI references, SKILL.md contract, platform guides, and zero emoji.
"""
import os
import re
import unittest
from pathlib import Path

DESKTOP_DIR = Path(__file__).parent.parent
SKILL_MD = DESKTOP_DIR / "SKILL.md"

EMOJI_REGEX = re.compile(
    r"[\U00010000-\U0010ffff]|[\u2600-\u27bf]"
)


class TestAgentDesktopCapability(unittest.TestCase):
    def test_skill_structure_and_frontmatter(self):
        self.assertTrue(SKILL_MD.is_file(), "agent-desktop SKILL.md must exist")
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"))
        self.assertIn("name: agent-desktop", content)
        self.assertIn("description:", content)

    def test_zero_emojis_in_pack(self):
        for root, _, files in os.walk(DESKTOP_DIR):
            for fname in files:
                if fname.endswith(".md"):
                    p = Path(root) / fname
                    text = p.read_text(encoding="utf-8", errors="ignore")
                    matches = EMOJI_REGEX.findall(text)
                    self.assertEqual(matches, [], f"Emoji detected in {p}: {matches}")

    def test_core_references_present(self):
        core_dir = DESKTOP_DIR / "references" / "core"
        self.assertTrue(core_dir.is_dir(), "core references directory must exist")
        expected_refs = [
            "commands-interaction.md",
            "commands-observation.md",
            "commands-system.md",
            "workflows.md",
        ]
        for ref in expected_refs:
            self.assertTrue((core_dir / ref).is_file(), f"Missing core reference: {ref}")

    def test_platform_guides_present(self):
        platforms_dir = DESKTOP_DIR / "references" / "platforms"
        self.assertTrue(platforms_dir.is_dir(), "platforms directory must exist")
        for plat in ["linux", "macos", "windows", "ffi"]:
            plat_dir = platforms_dir / plat
            self.assertTrue(plat_dir.is_dir(), f"Missing platform directory: {plat}")
            self.assertTrue((plat_dir / "README.md").is_file(), f"Missing README.md in {plat}")

    def test_provenance_present(self):
        prov = DESKTOP_DIR / "provenance.yaml"
        self.assertTrue(prov.is_file(), "provenance.yaml must exist")
        content = prov.read_text(encoding="utf-8")
        self.assertIn("id: agent-desktop", content)
        self.assertIn("vercel-labs/agent-desktop", content)


if __name__ == "__main__":
    unittest.main()
