#!/usr/bin/env python3
"""Unit tests for engineering-playbooks retained specialist capability."""

import os
import re
import unittest
from pathlib import Path

CAP_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = CAP_DIR / "SKILL.md"
REF_DIR = CAP_DIR / "references"
PROVENANCE = CAP_DIR / "provenance.yaml"

EMOJI_REGEX = re.compile(r"[\U00010000-\U0010ffff]|[\u2600-\u27bf]")
PIPE_TO_BASH_REGEX = re.compile(r"(?:curl|wget)\s+-[^\n|]*\|\s*(?:bash|sh|zsh)")


class TestEngineeringPlaybooks(unittest.TestCase):
    def test_frontmatter_valid(self):
        self.assertTrue(SKILL_MD.is_file())
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"))
        self.assertIsNotNone(re.search(r"^name:\s*engineering-playbooks\s*$", content, re.MULTILINE))
        self.assertIn("description:", content)

    def test_reference_modules_present(self):
        expected = [
            "playbooks/hillclimb.md",
            "playbooks/runtime-forensics.md",
            "playbooks/trace-forensics.md",
            "playbooks/perf-issue.md",
            "playbooks/bug-fix.md",
            "playbooks/babysit.md",
            "playbooks/shipping.md",
            "playbooks/session-pickup.md",
            "playbooks/pause-safely.md",
            "playbooks/opening-a-pr.md",
            "playbooks/subagent-driven-development.md",
            "playbooks/using-git-worktrees.md",
            "playbooks/finishing-a-development-branch.md",
            "techniques/blast-radius.md",
            "techniques/interrogate.md",
            "techniques/statechart.md",
            "techniques/verification-authoring.md",
            "techniques/cli-for-agent.md",
            "techniques/continual-learning.md",
            "techniques/prior-art-receipts.md",
            "review/pre-landing-checklist.md",
            "review/gate-integrity.md",
            "review/specialist-lenses.md",
            "review/receiving-code-review.md",
        ]
        for rel in expected:
            self.assertTrue((REF_DIR / rel).is_file(), f"Missing reference: {rel}")

    def test_provenance_maps_both_upstreams(self):
        text = PROVENANCE.read_text(encoding="utf-8")
        self.assertIn("cursor/plugins", text)
        self.assertIn("garrytan/gstack", text)
        self.assertIn("6e5454d3122958dd6a90e7299668a37cf2440ec3", text)
        self.assertIn("521e722436164211ede8e4e0e10539e390960cc8", text)
        self.assertIn("obra/superpowers", text)
        self.assertIn("522986dabe61efd8bee711a6ffe30df679cf6195", text)
        self.assertIn("ymcbzrgn/engineering-corpus", text)
        self.assertIn("532c228774ec7956580aae74bd62631aa590dde0", text)

    def test_zero_emojis_and_zero_pipe_to_bash(self):
        for root, _, files in os.walk(CAP_DIR):
            for fname in files:
                if fname.endswith((".md", ".yaml", ".py", ".sh")):
                    p = Path(root) / fname
                    txt = p.read_text(encoding="utf-8", errors="ignore")
                    self.assertEqual(EMOJI_REGEX.findall(txt), [], f"Emoji in {p}")
                    self.assertIsNone(PIPE_TO_BASH_REGEX.search(txt), f"Pipe-to-bash in {p}")

    def test_zero_broken_relative_links(self):
        link_re = re.compile(r"\[.*?\]\((?!https?://|mailto:|#)([^)]+)\)")
        for root, _, files in os.walk(CAP_DIR):
            for fname in files:
                if fname.endswith(".md"):
                    p = Path(root) / fname
                    clean = re.sub(r"```[\s\S]*?```", "", p.read_text(encoding="utf-8", errors="ignore"))
                    clean = re.sub(r"`[^`\n]*`", "", clean)
                    for m in link_re.finditer(clean):
                        target = m.group(1).split("#")[0].strip()
                        if target and target not in ("url", "path", "file"):
                            self.assertTrue((p.parent / target).resolve().exists(), f"Broken link in {p}: {target}")


if __name__ == "__main__":
    unittest.main()
