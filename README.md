# Write an Aner analysis with a coding agent

Start a project with native examples, an offline API reference and a language skill for **Aner 0.1.3**. Codex, Claude Code and OpenCode can discover the checked-in project instructions when you open the kit directory. You can use a locally hosted or remote model configured in your client.

## Create your analysis project

Install [Aner](https://anerlang.org/downloads), then run these commands in a terminal. They create a directory named `my-study` and a Git branch for your own analysis.

```sh
git clone --branch aner-0.1.3-kit-1.1.0 https://github.com/aner-lang/aner-agent-kit.git my-study
cd my-study
git switch -c study
aner --version
```

The version should read `Aner 0.1.3`. Start **one** of `codex`, `claude` or `opencode` in `my-study`. Keep your programs in this directory and make your analysis commits on `study`. The clone’s `origin` points to the official kit. When you want to share your study, add your own repository as a separate remote and push your study branch there.

If you prefer a ZIP, extract the archive for the same tag into a new directory and open that directory in your agent. Keep the hidden `.agents` and `.claude` directories alongside `AGENTS.md`. For an existing project, see [how to add a nested kit](ADAPTERS.md#use-the-kit-in-an-existing-project).

## Try a first analysis

> Copy the bundled CSV fixture into my project and create study.aner. Count the selected rows and the missing readings among them, then compute the mean of the observed readings. Check and run your program with Aner. Show the output and explain which rows contributed to the mean.

The fixture contains five rows. Four are selected. Among those four, one reading is missing and the other three are 3, 6 and 9, giving a mean of 6. To run the bundled example yourself, start in the project root.

```sh
cd skills/aner-language
aner check examples/csv-summary.aner
aner run examples/csv-summary.aner --device cpu
cd ../..
```

The program prints the scanned, selected, observed and missing counts followed by the mean, each on its own line.

```text
5
4
3
1
6.0
```

For a translation, provide your source analysis and a small representative input. Ask the agent to preserve its treatment of missing values, units and output shapes, then compare the native result with expected values from the original analysis.

## Find an example or update the kit

The [language skill](skills/aner-language/SKILL.md) links to the relevant topic and native example for each task. Look up a symbol in the [offline API catalog](skills/aner-language/references/catalog.md), compare [expected example outputs](skills/aner-language/examples.json), or read the [short index](llms.txt) and [consolidated reference](llms-full.txt).

When your Aner version changes, use the [update instructions](ADAPTERS.md#update-an-analysis-project) to bring the matching tagged kit into your study branch and restart the agent in the project.
