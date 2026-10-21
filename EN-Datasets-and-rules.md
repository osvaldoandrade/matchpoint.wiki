# Datasets and matching rules

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Datasets-e-regras) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Datasets-and-rules) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Datasets-y-reglas)**

The identifier domain is unrestricted: customers, devices, products, accounts, or events. Select one column and reproduce exactly the representation used by the reference producer.

## Accepted formats

| Format | Key selection | Notes |
| --- | --- | --- |
| CSV | Exact header name or 1-based `#N` | Header, delimiter, and trim are explicit |
| Headerless CSV | `#N` | Use `--headers false` |
| Parquet | Exact name or `#N` of a top-level column | UTF-8 strings or integers with a decimal representation |

The Parquet reader projects only the selected column in batches of up to 8,192 rows. It supports uncompressed, Snappy, GZip, LZ4, Zstd, and Brotli. Nulls, floats, and nested keys are rejected. Use strings when leading zeros are part of the identity.

The CSV parser respects quotes, escapes, and multiline fields. It does not split the file into raw lines for parallel processing. An empty key, missing column, duplicate selected header, or invalid CSV stops the operation. Keys must contain 1 to 4,096 UTF-8 bytes.

## Choose the transformation

| Reference | Input | Transformation |
| --- | --- | --- |
| Native | UTF-8 bytes used without hashing | `none`, if that is how the DAT was produced |
| Native | Identifiers to transform into SHA-256 hex | `sha256`, matching the producer |
| Native | Identifiers to transform into a binary digest | `sha256-raw`, matching the producer |
| Provider v1 | Original identifiers | `sha256` or `sha256-raw` |
| Provider v1 | SHA-256 digest already represented as 64 hex characters | `none` |

For native DAT, hex and binary digests are different representations. For provider DAT, the lookup uses the 32 digest bytes; existing hex text is decoded directly. Do not apply SHA-256 a second time to an already hashed column.

`--trim true` removes surrounding Unicode whitespace **only for lookup**. There is no automatic removal of punctuation, case conversion, or numeric conversion of strings. The result preserves the original key. A native DAT carries transform/trim and rejects incompatible rules.

## Examples

```sh
pgm-data match --input customers.csv --key customer_id --transform sha256
pgm-data match --input hashes.csv --key customer_sha256 --transform none
pgm-data match --input events.parquet --key device_id --transform sha256 --threads 8
pgm-data match --input legacy.csv --key '#2' --headers false --delimiter ';'
pgm-data match --input keys.tsv --key identifier --delimiter tab --trim true
```

Matching commands request the AES key through a hidden prompt and use the previously configured source. For composite keys, first generate a deterministic string column and agree with the producer on the order, separator, encoding, and escaping.

## Preparation and identity

The job copies the input to its storage and records SHA-256, the rule, and the count. A resume validates the fixed copy and rule. Changing the original file after preparation does not change the job's copy. Reserve space for the original dataset, internal copy, and result.

See [Results and integrity](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Results-and-integrity) and [Producing DAT files](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Producing-DAT-files).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
