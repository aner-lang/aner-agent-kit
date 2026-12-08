# Aner agent kit

Use Codex, Claude Code or OpenCode to write, translate and check native Aner programs for data analysis. This repository contains an offline language skill, a searchable API reference and six working analyses with Python comparisons.

## Start a project

Install the matching native runtime and check its identity in the terminal where you start your coding agent. This kit supports **Aner 0.1.3**. [Get Aner](https://anerlang.org/downloads)

```sh
aner --version
git clone https://github.com/aner-lang/aner-agent-kit.git
cd aner-agent-kit
mkdir -p ../my-study
python3 install.py install --project ../my-study --agent codex --agent claude --agent opencode
cd ../my-study
```

Keep the `--agent` flags for the clients you use. For an existing application, pass its directory to `--project`. On Windows, use `py -3` for Python. Open the application in your client or launch `codex`, `claude` or `opencode` there. OpenCode uses your chosen model and provider. [Setup, client discovery and removal](../ADAPTERS.md)

> Translate this CSV analysis into native Aner. Preserve missing readings, run both versions on a small fixture, and compare the counts and mean.

## Update a project

In your kit clone, update the local copy of the current kit and check the expected runtime. Start from the repository's main branch for this workflow.

```sh
git switch main
git pull --ff-only
aner --version
python3 -c "import json; print(json.load(open('manifest.json'))['anerVersion'])"
```

When the two version numbers match, repeat the install command from the updated clone with your project path and full set of clients. Restart the coding-agent session. A change in the clone reaches your application when you run the installer there.

To stay on a specific release, fetch its tag and check it out before installing.

```sh
git fetch --tags
git switch --detach aner-0.1.3-kit-1.0.0
```

You can also download a tagged source ZIP on the [releases page](https://github.com/aner-lang/aner-agent-kit/releases). Explore the [language skill](../skills/aner-language/SKILL.md), [examples](../skills/aner-language/examples.json) or [offline API catalog](../skills/aner-language/references/catalog.md).
