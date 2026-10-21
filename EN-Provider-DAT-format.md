# Provider PGMBLOOM v1 contract

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-provedor) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Provider-DAT-format) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-proveedor)**

A read format independent of the [native format](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Native-DAT-format). The unencrypted content is raw or a single plain GZip member, with a **64-byte header**, bit array, and 32-byte SHA-256 trailer. Integers and f64 are **big-endian**.

| Offset | Bytes | Content |
| --- | --- | --- |
| 0 | 8 | ASCII `PGMBLOOM` |
| 8 | 4 | Version = 1 |
| 12 | 4 | Digest-probe algorithm = 1 |
| 16 | 4 | `k`, from 1 to 32 |
| 20 | 4 | Reserved, zero |
| 24 | 8 | `m` bits: positive and a multiple of 8 |
| 32 | 8 | Positive capacity |
| 40 | 8 | Inserted, up to capacity |
| 48 | 8 | Finite nominal FPP: `0 < p <= 0.001` |
| 56 | 8 | Reserved, zero |
| 64 | `m/8` | LSB-first bit array |
| `64 + m/8` | 32 | `SHA256(header + bits)` |

## Digest and probes

Lookup uses a 32-byte SHA-256 digest. For original input, select SHA-256. For already hashed input, select None and supply exactly 64 ASCII hexadecimal characters; uppercase and lowercase letters decode to the same bytes.

```text
h1 = uint64_be(digest[0..8])
h2 = uint64_be(digest[8..16]) OR 1
for i from 0 to k-1:
    bit = ((h1 + i*h2) mod 2^64) mod m
    test payload[bit/8] & (1 << (bit mod 8))
```

**Unsigned 64-bit wrap is mandatory**. Do not use the native format's seed/domain hashing or u128 addition. Do not hash existing hexadecimal text again. An invalid digest or empty normalized key is an error, not `false`.

## Identity and rejection

The verified trailer identifies the decoded header/payload and is the fingerprint fixed to the job. Encryption or compression changes do not replace this identity with a ciphertext hash.

Parameters are checked before allocation and must fit within the budget. Validation allows up to a 1% relative difference between the estimated design FPP and nominal FPP due to rounding `k`, while maintaining the absolute ceiling of 0.001. Inconsistent sizes, unknown version/algorithm/reserved values, extra GZip data, and invalid checksums abort the operation.

The snapshot is immutable: the native encoder does not insert into or rewrite its bits. The lookup API is fallible (`Result<bool, Error>`), and jobs propagate errors before publishing complete output.

**Implementation:** [Reader and lookups](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/format/provider.rs), [independent vectors](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/provider-v1-vectors.json).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
