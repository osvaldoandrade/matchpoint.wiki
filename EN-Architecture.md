# MatchPoint architecture

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Arquitetura) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Architecture) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Arquitectura)**

MatchPoint is a local application with a CLI and TUI over the same matching service. The network obtains a token and a DAT reference; dataset identifiers are compared **locally**, without per-record HTTP calls.

```mermaid
flowchart TB
    O[Operator] --> UI[TUI and CLI]
    UI --> S[Matching service]
    S --> I[CSV or Parquet copying and validation]
    I --> J[(Job and checkpoint on disk)]
    S --> A[OAuth]
    A --> P[Token endpoint]
    S --> D[Bounded DAT download]
    D --> R[DAT endpoint]
    D --> G[PGMENC01 and AES-GCM]
    G --> V[Validate PGMBLOOM]
    V --> M[Immutable reference in locked RAM]
    I --> C[Reading and ordering coordinator]
    M --> W[Worker pool]
    C --> W
    W --> C
    C --> J
    J --> F[Atomic result publication]
```

## Boundaries and responsibilities

| Area | Responsibility | Code |
| --- | --- | --- |
| Executable entry point | Select current commands, logging, and terminal | [main](https://github.com/osvaldoandrade/matchpoint/blob/main/src/main.rs) |
| CLI | Options, hidden prompts, and output destinations | [matching/cli](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/cli.rs) |
| TUI | Login, navigation, forms, activity, and jobs | [matching/ui](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/ui.rs) |
| Configuration | Limits, rules, and external metadata | [matching/mod](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/mod.rs) |
| Authentication | Profile, tokens, and bounded renewal | [matching/auth](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/auth.rs) |
| Transfer | HTTP, retries, and exact recovery | [matching/download](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/download.rs) |
| Reference | GCM, formats, RAM, and ownership | [crypto](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs), [source](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/source.rs) |
| Data | CSV/Parquet, representation, and key output | [dataset](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/dataset.rs), [rules](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/rules.rs) |
| Execution | Pinning, checkpoint, pool, and publication | [jobs](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/jobs.rs), [parallel](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/parallel.rs), [output](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/output.rs) |

Remote processing/SQLite components remain in the library for compatibility and tests. They do not define the matching commands routed by `src/main.rs` and should not be used to describe the current workflow.

## Design invariants

- A job fixes its input, rule, reference, and destination; resuming does not silently change this identity.
- All workers share one immutable filter allocation.
- Order and duplicates survive parallelism.
- Input, transport, GCM, checksum, or rule errors end the operation before complete publication.
- Downloaded DAT and the decoded reference are not cached on disk.
- Credentials and preload are bound to the exact source/authentication profile.
- Publication and export preserve existing destinations.

## Decisions and consequences

The Bloom reduces representation cost, but positives are probabilistic. Snapshot pinning provides resume consistency, but requires that snapshot to remain available after restarting. Locked RAM protects controlled mappings, but loading fails if the system denies `mlock`. Durable input and checkpoints enable recovery, but require disk space and protection for the original identifiers.

These contracts live in this Wiki alongside their operational consequences: [Memory](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Memory-and-parallelism), [Recovery](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Jobs-and-recovery), and [Results](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Results-and-integrity).

## Decision: source installation and WSL2

**Context.** The application depends on Unix locks and locked memory. The source is public on GitHub, and installation must start with a terminal command. The goal is to enable command-based installation without changing data or credential custody.

**Decision.** Distribute only `install.sh` and `install.ps1` in an accessible bootstrap repository. The Unix installer clones the application, uses the exact Rust version and Cargo.lock, and publishes per-user commands. Windows uses Ubuntu on WSL2, an explicit choice to preserve Unix behavior. The installer is opt-in; it does not run at application startup.

**Alternatives.** A native `.exe` requires porting locks and memory; signed per-platform packages require a separate pipeline. They remain outside this workflow. The dedicated script repository keeps a distribution address separate from the application source.

**Invariants and trust boundaries.** The user trusts the scripts, approved source, Rust toolchain, dependency registries, and official tool distributions. Files are obtained over HTTPS with a timeout; GitHub CLI and CMake have pinned versions and checksums checked before extraction. Login uses the standard GitHub flow; no secret is an installer argument. Git and Cargo may use the user's existing configuration. There is no privileged build, telemetry collection, or change to job data.

**Threat model.** The assets are the user's executables/clone, shell profiles, Git credentials, and application data. The adversary considered is an unauthorized source, corrupted download, or incompatible preexisting path. The prefix must be private and belong to the installing user; another process with the same UID can change its files. The bootstrap maintainer account, official upstreams, Git/Cargo, and local configuration remain trust boundaries. A checksum obtained from the same upstream detects corruption, but is not an independent signature against compromise of that upstream.

| Category | Treatment |
| --- | --- |
| Spoofing | HTTPS and GitHub authentication when the environment requires authorized access |
| Tampering | Tool checksums, Cargo.lock, commit identity, ownership, and symlink rejection |
| Repudiation | Local commit/Rust receipt and per-phase status; this is not a signed audit trail |
| Information disclosure | Standard GitHub login; the installer does not receive DAT secrets; diagnostics without credentials |
| Denial of service | Downloads with timeouts, an exclusive installation lock, and manual retry after failure |
| Elevation of privilege | sudo restricted to system packages; Cargo and the application run as a normal user |

**Consequences.** The first build uses network, CPU, memory, and disk. System packages may request sudo; macOS/WSL may require an interactive step and repeating the command. Installations have a marked namespace, a managed clone, and per-commit versions. Directories without ownership, destination symlinks, and unrelated executables are rejected. New code replaces the executable only after building and responding to `--version`.

**Operation and rollback.** Output records the phase, status, and duration; the receipt records the commit and Rust version. There is no permanent installation service, dashboard, or remote alert. Rollback rebuilds an approved commit with `--ref`; a build failure keeps the previous executable. An installer change is reverted through a normal commit, without rewriting history. Details are in [Installation](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Installation).

### Publication authorization of 20/10/2026

The maintainer explicitly approved this publication with the reply **“Autorizo.” (“I authorize.”)** after receiving the scope of [PR #1](https://github.com/osvaldoandrade/matchpoint/pull/1), commit `f2ed73d`, and the risk record. Authorization covers the merge, script distribution, and this Wiki update. When confirming final visibility, the maintainer explicitly chose **“Manter público” (“Keep public”)** for the application source.

The one-time exception waives, for this publication, the two human approvals (one senior/CODEOWNER) and full evidence of the structural coverage targets of 90% of changes/85% of the package and 70% mutation. These metrics were not measured; seven detected behavioral mutants are a sample, not equivalent to a complete score.

The [approved CI run](https://github.com/osvaldoandrade/matchpoint/actions/runs/39526526876) passed on macOS, Linux, Windows PowerShell, and security. Real builds and installations on macOS/Linux, 19 installer contracts, five PowerShell contracts, and 253 Rust tests per platform were validated. There was no complete installation on a real Windows/WSL host. The publication entered `main` through commit `8f0b56c`, after CI for commit `4c81e67` passed. The exception does not change policy for future changes.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
