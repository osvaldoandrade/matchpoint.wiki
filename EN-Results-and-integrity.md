# Results and integrity

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Resultados-e-integridade) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Results-and-integrity) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Resultados-e-integridad)**

A complete job produces **one line per input record**, in the same order, including duplicates. The written key is the original, even when lookup uses trim or SHA-256.

```text
customer-000042: true
customer-000099: false
customer-000042: true
"key:with:separator": false
```

The examples show the syntax; they do not assert that these keys are present in a reference.

## Interpret the boolean

| Value | Interpretation |
| --- | --- |
| `false` | The probes exclude the key from the reference, under the same representation rules |
| `true` | All queried bits are present; a false positive is possible |

Native DAT declares a false-positive target of 0.1%. The provider reader accepts a nominal target up to this limit. This is a probabilistic design property, not a guaranteed observed rate in every file. Positives that require certainty need validation against an authoritative source. The result describes the snapshot, not a real-time database.

The file has no header. Keys with colons, backslashes, quotes, control characters, or surrounding whitespace use JSON string escaping before `: true|false`. This keeps one physical line per record, including keys from multiline CSV.

## Primary result and export

| Operation | Destination |
| --- | --- |
| New Job, `match`, `job create` | `./result-JOB_ID.txt`, fixed to the creation directory |
| `match --output FILE` | Selected primary file |
| `match --output DIRECTORY` | Existing directory with a UUID-generated filename |
| E or `job export` | Additional copy; defaults to the current directory |
| Historical job without `output_path` | Original internal location |

Jobs displays the **absolute** result path. Resuming from another folder does not change the primary destination. Exporting to the primary file itself verifies and reports the same file without copying it.

Final publication is atomic and does not overwrite an existing destination, including dangling symbolic links. Cross-filesystem copying uses exclusive staging at the destination. Partial files remain in job storage and are not complete results.

## Confirm integrity

```sh
pgm-data job status JOB_ID
pgm-data job checksum JOB_ID
pgm-data job export JOB_ID --output verified-copy.txt
```

Confirm `COMPLETED` and `SHA-256 MATCH`. `checksum` checks the copied input and published result; for incomplete jobs, it checks the committed partial file when applicable. Export requires a complete state and successful verification.

Checksums detect corruption and changes; they do not prove the producer's identity. The GCM envelope authenticates the DAT using the shared key. A parsing, key, checksum, or I/O error stops the job; it is never translated into `false`.

Deleting a job's state preserves the external primary result and its exports. Keep these outputs according to your retention policy: they contain the original keys in text, without application encryption.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
