# nlp in Aner 0.1.3

See the requirements of the selected operation.

`import aner.nlp`

## nlp.accuracy

```text
nlp.accuracy(value: TaggingEvaluation) -> Float64
```

Return corpus token accuracy; zero total tokens yields the documented zero result. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.analyze

```text
nlp.analyze(text: String, stop_words: List = List(), analyzer: String = "word", min_ngram: Int64 = 1, max_ngram: Int64 = 1, casefold: Bool = true, normalization: String = "nfc") -> List
```

Inspect the exact normalized lexical terms used by fitting and search. Terms are not reversible model token IDs. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time O(normalized scalars × ngram span + emitted bytes); returned space O(emitted term bytes), subject to work and List limits.

## nlp.annotate

```text
nlp.annotate(value: TextTokens, labels: List, task: String) -> TaggedCorpus
```

Validate a complete source-aligned gold annotation. Labels and spans participate in the annotated corpus fingerprint. NER types are ASCII identifiers of at most64bytes; nested/discontinuous entities are outside BIO2. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and space O(tokens + label bytes).

## nlp.batch

```text
nlp.batch(corpus: TextCorpus, codec: Tokenizer, max_length: Int64, truncation: String = "error", bos: Bool = true, eos: Bool = true, pad_id: Int64 = -1) -> TokenBatch
```

Build right-padded exact integer model IDs in corpus order with visible original lengths, truncation and source identity. Mask is detached CPU Float64 [batch,width]; an empty encoded row remains all padding. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time O(encoded tokens + batch×width); space O(batch×width + input provenance).

## nlp.batch_size

```text
nlp.batch_size(value: TokenBatch) -> Int64
```

Return document rows in this token batch. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.cols

```text
nlp.cols(value: TextFeatures) -> Int64
```

Return fitted vocabulary width. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.columns

```text
nlp.columns(value: TextFeatures) -> List
```

Return zero-based column IDs, sorted within each CSR row. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.configuration

```text
nlp.configuration(value: TextVectorizer) -> Dictionary
```

Return complete canonical analyzer and fitting options including explicit stop words. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.configuration(value: TextIndex) -> Dictionary
```

Return complete canonical analyzer and BM25 parameters including explicit stop words. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.configuration(value: TextTagger) -> Dictionary
```

Return canonical cumulative epoch count, seed/shuffle, feature normalization/casefold and versioned learning/feature protocol metadata. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.confusion

```text
nlp.confusion(value: TaggingEvaluation) -> List
```

Return positive token confusion Dictionaries with gold,predicted,count sorted lexically by label pair, including the correct diagonal; counts sum to token_count. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.context

```text
nlp.context(value: TextMatches, codec: Tokenizer, max_tokens: Int64, separator: String = "\n\n") -> TextContext
```

Assemble ranked whole documents greedily under the exact tokenizer budget. Skip an oversized candidate and continue considering later smaller hits. Never truncate evidence or silently add instructions. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time O(sum of candidate assembly encoding work); space O(accepted text + retained source IDs).

## nlp.contributions

```text
nlp.contributions(value: TextMatches, hit: Int64) -> List
```

Return each query-term contribution to one hit, aligned with matches.terms(). The sum equals that hit score within floating-point arithmetic. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and returned space O(unique query terms).

## nlp.corpus

```text
nlp.corpus(texts: List, ids: List, role: String = "training") -> TextCorpus
```

Snapshot 1..100000 documents and IDs without modifying source text. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and space O(input bytes + rows).

## nlp.correct

```text
nlp.correct(value: TaggingEvaluation) -> Int64
```

Return exactly correct token labels. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.dense

```text
nlp.dense(value: TextFeatures, max_cells: Int64) -> Tensor
```

Materialize sparse features explicitly as a detached CPU Float64 matrix. Keep the sparse row IDs separately before fitting a Tensor-only model. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and returned space O(rows × columns).

## nlp.document_frequency

