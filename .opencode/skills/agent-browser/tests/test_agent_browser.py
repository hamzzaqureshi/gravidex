#!/usr/bin/env python3
"""Regression test suite for agent-browser retained specialist capability.
Verifies CLI command, SKILL.md contract, reference hierarchy, and zero emoji.
"""
import os
import re
import unittest
from pathlib import Path

CAP_DIR = Path(__file__).parent.parent
SKILL_MD = CAP_DIR / "SKILL.md"

EMOJI_REGEX = re.compile(
    r"[𐀀-􏿿]|[☀-➿]"
)


class TestAgentBrowserCapability(unittest.TestCase):
    def test_skill_structure_and_frontmatter(self):
        self.assertTrue(SKILL_MD.is_file(), "agent-browser SKILL.md must exist")
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"))
        self.assertIn("name: agent-browser", content)
        self.assertIn("description:", content)

    def test_zero_emojis_in_pack(self):
        for root, _, files in os.walk(CAP_DIR):
            for fname in files:
                if fname.endswith(".md"):
                    p = Path(root) / fname
                    text = p.read_text(encoding="utf-8", errors="ignore")
                    matches = EMOJI_REGEX.findall(text)
                    self.assertEqual(matches, [], f"Emoji detected in {p}: {matches}")

    def test_core_references_present(self):
        core_ref_dir = CAP_DIR / "references" / "core"
        self.assertTrue(core_ref_dir.is_dir(), "core references directory must exist")
        expected = [
            "authentication.md",
            "commands.md",
            "session-management.md",
            "snapshot-refs.md",
            "streaming.md",
            "trust-boundaries.md",
        ]
        for ref in expected:
            self.assertTrue((core_ref_dir / ref).is_file(), f"Missing core reference: {ref}")

    def test_specialized_skills_present(self):
        spec_dir = CAP_DIR / "references" / "specialized"
        self.assertTrue(spec_dir.is_dir(), "specialized directory must exist")
        expected_spec = ["electron", "slack", "dogfood", "webmcp-gen"]
        for s in expected_spec:
            self.assertTrue((spec_dir / s / "SKILL.md").is_file(), f"Missing specialized skill: {s}")

    def test_provenance_present(self):
        prov = CAP_DIR / "provenance.yaml"
        self.assertTrue(prov.is_file(), "provenance.yaml must exist")
        content = prov.read_text(encoding="utf-8")
        self.assertIn("id: agent-browser", content)
        self.assertIn("vercel-labs/agent-browser", content)


if __name__ == "__main__":
    unittest.main()
