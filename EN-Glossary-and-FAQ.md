# Glossary and frequently asked questions

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)**

## Vocabulary

| Term | Meaning in MatchPoint |
| --- | --- |
| Dataset | CSV/Parquet file providing input records |
| Key | Value of the selected column, preserved in output |
| Rule | Explicit column selection, parsing, and transformation |
| DAT | Serialized matching reference artifact |
| Bloom filter | Compact, probabilistic membership structure |
| Snapshot | Validated immutable reference, identified by a fingerprint |
| Fingerprint / pin | Logical SHA-256 of the Bloom fixed to the job |
| PGMENC01 | AES-256-GCM envelope protecting the DAT in transit |
| AAD | Header authenticated by GCM without being ciphertext |
| Job | Durable unit with UUID, copied input, rule, reference, and destination |
| Checkpoint | Position, counters, and output prefix committed for resuming |
| Preload | Verified DAT in RAM for consumption by a single next job |
| Primary result | Complete file published at the destination fixed at creation |
| Export | Additional copy of a complete, verified result |
| FPP | Nominal false-positive probability of the filter design |

## Why is the command still pgm-data?

The product is called MatchPoint. The executable, crate, and storage names preserve compatibility with existing installations, scripts, and jobs.

## Can I use identifiers other than customer identifiers?

Yes. The key may represent products, devices, accounts, or events. The requirement is a representation compatible with the reference producer. See [Datasets and rules](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Datasets-and-rules).

## Does `true` confirm presence?

It indicates possible presence. Bloom filters have false positives; exact validation requires an authoritative source. `false` applies to the snapshot and agreed rules, not to an external real-time database.

## Does the application send my dataset to the server?

The matching flow obtains a token and DAT; key comparison takes place locally. Inputs and outputs remain on the local disk and need appropriate protection.

## Can I run everything noninteractively?

The CLI prepares, lists, and inspects jobs, but consumption/download commands require a hidden AES key prompt in a terminal. There are no flags or environment variables to inject it. Do not promise headless matching automation without defining another key-custody solution.

## Can I resume offline after closing the program?

There is no on-disk DAT cache. Pausing within the same process keeps the reference; after closing, resuming depends on downloading the exact snapshot again. See [Jobs and recovery](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Jobs-and-recovery).

## Can I open an encrypted local DAT with inspect?

`bloom inspect` reads unencrypted local DAT, raw/GZip according to its format. PGMENC01 is opened in the authenticated download flow. The producer must validate the envelope with a compatible implementation and the [contract vectors](https://github.com/osvaldoandrade/matchpoint/wiki/EN-PGMENC01-transport).

## Do more threads or connections always help?

No. CPU threads and HTTP parallelism affect different parts of the flow. Parsing, hashing, disk, memory, and endpoint limits may dominate. Start with the defaults and compare against a baseline.

## Where is my result?

Check the absolute path in Jobs or `job status`. New jobs fix `./result-JOB_ID.txt` to the creation directory. The folder used when resuming does not move this file. E/`job export` creates an additional copy.

## Does deleting a job delete the original dataset or external result?

No. It deletes that job's internal copy and state. It preserves the original input, external primary result, and exports. Internal deletion requires confirmation and has no undo without a backup.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
