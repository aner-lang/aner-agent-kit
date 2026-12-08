# API catalog for Aner 0.1.3

Search by import or receiver type, then locate the symbol heading on its page. Match the first parameter and argument types to the overload. The editor uses type-qualified names for receiver lookup (e.g. `List.get(self, index)` is `items.get(index)` in a program). Lowercase module functions can have additional imports or optional backend requirements in their notes. Read each symbol’s requirements before choosing a device. The checker resolves call-dependent result types, including units and literal dtypes.

| Import or lookup family | Symbol names | Examples importing the module |
| --- | ---: | --- |
| [Array](api/Array.md) | 75 | — |
| [Bytes](api/Bytes.md) | 17 | — |
| [ContextExport](api/ContextExport.md) | 2 | — |
| [Date](api/Date.md) | 11 | — |
| [DateTime](api/DateTime.md) | 13 | — |
| [Decimal](api/Decimal.md) | 1 | — |
| [Dictionary](api/Dictionary.md) | 12 | — |
| [Duration](api/Duration.md) | 12 | — |
| [DynamicArray](api/DynamicArray.md) | 82 | — |
| [FrozenArray](api/FrozenArray.md) | 7 | — |
| [List](api/List.md) | 14 | — |
| [NDArray](api/NDArray.md) | 75 | — |
| [Optional](api/Optional.md) | 6 | — |
| [OutputRegion](api/OutputRegion.md) | 9 | — |
| [OutputResults](api/OutputResults.md) | 16 | — |
| [RandomGenerator](api/RandomGenerator.md) | 9 | — |
| [Range](api/Range.md) | 8 | — |
| [Result](api/Result.md) | 7 | — |
| [Set](api/Set.md) | 12 | — |
| [String](api/String.md) | 23 | — |
| [Time](api/Time.md) | 8 | — |
| [aner.agent](api/agent.md) | 32 | — |
| [aner.api](api/api.md) | 14 | — |
| [aner.audio](api/audio.md) | 54 | — |
| [core](api/core.md) | 29 | — |
| [aner.data](api/data.md) | 122 | `csv-summary` |
| [aner.dataset](api/dataset.md) | 46 | — |
| [aner.db](api/db.md) | 15 | — |
| [aner.db.mongodb](api/db.mongodb.md) | 10 | — |
| [aner.db.mssql](api/db.mssql.md) | 2 | — |
| [aner.db.mysql](api/db.mysql.md) | 2 | — |
| [aner.db.postgres](api/db.postgres.md) | 4 | — |
| [aner.dev](api/dev.md) | 4 | — |
| [aner.gen](api/gen.md) | 146 | — |
| [aner.geo](api/geo.md) | 11 | — |
| [aner.image](api/image.md) | 92 | — |
| [aner.lidar](api/lidar.md) | 19 | — |
| [aner.llm](api/llm.md) | 51 | — |
| [aner.math](api/math.md) | 17 | — |
| [aner.media](api/media.md) | 16 | — |
| [aner.metrics](api/metrics.md) | 7 | — |
| [aner.ml](api/ml.md) | 104 | `knn` |
| [aner.nlp](api/nlp.md) | 91 | — |
| [aner.nn](api/nn.md) | 147 | `gradient-step` |
| [aner.parallel](api/parallel.md) | 23 | `repeat` |
| [aner.pdf](api/pdf.md) | 20 | — |
| [aner.plot](api/plot.md) | 56 | — |
| [aner.quantum](api/quantum.md) | 28 | — |
| [aner.random](api/random.md) | 9 | — |
| [aner.science](api/science.md) | 20 | — |
| [aner.secrets](api/secrets.md) | 4 | — |
| [aner.signal](api/signal.md) | 44 | — |
| [aner.speech](api/speech.md) | 39 | — |
| [aner.tensor](api/tensor.md) | 31 | `knn` |
| [aner.theme](api/theme.md) | 19 | — |
| [aner.token](api/token.md) | 20 | — |
| [aner.units](api/units.md) | 5 | — |
| [aner.video](api/video.md) | 38 | — |
| [aner.vision](api/vision.md) | 22 | — |
| [aner.viz](api/viz.md) | 1 | — |

## Index schema

Each JSON object under `index/` contains `schemaVersion`, `anerVersion`, and one array named for the index. Paths in these indexes are relative to the kit root. A symbol ID is its case-sensitive catalog spelling. Each overload records parameter labels and types, available defaults and documentation, and its return type. The full parameter notes are in `index/symbols.json`. An overload can override the default source and stability, mark a constant or module-only call, or carry a dependent type or permitted dtype list. Capability IDs identify an import or a language lookup family. An import is listed only for directly importable namespaces. Examples have stable IDs, an Aner file, expected stdout, imports and an optional Python reference. The manifest identifies the exact source revision.

## Coverage

Entries originate in the release’s VS Code signature-help catalog and math constant definitions. A namespace page lists editor spellings and overloads; the presence of an entry does not establish device availability or a successful run. For stable kits, overloads explicitly marked as development-only in the editor are omitted. Operators and statement grammar are covered by the language skill. The kit ships the editor copyright and license in `licenses/editor-LICENSE.txt` and `licenses/editor-NOTICE.txt`.

The [research methods reference](research-methods.md) covers project-local imports, array views, table joins, imputation and distributed APIs. Their additional call signatures come from this revision’s public native declarations. The guide records two arity corrections observed with the 0.1.3 runtime.
