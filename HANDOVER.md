# Assignment 4: office Linux to home Mac

Checkpoint: 2026-12-11, implementation commit `e908d6a` on `main` in
[rrisoncai/assignment4-data](https://github.com/rrisoncai/assignment4-data).

## Resume here

Follow **Spring 2025**, keeping this repository's handout, code, and tests
together. The next exercise is **section 2.5, Problem (harmful_content)**.
The user writes the exercise implementations; assistance has been preparing
small starters, explaining APIs, reviewing code, and running focused checks.
Do not fill in later exercises just to make the full suite pass.

| Section | Current state |
|---|---|
| 2.1 `look_at_cc` | Raw data inspected; written answers and 25-document table remain unfinished |
| 2.2 `extract_text` | Implementation passes its test; first-page WARC/WET comparison performed |
| 2.3 `language_identification` | Implementation passes two tests; 20-page labels recorded; final review and threshold discussion pending |
| 2.4 `mask_pii` | Implementation passes five tests; downstream discussion and 20-example manual inspection pending |
| 2.5 onward | Not implemented |

Before this handover, all **8 tests for sections 2.2–2.4 passed on Linux**.
The full suite has 21 tests; later tests still reach `NotImplementedError`.
Mac installation and execution have not yet been verified.

## Get the code on the Mac

For a new checkout:

```sh
git clone https://github.com/rrisoncai/assignment4-data.git
cd assignment4-data
```

For an existing checkout, run `git pull --ff-only` from its directory.
Then, with `uv` installed:

```sh
uv sync --locked
```

`.python-version` pins Python 3.12. Recreate the environment on the Mac;
do not copy the Linux `.venv`. Select `.venv/bin/python` in the editor.

## Bring the data too

**Git does not contain `data/` or model binaries.** The office copy is at:

```text
/home/xiaodong/rrison/cs336/assignment4-data/data/
```

Copy that directory into the Mac checkout (about 2.1 GB at this checkpoint).
If office SSH is reachable, replace `OFFICE_HOST` below with its actual
hostname/address; the SSH login is for the office workstation, not the GPU server:

```sh
rsync -avP xiaodong@OFFICE_HOST:/home/xiaodong/rrison/cs336/assignment4-data/data/ ./data/
```

A USB/external-drive copy is also sufficient. In particular, retain:

- `data/classifiers/`: language-ID, NSFW, and toxicity fastText models.
- `data/example.warc.sample.gz` and `data/example.warc.wet.gz`: exercise inputs.
- `data/language_review/`: extracted review text and working label files.
- `data/tokenizers/gpt2/` and `data/paloma/`: prepared assets for later work.

If copying is unavailable, source URLs and SHA-256 hashes are in `assets.json`.
For the next coding exercise, download the two Dolma classifier assets to their
listed paths; the previous language-ID tests also require `lid.176.bin`.
The WARC entry is special: its source URL points to the full archive, while
the recorded hash is for a complete-record prefix. Copy the prepared sample
or reconstruct the prefix as described in `writeup.md`; downloading the whole
source file will not match that sample hash.

The original Dolma download links returned 403; the working asset URLs use
AI2's official Hugging Face mirrors. Large data stays out of Git and the
submission archive.

## Verify and continue

After restoring the classifier files:

```sh
uv run pytest tests/test_extract.py tests/test_langid.py tests/test_pii.py
```

Expected: **8 passed**. Then read section 2.5 in
`cs336_spring2025_assignment4_data.pdf` and inspect:

```text
tests/test_toxicity.py
tests/adapters.py: run_classify_nsfw, run_classify_toxic_speech
```

Those two adapters are still stubs. The models are already prepared:

```text
data/classifiers/dolma_fasttext_nsfw_jigsaw_model.bin
data/classifiers/dolma_fasttext_hatespeech_jigsaw_model.bin
```

Run the focused tests after implementing the functions:

```sh
uv run pytest tests/test_toxicity.py
```

This stage runs on CPU. Up to four remote RTX 4090 D GPUs, **indices 0–3**,
are available for later training; do not use GPUs 4–7. Final training memory
requirements and runtime have not been checked. No training job is running
as part of this handover.

## Preserve these distinctions

- The first Resiliparse extraction contained 10,165 characters versus 3,496
  in the matching WET. The user found WET cleaner on that page; no broad
  comparison across the full archive has been completed.
- `results/language_review/` preserves the original labels, predictions, and
  sample indices in Git. Original labels have two disagreements (documents
  3 and 8, both labeled English). A text review supports Dutch and Slovenian,
  respectively. Correcting those two would yield 0/20 disagreements and
  4/20 English pages, assuming the remaining labels are correct. The original
  labels have not been silently corrected; the final threshold is undecided.
- The PII patterns handle common formats, not every valid email/phone syntax.
  Ten additional PII checks passed, but the required 20-document manual
  inspection is still pending.
- The available WARC is a 210-response prefix, not the full 1.12 GB archive
  and not a representative sample of Common Crawl. The 81 MB WET is complete.
- The Wikipedia reference-URL list remains inaccessible from the office
  network (proxy 502; remote connection also timed out). Retry from home
  before the quality-classifier exercise. No replacement data was selected.
- The full 5,000-WET corpus is approximately 375 GB compressed and was not
  downloaded. Storage planning and a small pipeline pilot remain necessary.

See `SETUP.md` for asset locations, test commands, and setup verification;
see `writeup.md` for recorded observations and outstanding deliverables.