```text
nlp.document_frequency(value: TextVectorizer) -> List
```

Return per-column training document frequencies. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.document_hashes

```text
nlp.document_hashes(value: TextCorpus) -> List
```

Return raw document SHA256 values in corpus row order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.empty_rows

```text
nlp.empty_rows(value: TextFeatures) -> List
```

Return zero-based positions of rows with no retained nonzero feature, including stop-word-only and OOV-only rows. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.entities

```text
nlp.entities(value: TaggedCorpus, row: Int64) -> List
nlp.entities(value: TextTagging, row: Int64) -> List
```

Return NER entities as Dictionaries with id/type/text/row and half-open token_start/token_end, byte_start/byte_end and scalar_start/scalar_end. Source text retains intervening whitespace; POS calls reject. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time O(row tokens + entity bytes); returned space O(entities + source slice bytes).

## nlp.entity_metric

```text
nlp.entity_metric(value: TaggingEvaluation) -> Dictionary
```

Return NER strict full-span micro gold,predicted,correct,precision,recall,f1. A hit requires exact source row, type and complete span; POS calls reject. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.entity_metrics

```text
nlp.entity_metrics(value: TaggingEvaluation) -> List
```

Return per-type NER exact-span Dictionaries with label,gold,predicted,correct,precision,recall,f1; undefined denominators produce zero. POS calls reject. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.epochs

```text
nlp.epochs(value: TextTagger) -> Int64
```

Return cumulative completed epochs; resumed epochs add to this value. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.evaluate_tagger

```text
nlp.evaluate_tagger(value: TextTagger, gold: TaggedCorpus) -> TaggingEvaluation
```

Predict and evaluate with the model-bound held-out overlap guard. Report exact token counts, per-label metrics and strict full-span NER metrics with source/model/gold provenance. Declared roles do not replace group/time partition design. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time follows decoding plus O(tokens + entities) metric counting.

## nlp.evaluate_tags

```text
nlp.evaluate_tags(value: TextTagging, gold: TaggedCorpus) -> TaggingEvaluation
```

Evaluate a retained prediction without rerunning decoding. This path checks alignment but cannot infer independence from model fitting; use evaluate_tagger for the model-bound held-out guard. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time O(tokens log labels + entities log entities) with bounded metric maps/sets and span storage.

## nlp.examples_seen

```text
nlp.examples_seen(value: TextTagger) -> Int64
```

Return cumulative nonempty training sequences processed, including correctly predicted examples. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.feature_names

```text
nlp.feature_names(value: TextTagger) -> List
```

Return canonical learned emission feature names for lexical/context/shape/affix scores. Reserved transition names are inspected separately. Full export obeys the smaller language heap bound. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.fingerprint

```text
nlp.fingerprint(value: TextCorpus) -> String
nlp.fingerprint(value: TextVectorizer) -> String
nlp.fingerprint(value: TextFeatures) -> String
nlp.fingerprint(value: TextIndex) -> String
nlp.fingerprint(value: TextMatches) -> String
nlp.fingerprint(value: TextContext) -> String
nlp.fingerprint(value: TokenBatch) -> String
```

Return a versioned SHA256 identity covering the operation policy, ordered source identity and retained state. An identity is traceability evidence, not a privacy guarantee or authenticated signature. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time O(1); returned space O(1).

```text
nlp.fingerprint(value: TextTokens) -> String
nlp.fingerprint(value: TaggedCorpus) -> String
nlp.fingerprint(value: TextTagger) -> String
nlp.fingerprint(value: TextTagging) -> String
nlp.fingerprint(value: TaggingEvaluation) -> String
```

Return a SHA256 identity covering this value protocol and retained state. Fingerprints provide identity, not authentication or anonymity. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. O(1) stored identity readout.

## nlp.fit_tagger

```text
nlp.fit_tagger(training: TaggedCorpus, epochs: Int64 = 5, seed: Int64 = 42, shuffle: Bool = true, normalization: String = "nfc", casefold: Bool = true) -> TextTagger
```

