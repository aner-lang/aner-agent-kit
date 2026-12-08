# pdf in Aner 0.1.3

Install the optional PDF worker compatible with this runtime.

`import aner.pdf`

## pdf.create

```text
pdf.create(path: String, document: Dictionary) -> Dictionary
```

Render a new PDF transactionally and return its path, page count and metadata. Existing output files are preserved. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.data_table

```text
pdf.data_table(document: Dictionary, table: DataTable, max_rows: Int64 = 1000) -> Unit
```

Append a bounded native table with source provenance and scientific value formatting. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.document

```text
pdf.document(title: String = "", author: String = "") -> Dictionary
```

Create a report descriptor with title/author metadata and no header or footer. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.extract_text

```text
pdf.extract_text(result: Dictionary) -> String
```

Join extracted page text in page order while retaining the original extraction result separately. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.footer_image

```text
pdf.footer_image(template: Dictionary, path: String, width: Float64 = 80.0, height: Float64 = 30.0) -> Unit
```

Append a local PNG image to the reusable footer metadata. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.from_json

```text
pdf.from_json(json: String) -> Dictionary
```

Restore a report descriptor or extraction result from a bounded JSON object. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.header_image

```text
pdf.header_image(template: Dictionary, path: String, width: Float64 = 80.0, height: Float64 = 30.0) -> Unit
```

Append a local PNG image to the reusable header metadata. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.heading

```text
pdf.heading(document: Dictionary, text: String) -> Unit
```

Append a wrapped heading to the report. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.image

```text
pdf.image(document: Dictionary, path: String, width: Float64 = 400.0, height: Float64 = 240.0) -> Unit
```

Append a local PNG figure fitted within its bounding box. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.metadata

```text
pdf.metadata(document: Dictionary, metadata: Dictionary) -> Unit
```

Merge a snapshot of user metadata into the report descriptor. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.page_break

```text
pdf.page_break(document: Dictionary) -> Unit
```

Start a new report page. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.pages

```text
pdf.pages(result: Dictionary) -> DataTable
```

Convert extracted pages to a native DataTable with source, page, text, width and height columns. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.plot

```text
pdf.plot(document: Dictionary, chart: Chart, width: Float64 = 400.0, height: Float64 = 240.0) -> Unit
```

Embed a native plot snapshot with its captured theme and provenance. Applying a report theme does not recolor an existing chart. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.read

```text
pdf.read(path: String, max_pages: Int64 = 100, max_bytes: Int64 = 67108864) -> Dictionary
```

Extract page text and metadata with source provenance and explicit limits. Scanned images need OCR outside this API; extracted page text does not infer table cells. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.table

```text
pdf.table(document: Dictionary, columns: List, rows: List) -> Unit
```

Snapshot a report table; long tables paginate with repeated column headers. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.template

```text
pdf.template(header: String = "", footer: String = "") -> Dictionary
```

Create reusable header/footer template metadata; empty bands add no decoration. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.text

```text
pdf.text(document: Dictionary, text: String) -> Unit
```

Append wrapped Unicode body text with automatic pagination. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.to_json

```text
pdf.to_json(value: Dictionary) -> String
```

Serialize report metadata or an extraction result as bounded JSON for reproducible storage. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.with_template

```text
pdf.with_template(document: Dictionary, template: Dictionary) -> Unit
```

Snapshot a reusable template into the document metadata. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.

## pdf.with_theme

```text
pdf.with_theme(document: Dictionary, theme: Theme) -> Unit
```

Attach a shared theme to a document or template before adding content. Explicit document themes take precedence over template themes. Requires import aner.pdf and a separately installed module (`aner install pdf`). Editor help never installs modules or reads files.
