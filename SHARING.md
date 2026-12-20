# Share GraviDex

Use any of the four methods below to share GraviDex with teammates or other developers.

---

## Method 1: Send the ZIP Archive

Run the packager to build fresh release archives in `dist/`:

```bash
python3 -B package.py
```

Send `dist/gravidex.zip` to the recipient. Give them these steps:

1. Unzip `gravidex.zip` into a folder.
2. Open a terminal inside that folder.
3. Run the installer for their OS:

   ```bash
   # Linux or macOS
   ./install.sh

   # Windows, Linux, or macOS
   python3 install.py
   ```

4. Choose a target harness (`Antigravity`, `Claude Code`, or `OpenCode`) and a bundle.

---

## Method 2: Clone from GitHub

The public repository is at [https://github.com/hamzzaqureshi/gravidex](https://github.com/hamzzaqureshi/gravidex).

```bash
git clone https://github.com/hamzzaqureshi/gravidex.git
cd gravidex
./install.sh
```

Install one domain bundle instead of all 32 capabilities:

```bash
./install.sh --bundle engineering --global
./install.sh --bundle safety-qa --global
./install.sh --bundle ml-research --global
./install.sh --bundle automation --global
./install.sh --bundle web-research --global
./install.sh --bundle design --global
./install.sh --bundle docs-meta --global
```

Add GraviDex to an existing project as a Git submodule:

```bash
git submodule add https://github.com/hamzzaqureshi/gravidex.git .agents/skills
```

---

## Method 3: Download and Inspect the Installer

Do not pipe remote scripts straight into a shell. Download `install.sh` first, inspect it, and then run it:

```bash
curl -fsSL https://raw.githubusercontent.com/hamzzaqureshi/gravidex/main/install.sh -o ./gravidex-install.sh
less ./gravidex-install.sh
bash ./gravidex-install.sh --global
rm -f ./gravidex-install.sh
```

Pass `--bundle <name>` or `--skills <list>` to install a subset.

---

## Method 4: Antigravity Plugin Drop-In

`python3 -B package.py` creates `dist/gravidex-pack/` with a `plugin.json` manifest.

Copy `dist/gravidex-pack/` to one of these directories:

- **Global:** `~/.gemini/config/plugins/gravidex-pack/`
- **Project:** `<project-root>/.agents/plugins/gravidex-pack/`

Restart Antigravity IDE to load all 32 capabilities.
