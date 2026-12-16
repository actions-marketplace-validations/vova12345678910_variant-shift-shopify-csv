# Variant Shift

**Find two Shopify rows that describe the same variant.** Check one CSV for repeated SKUs, stray SKU whitespace and duplicate option combinations under the same handle.

[Try the free browser checker](https://developer-release-checks.peakedart9.chatgpt.site/variant-shift/) · [Run the CLI](#run-locally) · [Use the GitHub Action](#github-action)

[![Featured in Awesome Shopify](https://img.shields.io/badge/Featured_in-Awesome_Shopify-17654b)](https://github.com/awelist/awesome-shopify) <!-- accepted-list:awelist/awesome-shopify -->
[![License: MIT](https://img.shields.io/badge/license-MIT-12654c.svg)](https://github.com/vova12345678910/variant-shift-shopify-csv/blob/main/LICENSE)
[![Verify SKU fixtures](https://github.com/vova12345678910/variant-shift-shopify-csv/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/vova12345678910/variant-shift-shopify-csv/actions/workflows/verify.yml?query=branch%3Amain)

## Run locally

The CLI and Action are free under MIT. Use Python 3.9+ with no additional packages. The example deliberately exits 1. Your files stay on the machine running the check.

```bash
git clone --depth 1 https://github.com/vova12345678910/variant-shift-shopify-csv.git
cd variant-shift-shopify-csv
python3 check.py examples/products.csv
```

```text
0 repeated SKU groups.
Records 2, 3: same handle and option values. Verify variant identity.
```

Records 2 and 3 have different SKUs but both describe a blue mug. Check the source catalog. In this example the second mug should be Red.

## Input and limits

Use one `SKU` or `Variant SKU` column. SKU matching preserves case and leading zeros. Empty SKUs are ignored. Include `Handle` or `URL handle` and Shopify option value columns for variant checks. Rows without option values are skipped for that check. Matching combinations warrant review before importing.

## GitHub Action

Replace the failing example paths with your own checked-in files. This example follows main. Pin a reviewed commit SHA for reproducible runs.

```yaml
name: Variant Shift
on: [pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: vova12345678910/variant-shift-shopify-csv@main
        with:
          candidate: examples/products.csv
```

Exit 0 means the check passed. Exit 1 flags a finding. Exit 2 indicates an input or configuration error. Run the regression tests with `python3 -m unittest discover -s tests -v`.

## Optional Studio edition

Compare before and after snapshots for removed variants, changed options and cleared fields. Share an offline HTML or JSON review. [View a sample report](https://developer-release-checks.peakedart9.chatgpt.site/samples/variant-example.html).

<!-- studio-checkout -->
[**Variant Shift Studio · $19 one-time download · USDT BEP20**](https://developer-qa-checkout-counts.peakedart9.chatgpt.site/buy/variant-shift)
<!-- /studio-checkout -->