Fit a first-order averaged structured perceptron with lexical/context/shape/affix features and exact Viterbi decoding. NER paths satisfy strict BIO2; POS predicts the observed UPOS subset. No pretrained weights or probability calibration are supplied. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time includes O(epochs × tokens × labels²) decoding; cells and work are explicitly bounded.

## nlp.fitted_documents

```text
nlp.fitted_documents(value: TextVectorizer) -> Int64
```

Return the number of documents used for vocabulary and IDF fitting. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.gold_fingerprint

```text
nlp.gold_fingerprint(value: TaggingEvaluation) -> String
```

Return the exact gold annotation identity used for metric computation. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.idf

```text
nlp.idf(value: TextVectorizer) -> List
```

Return per-column smoothed training IDF values; retained for audit even when weighting does not use them. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.ids

```text
nlp.ids(value: TextCorpus) -> List
```

Return source document IDs in corpus order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.ids(value: TextFeatures) -> List
```

Return unchanged transformed document IDs in sparse row order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.ids(value: TextIndex) -> List
```

Return indexed document IDs in source row order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.ids(value: TextMatches) -> List
```

Return hit IDs in ranked order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.ids(value: TextContext) -> List
```

Return only the IDs of accepted whole evidence documents. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.ids(value: TextTokens) -> List
nlp.ids(value: TaggedCorpus) -> List
nlp.ids(value: TextTagging) -> List
```

Return original document IDs in retained sequence row order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar readouts are O(1); List export is O(returned fields + bytes) and follows the language heap bound.

## nlp.index

```text
nlp.index(memory: TextCorpus, stop_words: List = List(), k1: Float64 = 1.2, b: Float64 = 0.75, analyzer: String = "word", min_ngram: Int64 = 1, max_ngram: Int64 = 1, casefold: Bool = true, normalization: String = "nfc") -> TextIndex
```

Fit deterministic BM25 lexical memory. Scores use log(1+(N-df+0.5)/(df+0.5)), one contribution per unique analyzed query term and explicit document lengths. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time O(analyzed terms + postings ordering); space O(rows + term postings + retained source bytes).

## nlp.labels

```text
nlp.labels(value: TextTagger) -> List
```

Return the exact lexicographically ordered fitted output inventory; NER includes O and B/I closure for each observed type. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.lengths

```text
nlp.lengths(value: TokenBatch) -> List
```

Return retained nonpadding token lengths per source row. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.load_index

```text
nlp.load_index(path: String) -> TextIndex
```

Validate bounded checksummed data and rebuild the exact fitted state from its retained source and policy. Checksum detects corruption; it does not authenticate an untrusted producer. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and space follow the corresponding deterministic fitting operation.

## nlp.load_tagger

```text
nlp.load_tagger(path: String) -> TextTagger
```

Validate the bounded canonical checksummed checkpoint and restore exact current/averaged training state without running producer code or refitting from source text. Checksum is not an authenticated signature. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and space O(validated artifact bytes + fitted state).

## nlp.load_vectorizer

```text
nlp.load_vectorizer(path: String) -> TextVectorizer
```

Validate bounded checksummed data and rebuild the exact fitted state from its retained source and policy. Checksum detects corruption; it does not authenticate an untrusted producer. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and space follow the corresponding deterministic fitting operation.

## nlp.mask

```text
nlp.mask(value: TokenBatch) -> Tensor
```

Return detached CPU Float64 [batch,width] mask with one at retained real tokens and zero at padding. Transfer and cast explicitly to match model activations. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.model_fingerprint

```text
nlp.model_fingerprint(value: TextTagging) -> String
```

Return the complete model fingerprint used for this prediction; preserve it with the source token and output fingerprints. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. O(1) readout.

## nlp.nnz

```text
nlp.nnz(value: TextFeatures) -> Int64
```

Return explicitly stored nonzero entries. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.oov

```text
nlp.oov(value: TextFeatures) -> List
```

Return analyzed term occurrences absent from the fitted vocabulary for each row. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.original_lengths

```text
nlp.original_lengths(value: TokenBatch) -> List
```

Return encoded lengths after requested BOS/EOS and before right truncation. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.padding_id

```text
nlp.padding_id(value: TokenBatch) -> Int64
```

Return the resolved vocabulary padding ID. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.positions

```text
nlp.positions(value: TextMatches) -> List
```

Return original indexed source-row positions in ranked order; these are not external IDs. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.prediction_fingerprint

```text
nlp.prediction_fingerprint(value: TaggingEvaluation) -> String
```

Return the exact retained prediction identity used for metric computation. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.resume_tagger

```text
nlp.resume_tagger(value: TextTagger, training: TaggedCorpus, epochs: Int64) -> TextTagger
```

Continue current integer weights, lazy averaging totals/timestamps, cumulative epoch shuffle and counters. Preserve seed, shuffle and feature policy; checkpoint continuation reproduces an uninterrupted run under the same protocol. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and additional work follow the requested epochs; no silent optimizer or averaging reset.

## nlp.role

```text
nlp.role(value: TextCorpus) -> String
```

Return the declared partition role. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.role(value: TextTokens) -> String
nlp.role(value: TaggedCorpus) -> String
nlp.role(value: TextTagging) -> String
```

