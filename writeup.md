# CS336 Spring 2025 Assignment 4: Data

This work follows the checked-in Spring 2025 handout and tests.

Checkpoint through section 2.4: HTML extraction, language identification, and
PII masking are implemented and connected to the supplied tests. Written
responses and manual inspections are only complete where recorded below;
remaining TODOs are not claimed as finished.

## Problem: look_at_cc (4 points)

Status: sample data setup; written observations remain to be completed.

### Sample data and inspection

Use the exact archive pair linked in the handout:

- [Raw WARC](https://data.commoncrawl.org/crawl-data/CC-MAIN-2025-18/segments/1744889135610.12/warc/CC-MAIN-20250417135010-20250417165010-00065.warc.gz): `data/example.warc.sample.gz` (complete-record prefix; see below).
- [Extracted WET](https://data.commoncrawl.org/crawl-data/CC-MAIN-2025-18/segments/1744889135610.12/wet/CC-MAIN-20250417135010-20250417165010-00065.warc.wet.gz): `data/example.warc.wet.gz`.

The linked files are from the 2025-18 crawl, despite the handout's reference
to April 2018. Downloaded data stays in the Git-ignored `data/` directory.

On 2026-12-11, the full WARC download returned HTTP 503 twice. A byte-range
download of bytes 0–4194303 succeeded; its incomplete final gzip member was
discarded without modifying the preceding records. The resulting sample is
3,763,810 bytes, containing 632 complete gzip members and 210 HTTP response
records from the start of the original archive. This is sufficient for the
first-page inspection, but is not the full WARC. The WET archive is complete
(80,904,812 bytes). Both downloaded files pass gzip integrity validation.

From the assignment directory:

```sh
zcat data/example.warc.sample.gz | less
zcat data/example.warc.wet.gz | less
```

In `less`, type `/WARC-Type: response` and press Enter to find a web-page
response in the WARC. In the WET, search for `/WARC-Type: conversion` to find
an extracted document. Press `n` for the next match and `q` to exit.
The initial `warcinfo` record is metadata, not the first web page.
Match pages using `WARC-Target-URI`; archive/HTTP headers are not page text.

### (a) First web page

TODO (2–3 sentences): Record its URL, whether it is currently accessible
(and when you checked), and what the page appears to be about from its HTML.

### (b) Extracted text quality

TODO (3–4 sentences): Compare the corresponding WET text. Identify unwanted
boilerplate, possible effects on model training, and useful information retained.

### (c) Context-dependent usefulness

TODO (1–2 sentences): Give one application where this page is useful training
data and one where it is not, explaining why.

### (d) Inspect 25 additional WET documents

Skip the first document already discussed above. Number the next 25 documents
in archive order. Identify language when possible, and briefly annotate each.

| Document | URL / domain | Language | Page type | Quality and other observations |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 | | | | |
| 9 | | | | |
| 10 | | | | |
| 11 | | | | |
| 12 | | | | |
| 13 | | | | |
| 14 | | | | |
| 15 | | | | |
| 16 | | | | |
| 17 | | | | |
| 18 | | | | |
| 19 | | | | |
| 20 | | | | |
| 21 | | | | |
| 22 | | | | |
| 23 | | | | |
| 24 | | | | |
| 25 | | | | |

TODO: State your criterion for a high-quality page and how many documents you
inspected before finding one. Make clear whether the count includes the initial
document from (a).

## Problem: extract_text (3 points)

Implemented in `cs336_data/extract_text.py`: try UTF-8 decoding, fall back to
Resiliparse's encoding detection when decoding fails, then extract plain text.
The supplied extraction test passes; UTF-8 and Windows-1252 examples were also
checked successfully.

For the first page, the extractor produced 10,165 characters and the matching
WET record contained 3,496 characters. On manual inspection, the WET version
looked more compact and cleaner. This observation is limited to that page;
shorter output alone does not establish better extraction quality.

Comparison command: `uv run python -m cs336_data.compare_extraction`.
TODO: Add a concrete example of the differences and extend inspection beyond
the first page before finalizing part (b).

## Problem: language_identification (6 points)

Implemented in `cs336_data/language_identification.py`. The fastText model is
loaded once; line breaks are replaced with spaces before prediction. The
function returns the top label without `__label__` and a Python float score.
Both supplied language-identification tests pass.

The review helper samples 20 of the 210 WARC-prefix responses using seed 42.
Original manual labels, model predictions, and sample indices are preserved in
`results/language_review/`. The original labels disagree with the model on
documents 3 and 8: 2/20 disagreements (10%), with 6/20 manually labeled English
(30%). Reviewing those two texts showed Dutch in document 3 and predominantly
Slovenian in document 8, supporting the model's labels rather than the original
English annotations. Correcting those labels would give 0/20 observed
disagreements and 4/20 English pages (20%), assuming the other labels are correct.
The original CSV is preserved unchanged; only the two disagreements were
independently rechecked. This is a small sample of an archive prefix, not an
estimate of performance over all Common Crawl.

TODO: Write the downstream-limitations response, finalize reviewed labels,
and justify a tentative English-filter confidence threshold.

## Problem: mask_pii (3 points)

Implemented in `cs336_data/mask_pii.py`. The three functions return the masked
text and replacement count using `re.subn`. They mask common email formats,
US phone numbers, and IPv4 addresses with components constrained to 0–255.
All five supplied PII tests pass. Ten additional checks passed for dotted/tagged
emails, existing placeholders, phone formatting, unrelated short/long numbers,
IPv4 boundary values, and invalid IPv4 candidates.

These are practical patterns rather than exhaustive validators. Phone country
codes/extensions and all valid email syntaxes are not fully supported.
TODO: Write the downstream-limitations response and inspect 20 randomly
selected modified documents for false positives and false negatives.

## Problem: harmful_content (6 points)

TODO: Implementation/test status, downstream limitations, manual evaluation of
20 examples, harmful-content fraction, and proposed thresholds.

## Problem: gopher_quality_filters (3 points)

TODO: Implementation/test status and the manual inspection requested in the handout.

## Problem: quality_classifier (15 points)

TODO: Sources and sampling of positive/negative examples, preprocessing,
classifier training, labels/scores, and test status.

## Problem: exact_deduplication (3 points)

TODO: Implementation and test status.

## Problem: minhash_deduplication (8 points)

TODO: Implementation, parameter choices, and test status.

## Problem: filter_data (6 points)

TODO: Input corpus, filter order and thresholds, deduplication, retained data
statistics, measured processing time, and extrapolated full-crawl time.

## Problem: inspect_filtered_data (4 points)

TODO: Five randomly selected retained examples, five discarded/modified examples,
quality judgments, and any resulting pipeline changes.

## Problem: tokenize_data (2 points)

TODO: Script, GPT-2 tokenizer, document EOS handling, uint16 serialization,
and output token count.

## Problem: train_model (2 points)

TODO: Configuration, dataset provenance, hardware, training curve, and best
validation result. Record any deviations from the prescribed setup explicitly.
