# Use the kit with your agent

Start the client from the directory containing `AGENTS.md`, `CLAUDE.md`, `skills/` and `manifest.json`. Run `aner --version` in the same terminal and compare it with `anerVersion` in the manifest. If you have several Aner installations, start the client with the matching executable's directory first on its PATH, or give the executable path in your request.

| Client | Start in the project root | Where it finds the instructions |
| --- | --- | --- |
| Codex | Run `codex` or open the project in Codex. You can request `$aner-language` explicitly. | `AGENTS.md` and `.agents/skills/aner-language/SKILL.md`. [Codex skills](https://developers.openai.com/codex/skills/) |
| Claude Code | Run `claude`. You can invoke `/aner-language`. | `CLAUDE.md` imports `AGENTS.md`. The project skill is `.claude/skills/aner-language/SKILL.md`. [Claude Code skills](https://code.claude.com/docs/en/skills) |
| OpenCode | Run `opencode` and choose a configured model with `/models`. | `AGENTS.md` and `.agents/skills/aner-language/SKILL.md`. [OpenCode skills](https://opencode.ai/docs/skills/) |
| Another client | Open the project and ask the client to read `AGENTS.md`. For a model without project access, attach the skill and the relevant example or reference. | [Canonical application skill](skills/aner-language/SKILL.md) |

Each discovery file points to the same canonical skill. The references and examples work offline once you have the kit. Your model provider determines the connection requirements for inference.

## Use the kit in an existing project

From the project's root, place the matching kit in a new directory named `.aner-kit`. For a project shared through Git, a submodule records the exact revision so collaborators can retrieve it.

```sh
git submodule add https://github.com/aner-lang/aner-agent-kit.git .aner-kit
git -C .aner-kit switch --detach aner-0.1.3-kit-1.1.0
git add .gitmodules .aner-kit
```

Include the submodule change in your normal project commit. Collaborators run `git submodule update --init .aner-kit`. For a local-only copy, use the following command instead and add `.aner-kit/` to the parent project's local Git excludes if needed.

```sh
git clone --branch aner-0.1.3-kit-1.1.0 https://github.com/aner-lang/aner-agent-kit.git .aner-kit
```

Append this sentence to the project's existing `AGENTS.md` for Codex or OpenCode, creating the file if needed.

```markdown
For native Aner work, read the project-relative file `.aner-kit/AGENTS.md` and follow its application instructions.
```

In an existing `CLAUDE.md`, add `@.aner-kit/AGENTS.md` on its own line. These instructions give clients a route to the nested kit even when their skill discovery starts at the enclosing project root. Save new analyses in the enclosing project. Run the bundled examples with `.aner-kit/skills/aner-language` as the working directory so their relative input paths resolve.

## Update an analysis project

Run `aner --version` and select a matching `aner-X.Y.Z-kit-A.B.C` tag from the [official tag list](https://github.com/aner-lang/aner-agent-kit/tags). Save and commit your work first. On a project created using the README's `study` branch, replace `TAG` in these commands with that exact tag.

```sh
git fetch origin tag TAG
git merge --no-edit TAG
```

Review any conflicts with your own changes and check the new `manifest.json`. If you use a nested checkout, run `git -C .aner-kit fetch origin tag TAG` and `git -C .aner-kit switch --detach TAG`. For a submodule, commit the updated `.aner-kit` revision in the enclosing project. For a ZIP-based project, extract the new tag into a separate directory, carry over your application files and review your changes. Start a fresh agent session so it reads the new instructions and reference.

To remove a local-only nested kit, remove its instruction references and move the kit directory out of the project. For a submodule, remove its instruction references, check for local work inside it, then remove the submodule through your project's normal Git workflow.
