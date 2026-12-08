# Use Aner with your coding agent

Start in the unpacked kit directory with Python 3.8 or later and an installed Aner runtime. Check `aner --version` against the exact `anerVersion` in `manifest.json`. Choose an existing application directory or create one with `mkdir analysis` in a separate working directory. The examples below use a sibling directory called `analysis`.

| Client | Install from the unpacked kit | Start from the application directory |
| --- | --- | --- |
| Codex | `python3 install.py install --project ../analysis --agent codex` | Run `codex` and mention `$aner-language`. [Codex skills](https://developers.openai.com/codex/skills/) · [Project instructions](https://developers.openai.com/codex/guides/agents-md/) |
| Claude Code | `python3 install.py install --project ../analysis --agent claude` | Run `claude` and invoke `/aner-language`. [Claude Code skills](https://code.claude.com/docs/en/skills) · [Project memory](https://code.claude.com/docs/en/memory) |
| OpenCode | `python3 install.py install --project ../analysis --agent opencode` | Run `opencode` with your configured model and mention `@aner-language` in v2. [OpenCode skills](https://opencode.ai/docs/skills/) · [Project instructions](https://opencode.ai/docs/instructions/) |
| Other agents | `python3 install.py install --project ../analysis --agent manual` | Ask the agent to read `.aner-adk/AGENTS.md` and `.aner-adk/skills/aner-language/SKILL.md`. For a client without filesystem access, attach the instructions and relevant reference and example files. |

On Windows, use `py -3` in place of `python3`. With multiple Aner installations, append `--aner "/path/to/aner"` (or the path to `aner.exe`). Start the agent with that executable's directory first on its PATH, or give the agent the same executable path in your request. The installer checks the binary's identity and every payload hash before changing the project. The kit and local Aner programs work offline. The requirements for model inference depend on your chosen provider.

From the unpacked directory, this example installs the three client adapters together.

```sh
python3 install.py install --project ../analysis --agent codex --agent claude --agent opencode
cd ../analysis
```

Try this request with a local or remote model.

> Write an Aner program that reads a small CSV with a score column. Use the project skill and a documented example. Create a synthetic fixture, check and run the program with the installed Aner, and compare the number of records and their mean to independently calculated values. Show the commands and the observed results.

## Project files

Every client reads the same canonical skill, examples and references in `.aner-adk/`. Codex and OpenCode share the discovery entry `.agents/skills/aner-language/SKILL.md`. Claude Code uses `.claude/skills/aner-language/SKILL.md`. Each entry points to the full skill in the canonical tree. The installer also creates a short project `AGENTS.md` for Codex/OpenCode or `CLAUDE.md` for Claude when that filename is free. It preserves existing instruction files. If a project already has an unrelated skill at a required adapter path, use the manual adapter or choose a different project.

Installation writes only project files. Each agent continues to use its existing model and provider configuration. Users who want to share the kit with collaborators can commit the installed project files, including its hidden receipt. Keep your own code and analysis files alongside `.aner-adk/` so the managed documentation can be replaced during an update.

## Updating or uninstalling

From the new, unpacked kit, repeat the install command with the complete set of clients you want. It verifies the newly selected executable, replaces the prior kit and removes obsolete adapters. Repeating the same command against the same content is idempotent. Start a new agent session after switching kits to avoid stale context.

From the application directory, remove all installed adapters and the managed kit with the same command for every client.

```sh
python3 .aner-adk/install.py uninstall --project .
```

You can also run `python3 install.py uninstall --project ../analysis` from the unpacked kit. If you edited managed files, keep a copy of the edits outside the kit and restore their original contents before updating or uninstalling. Additional files inside `.aner-adk/` must also be moved out first. Uninstall preserves existing user instructions and leaves other skills, model settings, datasets and source code in place.

A local transaction directory serializes installations. Ordinary filesystem errors roll back changes. If a process was forcibly killed or its storage failed, retain `.aner-adk-transaction/` and ensure the installer is no longer running. Its `old/` tree contains prior owned files moved during the transaction. Move the transaction aside and reconcile those originals with the project before retrying.

## Discovery checks

Codex CLI 0.139.0 reported the project skill through its app-server `skills/list` method. OpenCode 2.4.6 reported the same skill through its local `GET /api/skill` endpoint once project indexing finished. Both checks used a freshly installed adapter in an ordinary macOS application directory. The Claude Code paths were checked against Anthropic's documentation and the generated adapter was checked locally. Live Claude Code discovery and native Linux and Windows client discovery remain unverified.
