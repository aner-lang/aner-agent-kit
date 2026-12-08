# Write your first Aner analysis with a coding agent

This kit gives your coding agent local examples, API signatures and instructions for the exact Aner version named in `manifest.json`. Once extracted, the kit and native examples work offline. Your agent can use any model its provider supports. A remote model still needs its usual connection.

## Open a project

1. Install the matching runtime from [Aner downloads](https://anerlang.org/downloads). Run `aner --version` in the same terminal you will use to start the agent.
2. Extract this ZIP outside your application directory. From the extracted directory, install the skill for the agents you use. The example below creates a new project on macOS or Linux, including Omarchy when a compatible Aner runtime is installed.

```sh
mkdir -p ../my-study
python3 install.py install --project ../my-study --agent codex --agent claude --agent opencode
cd ../my-study
```

3. Launch `codex`, `claude` or `opencode` from the project directory. With OpenCode, select a configured model with `/models`. To work with another agent, choose `--agent manual` at installation and give it `.aner-adk/AGENTS.md` as context.

On Windows, use PowerShell from the extracted directory with `mkdir ..\my-study`, then `py -3 install.py install --project ..\my-study --agent codex` and `cd ..\my-study`. Reuse an existing project directory directly. The [adapter guide](ADAPTERS.md) covers each client, discovery, updates and removal.

## Try an analysis

> Copy the synthetic CSV fixture into this project. Write a native Aner program that counts selected rows and missing readings and reports the mean of the observed values. Run it, then show the counts, the mean and how you verified them.

For translation, attach your Python source and a small representative input:

> Translate this Python analysis to native Aner. Preserve how it treats missing values and computes the mean. Check and run the Aner program against the same fixture. Show the two outputs and explain any difference.

For a follow-up:

> Compute each feature's mean in this matrix. Show the input and output shapes and compare with an independent calculation.

Run `aner check study.aner` and `aner run study.aner --device cpu` from your application directory when the entry file is named `study.aner`. Within the kit, run the examples from the `skills/aner-language` directory so their fixture paths resolve.

## Find an answer offline

Start with the [language skill](skills/aner-language/SKILL.md) or the [short index](llms.txt). The [catalog](skills/aner-language/references/catalog.md) links the release's APIs. The [example inventory](skills/aner-language/examples.json) gives source paths, Python counterparts and expected stdout. The [full-text export](llms-full.txt) is available for tools with large context windows.

When Aner changes, check its full version, download the kit for that version and rerun the installer from the newly extracted kit with the same project path and desired agents. Existing project instructions take precedence. Save edits to managed files separately before replacing or removing the kit.
