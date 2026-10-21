# MatchPoint

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio)**

### Local matching. Your data under your control.

Compare identifiers from **CSV and Parquet** files against large reference collections. Each job uses an authenticated DAT and an immutable in-memory reference; matching takes place locally, preserving order, duplicates, and the original keys.

**[Install with one command](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Installation)** · **[Get started](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Getting-started)** · **[Command reference](https://github.com/osvaldoandrade/matchpoint/wiki/EN-CLI-reference)** · **[Solve a problem](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Operations-and-diagnostics)**

---

## Find your way

| I want to… | Read |
| --- | --- |
| Install and run my first comparison | [Installation](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Installation) → [Getting started](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Getting-started) |
| Work in the terminal interface | [Interface and shortcuts](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Terminal-interface) |
| Prepare data and interpret results | [Datasets and rules](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Datasets-and-rules) · [Results and integrity](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Results-and-integrity) |
| Configure the integration and protect secrets | [Configuration](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Configuration) · [Authentication](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Authentication-and-secrets) |
| Pause, resume, or recover a job | [Jobs and recovery](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Jobs-and-recovery) · [Diagnostics](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Operations-and-diagnostics) |
| Integrate a DAT producer | [Producing DAT files](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Producing-DAT-files) · [PGMENC01 contract](https://github.com/osvaldoandrade/matchpoint/wiki/EN-PGMENC01-transport) |
| Understand and develop the project | [Architecture](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Architecture) · [Development](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Development-and-testing) |

## What the result means

```text
customer-000042: true
customer-000099: false
customer-000042: true
```

`false` indicates absence from the queried reference when the producer and consumer use the same rules. `true` indicates **possible presence**: Bloom filters allow false positives. The supported nominal limit is **0.1%**; this is not a guarantee of accuracy for each record. The values above illustrate the format only.

Input, authentication, or integrity errors stop the operation. A partial result is not a complete result.

## Identity and compatibility

The product is called **MatchPoint**. The installer adds the `matchpoint` command. The compiled executable, Rust package, and storage namespace remain `pgm-data`, preserving existing commands and data. Interface labels remain in English; this Wiki explains the workflow in English.

The operational reference is the behavior of version **0.1.0**. Use the sidebar to browse all guides and contracts.