Return the original corpus partition role, without inferring held-out independence. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar readouts are O(1); List export is O(returned fields + bytes) and follows the language heap bound.

```text
nlp.role(value: TaggingEvaluation) -> String
```

Return the declared evaluated corpus role. A role alone does not establish independence from fitting. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.row_columns

```text
nlp.row_columns(value: TextFeatures, row: Int64) -> List
```

Export one CSR row as exact column IDs or aligned Float64 values without materializing the complete sparse arrays. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and returned space O(row nonzeros); language List limits still apply.

## nlp.row_ptr

```text
nlp.row_ptr(value: TextFeatures) -> List
```

Return CSR row offsets of length rows+1, beginning at zero and ending at nnz. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.row_values

```text
nlp.row_values(value: TextFeatures, row: Int64) -> List
```

Export one CSR row as exact column IDs or aligned Float64 values without materializing the complete sparse arrays. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and returned space O(row nonzeros); language List limits still apply.

## nlp.rows

```text
nlp.rows(value: TextCorpus) -> Int64
```

Return the retained document count. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.rows(value: TextFeatures) -> Int64
```

Return sparse feature row count, including empty rows. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.rows(value: TextIndex) -> Int64
```

Return the indexed evidence population size. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.rows(value: TextMatches) -> Int64
```

Return retained positive-score hit count; zero is valid. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.rows(value: TextTokens) -> Int64
nlp.rows(value: TaggedCorpus) -> Int64
nlp.rows(value: TextTagging) -> Int64
```

Return the original sequence row count, including empty rows. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar readouts are O(1); List export is O(returned fields + bytes) and follows the language heap bound.

## nlp.save

```text
nlp.save(value: TextVectorizer, path: String) -> Unit
nlp.save(value: TextIndex, path: String) -> Unit
```

Save canonical checksummed data including fitting/evidence text and source IDs. Refuse overwrite; artifacts can contain sensitive source material. No executable object deserialization occurs. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and artifact space O(retained source bytes + fitted metadata).

```text
nlp.save(value: TextTagger, path: String) -> Unit
```

Write a bounded exclusive data-only checkpoint containing current integer weights, lazy averaging totals/timestamps, continuation counters and fitting provenance. Raw training text is excluded; learned lexical features and source IDs remain retained. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and artifact space O(fitted cells + feature/label/provenance bytes).

## nlp.scores

```text
nlp.scores(value: TextMatches) -> List
```

