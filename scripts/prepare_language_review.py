"""Prepare 20 reproducible examples for manual language review (no labels supplied)."""

import csv
import json
import random
from pathlib import Path

from fastwarc.warc import ArchiveIterator, WarcRecordType

from cs336_data.extract_text import extract_text_from_html_bytes
from cs336_data.language_identification import identify_language


def main():
    root = Path(__file__).resolve().parents[1]
    source = root / "data/example.warc.sample.gz"
    output = root / "data/language_review"
    if output.exists():
        raise FileExistsError(f"Keeping existing review files and labels: {output}")

    pages = []
    with source.open("rb") as stream:
        for record in ArchiveIterator(stream, record_types=WarcRecordType.response):
            pages.append((record.headers.get("WARC-Target-URI"), record.reader.read()))

    seed = 42
    selected = sorted(random.Random(seed).sample(range(len(pages)), 20))
    examples = []
    for index in selected:
        url, html = pages[index]
        text = extract_text_from_html_bytes(html)
        language, score = identify_language(text)
        examples.append((index + 1, url, text, language, score))

    output.mkdir()
    with (output / "documents.txt").open("w") as f:
        for number, (index, url, text, _, _) in enumerate(examples, start=1):
            f.write(f"\n{'=' * 20} Document {number} {'=' * 20}\n")
            f.write(f"WARC response number: {index}\nURL: {url}\n\n{text}\n")

    with (output / "labels.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["document", "manual_language", "notes"])
        writer.writerows((number, "", "") for number in range(1, 21))

    with (output / "predictions.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["document", "predicted_language", "confidence"])
        writer.writerows((number, language, score)
                         for number, (_, _, _, language, score)
                         in enumerate(examples, start=1))

    metadata = {
        "source": str(source.relative_to(root)),
        "population": "HTTP response records in the downloaded WARC prefix, not all Common Crawl",
        "population_size": len(pages),
        "seed": seed,
        "sample_size": 20,
        "response_numbers": [index + 1 for index in selected],
    }
    (output / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"Prepared 20 of {len(pages)} responses in {output}")
    print("Read documents.txt and fill labels.csv before opening predictions.csv.")


if __name__ == "__main__":
    main()
