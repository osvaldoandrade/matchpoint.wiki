# PGMENC01 transport contract

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-PGMENC01-transport) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Transporte-PGMENC01)**

The DAT delivered to the application is an authenticated **AES-256-GCM** envelope. All integers are unsigned **big-endian**. The unencrypted payload is a native or provider DAT, raw/GZip according to its format.

## HTTP body structure

```text
header[32] || nonce[12] || ciphertext[N] || GCM_tag[16] || SHA256_trailer[32]
total length = N + 92
```

| Offset | Bytes | Content |
| --- | --- | --- |
| 0 | 8 | ASCII `PGMENC01` |
| 8 | 4 | Version = 1 |
| 12 | 4 | Algorithm = 1, AES-256-GCM |
| 16 | 8 | Length `N` of the serialized unencrypted DAT |
| 24 | 8 | Reserved, zero |
| 32 | 12 | Nonce/IV |
| 44 | N | Ciphertext |
| `44 + N` | 16 | GCM tag |
| `60 + N` | 32 | SHA-256 of all preceding bytes |

The entire header `body[0..32]` is the **AAD**. The nonce must be unique for every encryption with the same key.

## Mandatory validation order

1. Require at least 92 bytes and validate the magic, version, algorithm, and reserved zeros.
2. Validate, without overflow, that `N + 92` equals the body length.
3. Compare `SHA256(body[0..len-32])` with the trailer `body[len-32..len]`.
4. Open GCM with a 32-byte key, nonce `body[32..44]`, ciphertext/tag `body[44..len-32]`, and **the exact AAD `body[0..32]`**.
5. Only then authenticate the internal layout, decompress when applicable, and validate Bloom checksum/limits.

The SHA-256 of the entire file differs from the trailer and does not replace GCM. An attacker who recalculates the public SHA must still pass GCM authentication.

## Key and failures

The entered key is standard padded Base64 representing exactly 32 bytes, normally 44 characters. The **HTTP body is binary**, not Base64. There is no password derivation, CBC, automatic algorithm selection, variable-length nonce/tag, or fallback to empty AAD/missing header.

An incorrect key, header, size, SHA, nonce, ciphertext, or tag stops loading. An encrypted session does not accept a plaintext response as fallback. The key stays local and is never part of an HTTP request, Settings, or a job.

The fingerprint used for resuming is the digest of the verified Bloom, **not** the PGMENC01 trailer or the hash of the entire ciphertext. Two envelopes with different nonces may represent the same logical reference.

## Interoperability

See [independent synthetic vectors](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/aes-gcm-vectors.json) and the [Python generator](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/generate_encrypted_vectors.py). The empty vector validates only authenticated framing and is not a valid Bloom. Public test keys are not operational credentials.

**Implementation:** [GCM validation and opening](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
