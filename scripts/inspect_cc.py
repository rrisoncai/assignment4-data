"""Display archive records for manual inspection, without filtering their text."""

import argparse

from fastwarc.warc import ArchiveIterator, WarcRecordType


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", help="Path to a WARC or WET gzip archive")
    parser.add_argument("--limit", type=int, default=26)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")

    record_types = WarcRecordType.response | WarcRecordType.conversion
    with open(args.archive, "rb") as stream:
        for index, record in enumerate(
            ArchiveIterator(stream, record_types=record_types), start=1
        ):
            print(f"\n{'=' * 20} Document {index} {'=' * 20}")
            print(f"URL: {record.headers.get('WARC-Target-URI')}")
            print(f"Record ID: {record.headers.get('WARC-Record-ID')}")
            print(record.reader.read().decode("utf-8", errors="replace"))
            if index >= args.limit:
                break


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        pass  # The pager may close before all requested records are displayed.
