# Contributing to GraviDex

Thank you for your help with GraviDex. This project ships a modular capability library for Google Antigravity IDE, OpenCode, and Claude Code.

---

## Core Rules

1. **Zero runtime dependencies.** Use only the Python standard library and POSIX shell in core scripts.
2. **Progressive disclosure.** Keep `SKILL.md` short and clear. Put long guides in `references/`.
3. **Put scripts in `scripts/`.** Do not name a folder `bin/` inside a capability. `package.py` excludes `bin/`.
4. **No emojis.** Do not put emojis in code, tests, docs, or commit messages.
5. **No broken links.** Check all local relative markdown links before you commit.
6. **No pipe-to-shell commands.** Do not write `curl ... | bash` or `wget ... | sh` in code or docs.
7. **Full test pass.** Run all checks and make sure exit code is 0 before you open a pull request.

---

## Directory Layout for a New Capability

Put consolidated multi-source packs under `CAPABILITIES/curated/`. Put focused single-purpose tools under `CAPABILITIES/retained-specialists/`.

```text
CAPABILITIES/<tier>/<skill-name>/
├── SKILL.md             # Required: short entrypoint with YAML frontmatter
├── provenance.yaml      # Required: upstream repo, 40-char commit SHA, and license
├── references/          # Optional: detailed guides loaded on demand
├── scripts/             # Optional: zero-dependency Python or POSIX shell tools
└── tests/               # Required: unittest suite named test_<skill_name>.py
```

---

## Add a Capability

1. Create the directory structure:

   ```bash
   mkdir -p CAPABILITIES/retained-specialists/<skill-name>/{references,scripts,tests}
   ```

2. Write `SKILL.md` with single-line quoted `description` frontmatter:

   ```markdown
   ---
   name: <skill-name>
   description: "Short description of the tool and when to activate it."
   license: MIT
   ---
   ```

3. Write `provenance.yaml` with the exact upstream commit SHA and license.

4. Add unit tests in `tests/test_<skill_name>.py` using Python `unittest`. Guard optional external binaries with `unittest.skipUnless(shutil.which(...))` so CI passes cleanly.

5. Register the capability in these files:
   - `CAPABILITIES/capability-registry.yaml` (assign one of the 7 domains)
   - `TESTS/capability-tests/test_capabilities.py`
   - `test_all.py`
   - `install.py` and `install.sh`
   - `package.py`
   - `README.md`

6. Check your documentation prose with the STE linter:

   ```bash
   python3 -B CAPABILITIES/retained-specialists/asd-ste100/scripts/ste_lint.py README.md
   ```

---

## Synchronize and Check

Run these commands after every edit:

```bash
python3 -B scripts/sync-skills.py --capabilities --prune
python3 -B scripts/validate.py --capabilities
python3 -B package.py
python3 -B test_all.py
```

Check for zero errors, zero ID collisions, and 100% test pass rate before you commit.

---

## Commit Format

Use conventional commits without emojis:

```text
<type>: <short imperative summary>
```

Allowed types: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `perf`, `ci`.
