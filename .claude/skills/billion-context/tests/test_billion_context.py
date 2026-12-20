#!/usr/bin/env python3
"""
Regression test suite for billion-context retained specialist capability.
Verifies CLI command, SKILL.md contract, and zero emoji.
"""
import os
import re
import shutil
import unittest
from pathlib import Path

BILLION_CONTEXT_DIR = Path(__file__).parent.parent
SKILL_MD = BILLION_CONTEXT_DIR / "SKILL.md"

EMOJI_REGEX = re.compile(
    r"[\U0001F300-\U0001FAFF]|[\u26D4\u26A1\u2764\u2728\u2705\u274C\u2B50]"
)


class TestBillionContextCapability(unittest.TestCase):
    def test_skill_structure_and_frontmatter(self):
        self.assertTrue(SKILL_MD.is_file(), "billion-context SKILL.md must exist")
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"))
        self.assertIn("name: billion-context", content)
        self.assertIn("description:", content)

    def test_zero_emojis_in_pack(self):
        for root, _, files in os.walk(BILLION_CONTEXT_DIR):
            for fname in files:
                if fname.endswith(".md"):
                    p = Path(root) / fname
                    text = p.read_text(encoding="utf-8", errors="ignore")
                    matches = EMOJI_REGEX.findall(text)
                    self.assertEqual(matches, [], f"Emoji detected in {p}: {matches}")

    @unittest.skipUnless(shutil.which("bili"), "Optional bili CLI not installed in this environment")
    def test_bili_cli_installed(self):
        code = os.system("bili --version >/dev/null 2>&1")
        self.assertEqual(code, 0, "bili CLI must be executable")


if __name__ == "__main__":
    unittest.main()