Return finite positive BM25 scores in ranked order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.scores(value: TextTagging) -> List
```

Return one finite uncalibrated complete-sequence score per source row. Empty rows have the engine-defined zero score; no token confidence or probability is implied. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and returned space O(rows).

## nlp.search

```text
nlp.search(value: TextIndex, query: String, top_k: Int64 = 5) -> TextMatches
```

Rank positive-score BM25 matches while retaining source row IDs, original text, source positions and per-term contributions. No semantic embedding or external lookup is implied. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time O(query terms + scored postings + candidates log candidates); result space O(top_k × query terms + source hit text).

## nlp.sequence_length

```text
nlp.sequence_length(value: TokenBatch) -> Int64
```

Return exact configured padded width. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.skipped

```text
nlp.skipped(value: TextContext) -> Int64
```

Return candidate hits skipped because their whole-document assembly exceeded the token budget. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.source

```text
nlp.source(value: TextTokens) -> TextCorpus
```

Return the original immutable corpus, preserving source IDs, raw UTF-8 text and declared role. No feature normalization is applied. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. O(1) shared immutable handle.

## nlp.source_fingerprint

```text
nlp.source_fingerprint(value: TokenBatch) -> String
```

Return originating TextCorpus fingerprint including its role, source IDs, raw text and order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.source_ids

```text
nlp.source_ids(value: TokenBatch) -> List
```

Return source document IDs in batch row order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.summary

```text
nlp.summary(value: TextCorpus) -> String
nlp.summary(value: TextVectorizer) -> String
nlp.summary(value: TextFeatures) -> String
nlp.summary(value: TextIndex) -> String
nlp.summary(value: TextMatches) -> String
nlp.summary(value: TextContext) -> String
nlp.summary(value: TokenBatch) -> String
```

Return a bounded human-readable summary of shape, policy and provenance. Original document content is not printed automatically. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and returned space O(summary metadata bytes).

```text
nlp.summary(value: TextTokens) -> String
nlp.summary(value: TaggedCorpus) -> String
nlp.summary(value: TextTagger) -> String
nlp.summary(value: TextTagging) -> String
nlp.summary(value: TaggingEvaluation) -> String
```

Return bounded shape/task/state provenance without automatically printing original source text or labels. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and returned space O(summary metadata bytes).

## nlp.tag

```text
nlp.tag(value: TextTagger, tokens: TextTokens) -> TextTagging
```

Reject held-out fitted IDs/raw/normalized-token overlap and decode all sequences with averaged weights, preserving source tokens, IDs, model identity and uncalibrated complete-sequence scores. Global equal-score paths use the lexicographically smallest label-index sequence; empty rows remain empty. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time O(tokens × labels²) plus features; bounded dynamic-programming space.

## nlp.tag_metrics

```text
nlp.tag_metrics(value: TaggingEvaluation) -> List
```

Return per-label Dictionaries with label,gold,predicted,correct,precision,recall,f1. Undefined precision/recall/F1 denominators produce zero. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.tag_score

```text
nlp.tag_score(value: TextTagger, tokens: TextTokens, row: Int64, labels: List, averaged: Bool = true) -> Float64
```

Score an explicitly supplied complete path with current or averaged linear weights. This is a canonical CPU Float64 diagnostic score, not a normalized probability or cross-length confidence. A prediction made under an explicit development execution profile can have a different complete-sequence score; no execution overload is provided for this diagnostic. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time O(sequence feature work + sequence length); bounded row-feature and label-path storage.

## nlp.tagger_weights

```text
nlp.tagger_weights(value: TextTagger, feature: String, averaged: Bool = true) -> List
```

Inspect one learned feature as Float64 weights aligned to labels(). Weights are linear score components, not token probabilities. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and returned space O(label count).

## nlp.tags

```text
nlp.tags(value: TaggedCorpus, row: Int64) -> List
nlp.tags(value: TextTagging, row: Int64) -> List
```

Return one sequence of exact String labels aligned one-for-one to original source tokens. NER uses valid BIO2 and POS uses Universal POS spellings. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and returned space O(row token labels); language List limits apply.

## nlp.task

```text
nlp.task(value: TaggedCorpus) -> String
nlp.task(value: TextTagging) -> String
nlp.task(value: TextTagger) -> String
nlp.task(value: TaggingEvaluation) -> String
```

Return the declared task string pos or ner. The task determines label validation, legal transitions and metric interpretation. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. O(1) readout.

## nlp.terms

```text
nlp.terms(value: TextMatches) -> List
```

Return canonical unique analyzed query terms aligned with every contributions vector. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.text

```text
nlp.text(value: TextContext) -> String
```

Return exact assembled evidence text, or empty text when no document fits. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.texts

```text
nlp.texts(value: TextCorpus) -> List
```

Return original document texts without analyzer normalization. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.texts(value: TextMatches) -> List
```

