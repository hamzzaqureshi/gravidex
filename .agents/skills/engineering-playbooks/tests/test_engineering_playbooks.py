#!/usr/bin/env python3
"""Unit tests for engineering-playbooks retained specialist capability."""

import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

CAP_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = CAP_DIR / "SKILL.md"
REF_DIR = CAP_DIR / "references"
PROVENANCE = CAP_DIR / "provenance.yaml"
SCRIPTS_DIR = CAP_DIR / "scripts"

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
            "playbooks/figure-it-out.md",
            "techniques/benchmark-checklist.md",
            "techniques/show-me-your-work.md",
            "techniques/why-and-how.md",
            "techniques/reflect.md",
            "techniques/reframe.md",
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

    def test_provenance_includes_pickleboxer_epistemics(self):
        text = PROVENANCE.read_text(encoding="utf-8")
        self.assertIn("PickleBoxer/pstack", text)
        self.assertIn("01a302959b3b1645687ed8692d24945daf7b031a", text)

    def test_decision_log_script_sanitizes_and_appends(self):
        script = SCRIPTS_DIR / "decision-log.sh"
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "sub" / "decisions.tsv"
            for cell in ("=cmd", "+1", "-1", "@sum"):
                res = subprocess.run(
                    ["bash", str(script), str(log), "p", cell, "line1\nline2\tx", "ev", "ok"],
                    capture_output=True, text=True,
                )
                self.assertEqual(res.returncode, 0, res.stderr)
            lines = log.read_text(encoding="utf-8").splitlines()
            self.assertEqual(lines[0], "ts\tphase\tdecision\twhy\tevidence\tresult")
            self.assertEqual(len(lines), 5)
            for line, cell in zip(lines[1:], ("=cmd", "+1", "-1", "@sum")):
                cols = line.split("\t")
                self.assertEqual(len(cols), 6)
                self.assertEqual(cols[2], "'" + cell)
                self.assertEqual(cols[3], "line1 line2 x")
            bad = subprocess.run(["bash", str(script), "only-one-arg"], capture_output=True, text=True)
            self.assertNotEqual(bad.returncode, 0)

    def test_worktree_audit_script_syntax_and_run(self):
        script = SCRIPTS_DIR / "worktree-audit.sh"
        syntax = subprocess.run(["bash", "-n", str(script)], capture_output=True, text=True)
        self.assertEqual(syntax.returncode, 0, syntax.stderr)
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            repo.mkdir()
            env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t",
                       GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
            def git(*args):
                return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, env=env)
            self.assertEqual(git("init", "-q").returncode, 0)
            (repo / "f.txt").write_text("x\n", encoding="utf-8")
            git("add", "f.txt")
            self.assertEqual(git("commit", "-q", "-m", "init").returncode, 0)
            wt = Path(tmp) / "wt"
            self.assertEqual(git("worktree", "add", "-q", str(wt), "-b", "feature").returncode, 0)
            res = subprocess.run(["bash", str(script), "-b", "HEAD", str(repo)],
                                 capture_output=True, text=True, env=env)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("SIZE\tAGE\tMERGED\tDIRTY\tREMOTE\tPR\tBUCKET\tWORKTREE", res.stdout)
            self.assertIn(str(wt), res.stdout)

    def test_no_dangling_pstack_or_cursor_references(self):
        banned = [
            "claude-opus-5-5-xhigh-fast",
            "principle-guard-the-context-window",
            "principle-prove-it-works",
            "../references/bugbot-triage.md",
            "playbooks/autonomous-run.md",
            "in-your-own-words",
            "generalPurpose",
            "~/.cursor/projects/",
        ]
        for p in REF_DIR.rglob("*.md"):
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for token in banned:
                self.assertNotIn(token, txt, f"Dangling reference {token!r} in {p}")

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
