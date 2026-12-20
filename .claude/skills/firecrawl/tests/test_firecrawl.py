#!/usr/bin/env python3
"""
Regression test suite for Firecrawl retained specialist capability.
Verifies CLI command, SKILL.md contract, reference hierarchy, and zero emoji.
"""
import os
import re
import shutil
import unittest
from pathlib import Path

FIRECRAWL_DIR = Path(__file__).parent.parent
SKILL_MD = FIRECRAWL_DIR / "SKILL.md"

EMOJI_REGEX = re.compile(
    r"[\U0001F300-\U0001FAFF]|[\u26D4\u26A1\u2764\u2728\u2705\u274C\u2B50]"
)


class TestFirecrawlCapability(unittest.TestCase):
    def test_skill_structure_and_frontmatter(self):
        self.assertTrue(SKILL_MD.is_file(), "firecrawl SKILL.md must exist")
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"))
        self.assertIn("name: firecrawl", content)
        self.assertIn("description:", content)

    def test_zero_emojis_in_firecrawl_pack(self):
        for root, _, files in os.walk(FIRECRAWL_DIR):
            for fname in files:
                if fname.endswith(".md"):
                    p = Path(root) / fname
                    text = p.read_text(encoding="utf-8", errors="ignore")
                    matches = EMOJI_REGEX.findall(text)
                    self.assertEqual(matches, [], f"Emoji detected in {p}: {matches}")

    def test_core_references_and_indexes_present(self):
        ref_dir = FIRECRAWL_DIR / "references"
        self.assertTrue(ref_dir.is_dir(), "references directory must exist")
        expected_indexes = [
            "firecrawl-search",
            "firecrawl-scrape",
            "firecrawl-developer-index",
            "firecrawl-research-index",
            "firecrawl-crawl",
            "firecrawl-agent",
        ]
        for idx in expected_indexes:
            self.assertTrue((ref_dir / idx).is_dir(), f"Missing sub-capability index: {idx}")

    @unittest.skipUnless(shutil.which("firecrawl"), "Optional firecrawl CLI not installed in this environment")
    def test_firecrawl_cli_installed(self):
        code = os.system("firecrawl --version >/dev/null 2>&1")
        self.assertEqual(code, 0, "firecrawl CLI must be executable")


if __name__ == "__main__":
    unittest.main()
