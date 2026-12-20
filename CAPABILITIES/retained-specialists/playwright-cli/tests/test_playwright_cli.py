#!/usr/bin/env python3
"""Regression test suite for playwright-cli retained specialist capability.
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


class TestPlaywrightCliCapability(unittest.TestCase):
    def test_skill_structure_and_frontmatter(self):
        self.assertTrue(SKILL_MD.is_file(), "playwright-cli SKILL.md must exist")
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"))
        self.assertIn("name: playwright-cli", content)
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
        ref_dir = CAP_DIR / "references"
        self.assertTrue(ref_dir.is_dir(), "references directory must exist")
        expected = [
            "element-attributes.md",
            "playwright-tests.md",
            "request-mocking.md",
            "running-code.md",
            "session-management.md",
            "test-generation.md",
            "tracing.md",
            "video-recording.md",
        ]
        for ref in expected:
            self.assertTrue((ref_dir / ref).is_file(), f"Missing reference: {ref}")

    def test_provenance_present(self):
        prov = CAP_DIR / "provenance.yaml"
        self.assertTrue(prov.is_file(), "provenance.yaml must exist")
        content = prov.read_text(encoding="utf-8")
        self.assertIn("id: playwright-cli", content)
        self.assertIn("microsoft/playwright-cli", content)


if __name__ == "__main__":
    unittest.main()