Return original hit document texts in ranked order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.token_count

```text
nlp.token_count(value: TextTokens) -> Int64
nlp.token_count(value: TaggedCorpus) -> Int64
nlp.token_count(value: TextTagging) -> Int64
```

Return total source-aligned tokens across retained sequences. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar readouts are O(1); List export is O(returned fields + bytes) and follows the language heap bound.

```text
nlp.token_count(value: TaggingEvaluation) -> Int64
```

Return the evaluated gold token count, including every row. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalar access is O(1); exported metric Lists are O(reported labels or entity types).

## nlp.token_ends

```text
nlp.token_ends(value: TextTokens, row: Int64) -> List
```

Return original UTF-8 byte end offsets aligned to token_starts. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and returned space O(row tokens + exported text bytes), within row and heap bounds.

## nlp.token_ids

```text
nlp.token_ids(value: TokenBatch) -> List
```

Return exact Int64 token IDs flattened in row-major order, including padding. Large native batches may exceed the smaller List export bound; use row export. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.token_ids(value: TokenBatch, row: Int64) -> List
```

Export one exact padded token-ID row of at most 4096 Int64 values without materializing the full batch List. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time and returned space O(sequence width).

## nlp.token_scalar_ends

```text
nlp.token_scalar_ends(value: TextTokens, row: Int64) -> List
```

Return half-open Unicode scalar ends suitable for String.slice. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and returned space O(row tokens + exported text bytes), within row and heap bounds.

## nlp.token_scalar_starts

```text
nlp.token_scalar_starts(value: TextTokens, row: Int64) -> List
```

Return Unicode scalar starts suitable for String.slice; these are not byte offsets. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and returned space O(row tokens + exported text bytes), within row and heap bounds.

## nlp.token_starts

```text
nlp.token_starts(value: TextTokens, row: Int64) -> List
```

Return zero-based half-open UTF-8 byte start offsets for one row. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and returned space O(row tokens + exported text bytes), within row and heap bounds.

## nlp.token_texts

```text
nlp.token_texts(value: TextTokens, row: Int64) -> List
```

Return exact original token Strings for one row. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and returned space O(row tokens + exported text bytes), within row and heap bounds.

## nlp.tokenize

```text
nlp.tokenize(corpus: TextCorpus) -> TextTokens
```

Tokenize each original corpus row with the pinned Unicode 17 rule: letter/number-led runs retain following marks, whitespace is skipped and other punctuation/symbol scalars are separate. No sentence segmentation or normalization is implicit. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and space O(source bytes + tokens).

```text
nlp.tokenize(corpus: TextCorpus, starts: List, ends: List) -> TextTokens
```

Snapshot caller-supplied source token boundaries without retokenization. At most 4096 tokens per row and 1000000 total; each token is at most 4096 UTF-8 bytes. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Time and space O(source bytes + token spans).

## nlp.tokenizer

```text
nlp.tokenizer(value: TextTokens) -> String
```

Return the versioned source tokenization protocol. Automatic and explicitly supplied spans have distinct identities; no reversible neural codec is implied. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. O(1) protocol readout.

## nlp.tokens

```text
nlp.tokens(value: TextContext) -> Int64
```

Return exact encoded count of the assembled text under its retained codec, without BOS/EOS. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.tokens(value: TaggedCorpus) -> TextTokens
nlp.tokens(value: TextTagging) -> TextTokens
```

