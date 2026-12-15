# Variant Shift Shopify SKU Check

[![Featured in awesome-shopify](https://img.shields.io/badge/Featured_in-awesome--shopify-17654b)](https://github.com/awelist/awesome-shopify) <!-- accepted-list:awelist/awesome-shopify -->

<!-- studio-checkout -->
[![Buy Studio Edition ($49) — Instant Download](https://img.shields.io/badge/Buy%20Studio%20Edition%20%C2%B7%20%2449-Instant%20Download-086149?style=for-the-badge)](https://app.lava.top/products/adc61fed-a162-4a59-b43f-2902aa189191)

**Variant Shift Agency** · Before you overwrite products, compare two CSVs for missing variants and changed options. [Try the free browser checker](https://developer-release-checks.peakedart9.chatgpt.site/variant-shift/)
<!-- /studio-checkout -->

[![License: MIT](https://img.shields.io/badge/license-MIT-12654c.svg)](https://github.com/vova12345678910/variant-shift-shopify-csv/blob/main/LICENSE)
Free checker and CLI under MIT. Paid downloads are licensed separately.

Find repeated Shopify SKUs without losing leading zeros. The free Action reports exact CSV record numbers in one export.


**Paid edition** — Compare snapshots for missing variants, changed options and cleared fields. Export HTML and JSON.

```text
Before  [exit 1]  '001' — records 2, 3
After   [exit 0]  0 repeated SKU groups.
```

Change the second SKU from 001 to 1. Confirm with the catalog owner before changing any real SKU.

**Median 28.90 ms · p95 45.67 ms** · First output line shown for each run. 40 local processes on macOS ARM64, Python 3.11.0, corrected fixture, one warm-up. Includes process startup. Nearest-rank p95 is the 38th sorted duration. These timings describe this small check only.

[![Verify SKU fixtures](https://github.com/vova12345678910/variant-shift-shopify-csv/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/vova12345678910/variant-shift-shopify-csv/actions/workflows/verify.yml?query=branch%3Amain)

## Reproduce the result

Run in a fresh clone using Bash. The example creates or replaces the named fixture files. The first check intentionally exits 1.

```bash
printf '%s' 'Handle,Variant SKU
shirt,001
coat,001
' > products.csv
python3 check.py products.csv
printf '%s' 'Handle,Variant SKU
shirt,001
coat,1
' > products.csv
python3 check.py products.csv
```

## Run the free check in CI

Save as `.github/workflows/release-check.yml`. Commit your input files or adjust the paths to your own checked-out data.

```yaml
name: Release check
on: [pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: vova12345678910/variant-shift-shopify-csv@ff24a39269b9f134a00df97a2888e994a9340c1e
        with:
          candidate: 'products.csv'
```

## What the paid report adds

The Agency fixture flags an option change from Ocean to Deep Ocean for SKU 001 and a missing Green variant. Comparing the baseline to itself clears the report.

**Illustrative cost calculation** — At $60 per hour, avoiding 50 minutes of manual review is worth $50. Measure the actual time saved against your normal review.

## File format and limitations

Check one Shopify product CSV for repeated nonempty SKUs. Matching is exact and case-sensitive, so the SKU values `001`, `1` and ` 001` stay distinct. Duplicate SKUs can be intentional. The checker reports their CSV record numbers for review. It reads legacy `Variant SKU` and current `SKU` headers, including UTF-8 BOM, quoted commas and multiline fields.

Run `python3 check.py products.csv` with Python 3.9 or later. Exit 0 means no duplicates, 1 means repeated SKUs, and 2 means unreadable or malformed input.

Try this two-row CSV locally with the free checker:

```csv
Handle,Variant SKU
shirt,001
coat,001
```

Save it as `products.csv` and run `python3 check.py products.csv`. The checker reports `'001' — records 2, 3` and exits 1. Change the coat SKU to `1` and rerun. The checker reports `0 repeated SKU groups.` and exits 0.

[View the HTML report produced by the paid example](https://developer-release-checks.peakedart9.chatgpt.site/samples/variant-example.html).

**Included sample guarantee.** The paid example compares three before and two after variants. It reports the option change from Ocean to Deep Ocean for SKU 001, the missing Green variant, and the cleared vendor and barcode. Baseline against itself produces zero findings.

Variant Shift ($49 one-time agency license) compares two snapshots and exports an offline HTML review and JSON findings. It flags matching-handle overwrite risks, missing variants, ambiguous option/SKU matches and option changes. The buyer supplies two CSV files and chooses a new output directory.

[Buy Variant Shift Agency · $49 one-time license](https://app.lava.top/products/adc61fed-a162-4a59-b43f-2902aa189191)

Read Shopify’s guidance on matching-handle overwrite, omitted columns and option value changes. [Shopify product imports](https://help.shopify.com/en/manual/products/import-export/import-products)
