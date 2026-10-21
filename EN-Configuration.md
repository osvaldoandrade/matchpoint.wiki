# Configuration

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Configuracao) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Configuration) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Configuracion)**

Endpoints start empty and are configured externally. Matching preferences are stored in `matching/settings.json` inside the data directory. Use the TUI or `bloom configure`; avoid editing files while work is active.

## API tab

| Field / JSON key | Default | Limits or rule |
| --- | --- | --- |
| DAT URL / `dat_url` | empty | HTTPS; no credentials, query, or fragment |
| Token URL / `token_url` | empty | Common to acquisition and renewal |
| Client ID / `client_id` | empty | Up to 256 bytes; no control characters/surrounding whitespace |
| Scope / `scope` | empty | Optional; up to 2,048 bytes |
| OAuth / `oauth` | `false` | Home uses the authenticated flow |
| Bearer / `bearer` | `false` | Configured through the `bloom token` prompt |
| Download MiB / `max_download_mib` | 256 | 1–4,096 MiB |
| Decoded MiB / `max_memory_mib` | 512 | 1–4,096 MiB; resident filter budget |
| OAuth deadline / `timeout_seconds` | 60 | 1–3,600 s |
| DAT deadline / `download_timeout_seconds` | 600 | 1–3,600 s |
| Body idle / `download_idle_seconds` | 60 | 1–3,600 s |
| Download request / `download_mode` | `single` | `single`, `parallel`, `multipart` |
| Range part MiB / `download_part_mib` | 16 | 1–128 MiB |
| Parallel requests / `download_parallelism` | 4 | 1–16 |
| GET retries / `download_retries` | 2 | 0–5, shared across the entire DAT |
| Form fields / `download_form` | `{}` | Up to 16 nonsecret fields; 4,096 bytes total |
| Loopback / `allow_http_loopback` | `false` | HTTP only on loopback hosts for testing |

The download limit counts the transferred body; maximum filter memory is not the total process peak. Read [Memory and parallelism](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Memory-and-parallelism).

In Settings, **Tab** moves and scrolls through fields, arrows or **Space** change selectors, and **Ctrl+S** saves. Changes to the DAT, scope, download mode, or form fields require a new login. Change the session's client ID, secret, token URL, and AES key by signing out with **L** and signing in again on Home.

## Rules tab

| Field | Default | Rule |
| --- | --- | --- |
| Column / `rule.column` | `#1` | Exact name or 1-based index |
| Header / `rule.headers` | `true` | CSV |
| Delimiter / `rule.delimiter` | comma | One ASCII character or tab in the CLI |
| Transformation / `rule.transform` | `none` | `none`, `sha256`, `sha256-raw` |
| Trim / `rule.trim` | `false` | Affects lookup; output preserves the original key |
| Checkpoint / `checkpoint_rows` | 100,000 | 1–1,000,000 rows |
| Threads / `threads` | Available CPUs, maximum 32 | 1–256 |

New jobs copy the rules. Existing jobs preserve their rule and fingerprint; threads can be changed when the job is stopped.

## Secrets and Appearance

**Secrets** shows session/token status and **Renew token**. It is not an editor for the client secret or AES key. **Appearance** controls presentation; see [Terminal interface](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Terminal-interface). None of these preferences should contain secrets in free text.

## File compatibility

`url` is still accepted as a read alias for `dat_url`. The old `reset_token_url` is read, but is not used to send credentials and is omitted when saving. Old profiles with different token and refresh destinations need a new login. Unknown fields in `settings.json` are rejected.

**Implementation:** [Settings](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/mod.rs), [URL validation](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/source.rs).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
