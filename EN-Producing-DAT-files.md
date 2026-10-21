# Produce and serve a DAT

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Producao-de-DAT) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Producing-DAT-files) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Produccion-de-DAT)**

The producer defines the reference; the consumer must use the same key selection, representation, and transformation. The supplied builder generates the **native PGMBLOOM v1** format in GZip. It does not rewrite provider-format snapshots.

## Generate and check the native format

```sh
pgm-data bloom build --input members.csv --key member_id \
  --transform sha256 --output native.dat
pgm-data bloom inspect native.dat
```

You can also use Parquet. The builder uses native rule defaults; explicitly specify the shared rules. It sizes with headroom for the declared 0.1% target, a minimum of 4,096 bits and 1 to 32 probes, and rejects capacity overflow.

`build` and `inspect` handle local files **without an encrypted envelope**. The current CLI has no encryption subcommand. The external producer must wrap the complete DAT bytes in [PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/EN-PGMENC01-transport) for application downloads.

## Integration responsibilities

| Item | Requirement |
| --- | --- |
| Encoding | UTF-8 identifiers or an agreed representation; no implicit normalization |
| Rules | Same column, trim, and transformation in producer/consumer |
| Format | [Native](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Native-DAT-format) or [Provider v1](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Provider-DAT-format), with correct headers and checksums |
| Encryption | AES-256-GCM; entire header as AAD; unique nonce per key |
| Transport | HTTPS, binary body, no redirect, no automatic Content-Encoding |
| Authorization | JSON token contract and Bearer accepted by the client |
| Versioning | Snapshot and fingerprint stable during a download and available for resuming |
| Optional Range | Strong ETag and exact 206 responses; required only for parallel mode/safe recovery |

Share the AES key through an appropriate channel outside the Wiki. The client never sends it during the download. A new GCM nonce may generate different ciphertext for the same Bloom; job identity is the fingerprint of the **verified unencrypted Bloom**, not the SHA of the entire encrypted file.

## Validate before making it available

1. Generate independent vectors for the header, hash, and probes.
2. Check the local DAT with `bloom inspect` and compare parameters/fingerprint.
3. Check the envelope, AAD, and outer SHA using an independent implementation.
4. Test a controlled integration with known synthetic keys and negative controls.
5. Validate actual size/memory limits and the snapshot policy for resuming.

Do not publish real reference bits, identifiers, credentials, or keys in the repository. The [project fixtures](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Fixtures-and-test-contracts) are synthetic and intended for interoperability, not operational use.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
