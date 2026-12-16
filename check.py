"""Find repeated, case-sensitive Shopify SKUs. Runs locally with Python 3."""
import argparse
import csv
from collections import defaultdict


def scan(path, findings=None):
    seen = {}
    if findings is None:
        findings = []
    csv.field_size_limit(16 * 1024 * 1024)
    groups = defaultdict(list)
    with open(path, newline="", encoding="utf-8-sig") as source:
        reader = csv.reader(source, strict=True)
        headers = [field.strip().lower() for field in next(reader, [])]
        matches = [i for i, field in enumerate(headers) if field in ("sku", "variant sku")]
        if len(matches) != 1:
            raise ValueError("Expected one SKU or Variant SKU column.")
        handle = next((headers.index(h) for h in ("handle", "url handle") if h in headers), None)
        opts = [i for i, h in enumerate(headers) if h.replace(" ", "") in
                ("option1value", "option2value", "option3value")]
        for record, fields in enumerate(reader, 2):
            if not any(fields):
                continue
            if len(fields) != len(headers):
                raise ValueError(f"CSV record {record} has the wrong number of fields.")
            sku = fields[matches[0]]
            if sku and sku.strip() != sku:
                findings.append(f"Record {record}: check surrounding whitespace in SKU.")
            if handle is not None and fields[handle].strip() and opts:
                values = tuple(fields[i].strip() for i in opts)
                if any(values):
                    key = (fields[handle].strip(), values)
                    if key in seen:
                        findings.append(f"Records {seen[key]}, {record}: same handle and option values. Verify variant identity.")
                    else:
                        seen[key] = record
            if sku:
                groups[sku].append(record)
    return {sku: records for sku, records in groups.items() if len(records) > 1}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export")
    args = parser.parse_args()
    try:
        findings = []
        duplicates = scan(args.export, findings)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(2, f"{error}\n")
    for sku, records in duplicates.items():
        print(f"{sku!r} — records {', '.join(map(str, records))}")
    print(f"{len(duplicates)} repeated SKU groups.")
    for message in findings[:50]:
        print(message)
    if duplicates or findings:
        print("Caught a bug before production? Star this free checker on GitHub: https://github.com/vova12345678910/variant-shift-shopify-csv")
    raise SystemExit(1 if duplicates or findings else 0)
