# Fixtures and test contracts

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Fixtures-e-contratos-de-teste) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Fixtures-and-test-contracts) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Fixtures-y-contratos-de-prueba)**

The repository vectors are small and synthetic. They verify byte interoperability and error rejection without loading an operational reference or identifying real people.

## Native vectors

In `tests/fixtures/bloom/`, the files `python-v1-0.dat`, `python-v1-1.dat`, and `python-v1-2.dat` were generated independently using the Python standard library (`hashlib`, `struct`, `gzip`). They represent identity, SHA-256 hex, and SHA-256 raw.

Parameters: seed `00..0f`, 4,096 bits, 16 probes, capacity 4, inserted 4, target 0.001, no normalization. Synthetic keys: `00012345678`, `partner-abc`, `a:b`, and `ç`. The cases exercise leading zeros, separators, and UTF-8.

## Provider vectors

`provider-v1.dat` and `provider-v1.dat.gz` represent the same synthetic digests. Parameters: 19,176 bits (byte-aligned, not a multiple of 64), 13 probes, capacity 1,000, inserted 4, and nominal FPP 0.0001.

The [vector file](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/provider-v1-vectors.json) records digests, probe positions, and negative controls. Generation uses the `>8sIIIIQQQdQ` header, LSB-first bits, big-endian h1/h2, and u64 wrap. These files contain no real provider bits.

## PGMENC01 vectors

`aes-gcm-vectors.json` and `*-gcm*.enc` are produced using Python `cryptography` AESGCM plus `struct/hashlib`, independently of the Rust reader. The entire header is AAD, the nonce starts at offset 32, and the outer SHA closes the envelope. Trailer and whole-file hashes are recorded separately.

```sh
python3 tests/fixtures/bloom/generate_encrypted_vectors.py
```

`cryptography` is required only to regenerate these vectors. Review byte and metadata changes together. Public fixture keys and nonces must never be used in production. The empty envelope checks framing/authentication, not a usable Bloom.

## Large local datasets

Files in `test-data/` are local artifacts ignored by Git. A synthetic reference fixture uses one million lowercase hex SHA-256 values of distinct 11-digit identifiers, without punctuation, salt, or a newline in the hashed value; its CSV has a `cpf_sha256` header. For this kind of already hashed column, use `none` when querying provider DAT, avoiding double hashing.

These large files are not a dependency of the normal suite. For a new local fixture, record the seed/algorithm, count, encoding, checksum, and independent validation, without adding personal data or operational content to the repository.

## Simulated contract of the legacy library

`ContractMode::SimulatedFixtureV1` applies exclusively to the library's loopback test adapter. It is not the matching contract of the current CLI.

| Request/response | Fixture rule |
| --- | --- |
| Token | POST JSON to `/oauth/token`; Bearer response with expiration |
| Synthetic intent | POST JSON to `/v1/intent`, test `cpf` field |
| Optional idempotency | `Idempotency-Key` header with `job_id:row_id`, without an identifier |
| Response evidence | `fixture_version = 1`, `disposition = closed`, `request_id`, and optional `customer_evidence` |
| Customer evidence | `customer` / `not_customer` / null; only explicit evidence determines the boolean |

Responses outside this contract do not invent business success. Execution depends on loopback, test mode, and an explicit contract. See the [simulator](https://github.com/osvaldoandrade/matchpoint/blob/main/src/sim.rs), [domain contracts](https://github.com/osvaldoandrade/matchpoint/blob/main/src/domain/mod.rs), and [test pipeline](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/pipeline.rs).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
