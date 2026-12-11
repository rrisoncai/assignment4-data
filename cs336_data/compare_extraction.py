from fastwarc.warc import ArchiveIterator, WarcRecordType
from cs336_data.extract_text import extract_text_from_html_bytes

with open("data/example.warc.sample.gz", "rb") as f:
    for record in ArchiveIterator(f, record_types=WarcRecordType.response):
        url = record.headers.get("WARC-Target-URI")
        html_bytes = record.reader.read()
        text = extract_text_from_html_bytes(html_bytes)

        print(f"URL: {url}\n")
        print(text)
        break  # Start with the first page.