# Native PGMBLOOM v1 contract

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-nativo) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Native-DAT-format) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-nativo)**

A native DAT contains a single plain GZip member, without optional filename/comment/extra fields. Decompression produces exactly a **128-byte** header and the bit array. Integers are unsigned **little-endian**; FPP is IEEE-754 little-endian f64.

| Offset | Bytes | Content |
| --- | --- | --- |
| 0 | 8 | ASCII `PGMBLOOM` |
| 8 | 2 | Version = 1 |
| 10 | 2 | Header size = 128 |
| 12 | 4 | Hash algorithm = 1 |
| 16 | 8 | Bits `m`: positive and a multiple of 64 |
| 24 | 4 | Probes `k`: 1–32 |
| 28 | 4 | Transformation: 0 UTF-8, 1 SHA-256 hex, 2 SHA-256 raw |
| 32 | 8 | Positive expected capacity |
| 40 | 8 | Inserted, up to capacity; duplicates count conservatively |
| 48 | 8 | Target FPP; default 0.001 |
| 56 | 16 | Seed |
| 72 | 8 | Payload bytes = `m / 8` |
| 80 | 32 | SHA-256 of `header[0..80] + header[112..128] + payload` |
| 112 | 4 | Flags: bit 0 = trim; all others zero |
| 116 | 12 | Reserved, zero |

## Lookup algorithm

```text
digest = SHA256(ASCII("PGMBLOOM/v1") || seed[16] || transformed_key)
h1 = uint64_le(digest[0..8])
h2 = uint64_le(digest[8..16]) OR 1
for i from 0 to k-1:
    bit = (h1 + i*h2) mod m
    test payload[bit/8] & (1 << (bit mod 8))
```

The addition is exact, **without u64 wrap**; u128 is sufficient. Bits are LSB-first. The key is a possible member only when all queried bits are set.

## Sizing and validation

The builder starts from `m = ceil(-n ln(p) / ln(2)^2)`, rounds up to a multiple of 64, uses `p=0.0008` to size against the declared `0.001` target, a minimum of 4,096 bits, and an optimal rounded `k` between 1 and 32. Parameters must satisfy the estimated FPP limit and capacity.

The production seed uses 16 random bytes. Transformation and trim are in the header and must match the consumer's rule. Version, algorithm, flags, size, GZip CRC, checksum, and memory are validated; extra bytes or unknown envelopes are errors.

This layout differs from the [provider's 64-byte header](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Provider-DAT-format), although both start with `PGMBLOOM`. The client explicitly detects the layout and does not convert one into the other.

**Implementation:** [Native format and builder](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/format.rs), [rules](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/rules.rs).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
