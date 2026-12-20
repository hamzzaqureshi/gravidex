#!/usr/bin/env python3
"""Unit and empirical hook tests for runtime-guard retained specialist."""

import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

CAP_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = CAP_DIR / "scripts"
SKILL_MD = CAP_DIR / "SKILL.md"
PROVENANCE = CAP_DIR / "provenance.yaml"

EMOJI_REGEX = re.compile(r"[\U00010000-\U0010ffff]|[\u2600-\u27bf]")
PIPE_TO_BASH_REGEX = re.compile(r"(?:curl|wget)\s+-[^\n|]*\|\s*(?:bash|sh|zsh)")


class TestRuntimeGuard(unittest.TestCase):
    def test_frontmatter_and_provenance(self):
        content = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---"))
        self.assertIsNotNone(re.search(r"^name:\s*runtime-guard\s*$", content, re.MULTILINE))
        self.assertIn("description:", content)
        prov = PROVENANCE.read_text(encoding="utf-8")
        self.assertIn("garrytan/gstack", prov)
        self.assertIn("521e722436164211ede8e4e0e10539e390960cc8", prov)

    def test_scripts_present_and_executable(self):
        expected_exec = [
            "check-careful.sh",
            "check-freeze.sh",
            "freeze-state.sh",
            "hook-extract.sh",
            "gstack-state-root.sh",
            "gstack-lock.sh",
            "gstack-slug",
        ]
        for name in expected_exec:
            p = SCRIPTS_DIR / name
            self.assertTrue(p.is_file(), f"Missing script: {name}")
            self.assertTrue(os.access(p, os.X_OK), f"Script not executable: {name}")
        self.assertTrue((SCRIPTS_DIR / "mask-commit-message.awk").is_file())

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

    def test_check_careful_flags_destructive_command(self):
        payload = json.dumps({"tool_input": {"command": "rm -rf /var/data"}})
        res = subprocess.run(
            ["bash", str(SCRIPTS_DIR / "check-careful.sh")],
            input=payload,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        decision = data.get("hookSpecificOutput", {}).get("permissionDecision")
        self.assertIn(decision, ("ask", "deny"), f"Unexpected decision output: {res.stdout}")

    def test_check_careful_allows_safe_command(self):
        payload = json.dumps({"tool_input": {"command": "git status"}})
        res = subprocess.run(
            ["bash", str(SCRIPTS_DIR / "check-careful.sh")],
            input=payload,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        out = res.stdout.strip()
        if out:
            data = json.loads(out)
            decision = data.get("hookSpecificOutput", {}).get("permissionDecision")
            self.assertNotIn(decision, ("ask", "deny"), f"Safe command flagged: {out}")

    def test_check_freeze_enforces_boundary_and_clears(self):
        with tempfile.TemporaryDirectory() as tmp:
            state_dir = Path(tmp) / "state"
            allowed_dir = Path(tmp) / "allowed"
            outside_dir = Path(tmp) / "outside"
            allowed_dir.mkdir()
            outside_dir.mkdir()

            env = os.environ.copy()
            env["GSTACK_STATE_ROOT"] = str(state_dir)

            # Set freeze boundary
            r_set = subprocess.run(
                ["bash", str(SCRIPTS_DIR / "freeze-state.sh"), "set", str(allowed_dir)],
                env=env,
                capture_output=True,
                text=True,
                timeout=10,
            )
            self.assertEqual(r_set.returncode, 0, r_set.stderr + r_set.stdout)

            # Inside allowed dir -> allowed
            inside_payload = json.dumps({"tool_input": {"file_path": str(allowed_dir / "ok.py")}})
            r_in = subprocess.run(
                ["bash", str(SCRIPTS_DIR / "check-freeze.sh")],
                input=inside_payload,
                env=env,
                capture_output=True,
                text=True,
                timeout=10,
            )
            self.assertEqual(r_in.returncode, 0, r_in.stderr)
            if r_in.stdout.strip():
                self.assertNotEqual(
                    json.loads(r_in.stdout).get("hookSpecificOutput", {}).get("permissionDecision"),
                    "deny",
                )

            # Outside allowed dir -> denied
            outside_payload = json.dumps({"tool_input": {"file_path": str(outside_dir / "blocked.py")}})
            r_out = subprocess.run(
                ["bash", str(SCRIPTS_DIR / "check-freeze.sh")],
                input=outside_payload,
                env=env,
                capture_output=True,
                text=True,
                timeout=10,
            )
            self.assertEqual(r_out.returncode, 0, r_out.stderr)
            decision = json.loads(r_out.stdout).get("hookSpecificOutput", {}).get("permissionDecision")
            self.assertEqual(decision, "deny", f"Expected deny outside boundary, got: {r_out.stdout}")

            # Clear freeze boundary -> outside allowed again
            r_clr = subprocess.run(
                ["bash", str(SCRIPTS_DIR / "freeze-state.sh"), "clear"],
                env=env,
                capture_output=True,
                text=True,
                timeout=10,
            )
            self.assertEqual(r_clr.returncode, 0, r_clr.stderr + r_clr.stdout)

            r_after = subprocess.run(
                ["bash", str(SCRIPTS_DIR / "check-freeze.sh")],
                input=outside_payload,
                env=env,
                capture_output=True,
                text=True,
                timeout=10,
            )
            self.assertEqual(r_after.returncode, 0, r_after.stderr)
            if r_after.stdout.strip():
                self.assertNotEqual(
                    json.loads(r_after.stdout).get("hookSpecificOutput", {}).get("permissionDecision"),
                    "deny",
                )


if __name__ == "__main__":
    unittest.main()
