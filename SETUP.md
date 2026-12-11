# Assignment 4 self-study setup (Spring 2025)

Read [the handout](cs336_spring2025_assignment4_data.pdf) and record answers in
[writeup.md](writeup.md). Exercise implementations belong in `cs336_data/`;
connect them through the existing stubs in `tests/adapters.py`.

## Environment

Python is pinned to 3.12 in `.python-version`: the locked PyTorch 2.7.0 build
does not support Python 3.14. Use the existing dependency lock:

```sh
uv sync --locked
uv run pytest --collect-only -q
```

Select `.venv/bin/python` as the editor interpreter. The early exercises run
on CPU. No remote GPU training is needed while implementing the filters.

## Data locations

All downloaded data is under the Git-ignored `data/` directory. Asset source
URLs, sizes, and SHA-256 hashes are recorded in `assets.json` after verification.

| Local path | Purpose |
|---|---|
| `data/example.warc.sample.gz` | Complete records from the start of the handout's WARC, including 210 web-page responses |
| `data/example.warc.wet.gz` | Full matching extracted-text archive |
| `data/classifiers/lid.176.bin` | fastText language identification |
| `data/classifiers/dolma_fasttext_nsfw_jigsaw_model.bin` | Dolma NSFW classifier |
| `data/classifiers/dolma_fasttext_hatespeech_jigsaw_model.bin` | Dolma toxicity classifier |
| `data/paloma/tokenized_paloma_c4_100_domains_validation.bin` | GPT-2-tokenized validation data; raw uint16, not an NPY file |
| `data/tokenizers/gpt2/` | Official GPT-2 tokenizer files for offline loading |

The Dolma models use AI2's official Hugging Face mirrors because the original
Dolma links return HTTP 403. The Paloma mirror is the one referenced by
[Stanford's current download script](https://github.com/stanford-cs336/assignment4-data/blob/main/scripts/download_data.py).
Using these asset mirrors does not change the 2025 handout or tests.

The automatic `from_pretrained("gpt2")` download failed on this network, so
the official tokenizer files were downloaded directly and verified locally.
When implementing tokenization, load them without another network request:

```python
AutoTokenizer.from_pretrained("data/tokenizers/gpt2", local_files_only=True)
```

The WARC sample contains a prefix of the original archive, not a random sample
of Common Crawl. See `writeup.md` for its exact download boundaries.

For easier reading, this helper prints numbered records and their URLs. It
does not perform the extraction/filtering exercises or annotate the documents:

```sh
uv run python scripts/inspect_cc.py data/example.warc.sample.gz --limit 1 | less
uv run python scripts/inspect_cc.py data/example.warc.wet.gz --limit 26 | less
```

The first WET document corresponds to part (a); documents 2–26 are the 25
additional examples for part (d). UTF-8 decoding uses replacement characters
for invalid bytes in this display helper; the original archive bytes are retained.

## Work order and focused tests

| Problem | Points | Test command / deliverable |
|---|---:|---|
| `look_at_cc` | 4 | Inspect raw data and fill in the writeup |
| `extract_text` | 3 | `uv run pytest tests/test_extract.py` |
| `language_identification` | 6 | `uv run pytest tests/test_langid.py` |
| `mask_pii` | 3 | `uv run pytest tests/test_pii.py` |
| `harmful_content` | 6 | `uv run pytest tests/test_toxicity.py` |
| `gopher_quality_filters` | 3 | `uv run pytest tests/test_quality.py -k gopher` |
| `quality_classifier` | 15 | `uv run pytest tests/test_quality.py -k classify_quality` |
| `exact_deduplication` | 3 | `uv run pytest tests/test_deduplication.py -k exact_line` |
| `minhash_deduplication` | 8 | `uv run pytest tests/test_deduplication.py -k minhash` |
| `filter_data` | 6 | Pipeline, timing, and corpus statistics |
| `inspect_filtered_data` | 4 | Manual inspection and filter revisions |
| `tokenize_data` | 2 | GPT-2 tokenization, uint16 output, token count |
| `train_model` | 2 | Training curve and validation result |

The unimplemented adapters raise `NotImplementedError`; baseline failures are
expected. Passing the unit tests does not replace the handout's manual
inspections and written responses.

## Later-stage preparation limits

- The original Wikipedia reference-URL list is currently unreachable from this
  machine (proxy HTTP 502). Retry the [handout's source](https://nlp.stanford.edu/data/nfliu/cs336-spring-2024/assignment4/enwiki-20240420-extracted_urls.txt.gz)
  before starting `quality_classifier`. No alternative corpus has been silently
  substituted, and the quality classifier has not been trained for you.
- The full 5,000-file corpus is approximately 375 GB compressed, exceeding the
  approximately 194 GB free on this local disk at setup time. Only the exercise
  sample is downloaded. Choose storage and run a small pipeline pilot before
  downloading a larger corpus.
- The staff training config still contains cluster-specific paths. Set the
  training/validation paths when preparing the training run. Its GPU memory
  requirements and runtime on the available RTX 4090 D GPUs remain untested.
- `test_and_make_submission.sh` excludes `data/` so downloaded archives are
  not bundled into a submission.

## Setup verification

Verified on 2026-12-11:

- `uv sync --locked` succeeds with Python 3.12.12 and the original lockfile.
- Key packages import: PyTorch 2.7.0, NumPy 1.26.4, fastText 0.9.3,
  FastWARC/Resiliparse 0.15.2, and pytest 8.3.5.
- All 21 tests collect. The initial baseline reported 21 failures caused by
  the original `NotImplementedError` adapters. At the section 2.4 checkpoint,
  extraction, language identification, and PII masking are implemented; their
  eight tests pass. Later exercise adapters remain unimplemented.
- All three pretrained classifiers load and make a prediction. This checks
  file usability, not classifier quality on the assignment data.
- Both Dolma files and the Paloma file match their Hugging Face LFS SHA-256
  hashes. The validation file contains 9,761,402 uint16 IDs within GPT-2's
  vocabulary range; its equivalence to the inaccessible 2025 cluster copy
  has not been independently verified.
- Both crawl files pass gzip validation. The inspection helper displays one
  WARC response and 26 WET documents, with matching first-document URLs.
  Readable copies are saved as `data/inspection_warc_1.txt` and
  `data/inspection_wet_26.txt`.
- GPT-2 tokenizer loading works offline: 50,257 tokens, EOS ID 50256, and a
  text encode/decode round trip succeeds. NLTK's `punkt_tab` resource is cached
  in the user's NLTK data directory and `word_tokenize` works.
- The submission script passes a Bash syntax check; no submission archive or
  GPU training run has been produced.
