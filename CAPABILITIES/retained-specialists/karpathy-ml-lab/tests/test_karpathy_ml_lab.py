#!/usr/bin/env python3
"""Unit tests for karpathy-ml-lab retained specialist capability."""

import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CAP_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = CAP_DIR / "SKILL.md"
REF_DIR = CAP_DIR / "references"
PROVENANCE = CAP_DIR / "provenance.yaml"
LEDGER_CLI = CAP_DIR / "scripts" / "experiment_ledger.py"

EMOJI_REGEX = re.compile(r"[\U00010000-\U0010ffff]|[\u2600-\u27bf]")
PIPE_TO_BASH_REGEX = re.compile(r"(?:curl|wget)\s+-[^\n|]*\|\s*(?:bash|sh|zsh)")


class TestKarpathyMlLab(unittest.TestCase):
    def test_frontmatter_and_provenance(self):
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"))
        self.assertIsNotNone(re.search(r"^name:\s*karpathy-ml-lab\s*$", content, re.MULTILINE))
        self.assertIn("description:", content)
        prov = PROVENANCE.read_text(encoding="utf-8")
        for repo in [
            "karpathy/autoresearch",
            "karpathy/nanochat",
            "karpathy/nanoGPT",
            "karpathy/llm.c",
            "karpathy/micrograd",
            "karpathy/llm-council",
            "karpathy/rendergit",
        ]:
            self.assertIn(repo, prov)

    def test_references_present(self):
        for rel in [
            "autoresearch-loop.md",
            "nanochat-and-nanogpt.md",
            "llmc-and-micrograd.md",
            "llm-tools-council-rendergit.md",
        ]:
            self.assertTrue((REF_DIR / rel).is_file(), f"Missing ref: {rel}")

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

    def test_experiment_ledger_cli_workflow(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "results.tsv"
            r1 = subprocess.run([sys.executable, "-B", str(LEDGER_CLI), "init", str(ledger)], capture_output=True, text=True)
            self.assertEqual(r1.returncode, 0, r1.stderr)

            rows = [
                ("a1b2c3d", "0.997900", "44.0", "keep", "baseline"),
                ("b2c3d4e", "0.993200", "44.2", "keep", "increase LR to 0.04"),
                ("c3d4e5f", "1.005000", "44.0", "discard", "switch to GeLU"),
                ("d4e5f6g", "0.000000", "0.0", "crash", "OOM on width double"),
            ]
            for commit, bpb, mem, status, desc in rows:
                r = subprocess.run(
                    [
                        sys.executable, "-B", str(LEDGER_CLI), "log", str(ledger),
                        "--commit", commit, "--val-bpb", bpb, "--memory-gb", mem,
                        "--status", status, "--description", desc,
                    ],
                    capture_output=True, text=True,
                )
                self.assertEqual(r.returncode, 0, r.stderr)

            rs = subprocess.run([sys.executable, "-B", str(LEDGER_CLI), "summary", str(ledger)], capture_output=True, text=True)
            self.assertEqual(rs.returncode, 0, rs.stderr)
            self.assertIn("Total experiments: 4", rs.stdout)
            self.assertIn("Keep: 2 | Discard: 1 | Crash: 1", rs.stdout)
            self.assertIn("Peak memory (GB): 44.2", rs.stdout)
            self.assertIn("b2c3d4e val_bpb=0.993200", rs.stdout)


if __name__ == "__main__":
    unittest.main()
