# theme in Aner 0.1.3

See the requirements of the selected operation.

`import aner.theme`

## theme.categorical

```text
theme.categorical(theme: Theme, colors: List) -> Theme
```

Set categorical series colors independently of quantitative palettes. Requires import aner.theme. No global process state is changed.

## theme.clear

```text
theme.clear() -> Unit
```

Remove the effective default for subsequent artifacts; existing snapshots are unchanged. Requires import aner.theme. No global process state is changed.

## theme.colors

```text
theme.colors(theme: Theme, background: String = "", foreground: String = "", accent: String = "") -> Theme
```

Replace selected semantic color roles in a new theme. Requires import aner.theme. No global process state is changed.

## theme.current

```text
theme.current() -> Any
```

Return the effective Theme, or null when legacy defaults are active. Requires import aner.theme. No global process state is changed.

## theme.current_json

```text
theme.current_json() -> String
```

Inspect the effective theme as reproducible JSON, or the String null for legacy defaults. Requires import aner.theme. No global process state is changed.

## theme.diverging

```text
theme.diverging(theme: Theme, colors: List) -> Theme
```

Store a diverging palette. This does not automatically add a centered scientific scale to chart types. Requires import aner.theme. No global process state is changed.

## theme.fingerprint

```text
theme.fingerprint(theme: Theme) -> String
```

Return the content identity of the resolved theme. Requires import aner.theme. No global process state is changed.

## theme.from_json

```text
theme.from_json(json: String) -> Theme
```

Validate and restore a bounded versioned theme snapshot. Requires import aner.theme. No global process state is changed.

## theme.load

```text
theme.load(path: String) -> Theme
```

Load a local theme file without executing code or fetching fonts. Requires import aner.theme. No global process state is changed.

## theme.name

```text
theme.name(theme: Theme, name: String) -> Theme
```

Name a reusable company or research theme. Requires import aner.theme. No global process state is changed.

## theme.preset

```text
theme.preset(name: String = "research") -> Theme
```

Create an immutable native theme preset. Requires import aner.theme. No global process state is changed.

## theme.reset

```text
theme.reset() -> Unit
```

Restore the project theme baseline, or legacy appearance when no project theme exists. Requires import aner.theme. No global process state is changed.

## theme.resolve

```text
theme.resolve(theme: Theme, mode: String = "light", context: String = "notebook") -> Theme
```

Resolve light/dark appearance and publication context without changing scientific values. Explicit custom colors are retained. Requires import aner.theme. No global process state is changed.

## theme.save

```text
theme.save(theme: Theme, path: String) -> Unit
```

Save a reusable theme to a new local JSON file. Requires import aner.theme. No global process state is changed.

## theme.sequential

```text
theme.sequential(theme: Theme, colors: List) -> Theme
```

Set the ordered palette for quantitative magnitudes. Requires import aner.theme. No global process state is changed.

## theme.summary

```text
theme.summary(theme: Theme) -> String
```

Describe the immutable theme and its resolved mode/context. Requires import aner.theme. No global process state is changed.

## theme.text

```text
theme.text(theme: Theme, role: String, size: String, weight: Int64 = 400, family: String = "") -> Theme
```

Customize one text role using explicit physical units. Requires import aner.theme. No global process state is changed.

## theme.to_json

```text
theme.to_json(theme: Theme) -> String
```

Serialize a complete resolved theme and its content fingerprint. Requires import aner.theme. No global process state is changed.

## theme.use

```text
theme.use(theme: Theme) -> Unit
```

Choose the default for newly constructed charts and PDF documents in this execution or notebook session. Requires import aner.theme. No global process state is changed.