Return the exact original source token snapshot without normalization, token insertion or row reordering. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. O(1) shared immutable handle.

## nlp.tokens_seen

```text
nlp.tokens_seen(value: TextTagger) -> Int64
```

Return cumulative training tokens processed through all completed epochs. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.training_fingerprint

```text
nlp.training_fingerprint(value: TextTagger) -> String
```

Return the exact annotated fitting identity, including token alignment, source IDs/order/role and gold labels. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.training_hashes

```text
nlp.training_hashes(value: TextVectorizer) -> List
```

Return raw fitting-document SHA256 values in fitting row order, including duplicate content hashes. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.training_hashes(value: TextIndex) -> List
```

Return raw indexed-document SHA256 values in source row order, including duplicate content hashes. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

```text
nlp.training_hashes(value: TextTagger) -> List
```

Return raw fitting document hashes in source row order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.training_ids

```text
nlp.training_ids(value: TextTagger) -> List
```

Return fitting source IDs in training row order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.training_tokenizer

```text
nlp.training_tokenizer(value: TextTagger) -> String
```

Return the exact source tokenization protocol fitted by this model; automatic and explicit spans cannot be substituted at prediction. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.transform

```text
nlp.transform(value: TextVectorizer, corpus: TextCorpus) -> TextFeatures
```

Apply the unchanged fitted analyzer/vocabulary/IDF to an ordered corpus. Held-out roles reject reused fitting IDs, raw content and policy-normalized/casefolded content overlap. Preserve IDs, OOV occurrence counts and zero rows. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time O(analyzed terms + row nonzeros log row nonzeros); space O(rows + nonzeros), capped at 2000000 native sparse entries.

## nlp.truncated

```text
nlp.truncated(value: TokenBatch) -> List
```

Return one Bool per row; true means the original encoded length exceeded max_length. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.updates

```text
nlp.updates(value: TextTagger) -> Int64
```

Return mistaken sequences that triggered a structured update; this is not the averaging clock. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Scalars are O(1); List export follows returned fields/bytes and the explicit language heap budget.

## nlp.upos_labels

```text
nlp.upos_labels() -> List
```

List the 17 admissible Universal POS annotation spellings. A fitted model only predicts its observed training subset; this inventory does not perform automatic analysis. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no model download or hidden random stream. Constant bounded output.

## nlp.values

```text
nlp.values(value: TextFeatures) -> List
```

Return finite CPU Float64 feature values aligned with columns. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.

## nlp.vectorizer

```text
nlp.vectorizer(training: TextCorpus, stop_words: List = List(), weighting: String = "tfidf", analyzer: String = "word", min_ngram: Int64 = 1, max_ngram: Int64 = 1, min_df: Int64 = 1, max_df: Float64 = 1.0, max_features: Int64 = 20000, casefold: Bool = true, sublinear_tf: Bool = false, norm: String = "l2", normalization: String = "nfc") -> TextVectorizer
```

Fit a deterministic sparse lexical representation using only a training-role corpus; reject an empty retained vocabulary. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Time O(analyzed terms + distinct terms log distinct terms); fitted space O(vocabulary + training provenance).

## nlp.vocabulary

```text
nlp.vocabulary(value: TextVectorizer) -> List
```

Return exact feature names in fitted column order. Requires import aner.nlp. Runtime: Aner 0.0.5 or newer. Immutable bounded CPU state; no hidden global random stream. Scalar access is O(1); owned List/text exports take O(returned fields + bytes) time and space and obey language heap limits.
