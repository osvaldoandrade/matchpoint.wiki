# Authentication and secrets

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Autenticacao-e-segredos) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Authentication-and-secrets) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Autenticacion-y-secretos)**

The integration uses a token URL and a DAT URL. The token URL handles acquisition and renewal; the DAT uses Bearer authorization and delivers a PGMENC01 body. There is no per-identifier HTTP request in the matching flow.

## Interactive session and CLI

| Data | Home / TUI | Explicit CLI |
| --- | --- | --- |
| Client ID and URLs | Configuration metadata | Configuration metadata |
| Client secret and refresh token | Session memory; Home does not access Keychain | `auth credentials` uses Keychain on macOS |
| Access token | RAM | Process RAM |
| Optional static bearer | Does not replace Home login | `bloom token` uses a hidden prompt and Keychain |
| AES key | Masked input, locked session memory | Hidden prompt for each process |

The client secret, token, and AES key are not arguments, environment variables, multipart form fields, Wiki content, or dataset data. The AES key never goes into Settings, Keychain, job metadata, or an HTTP request.

## Token URL contract

The client sends **POST with JSON**; it does not assume a generic OAuth endpoint with form encoding. The integration must accept this contract:

| Field | Acquisition | Renewal |
| --- | --- | --- |
| `grant_type` | `client_credentials` | `refresh_token` |
| `client_id` | Configured identity | Same identity |
| `client_secret` | Secret entered in the prompt | Profile secret |
| `scope` | Included if nonempty | Included if nonempty |
| `refresh_token` | Absent | Available refresh token |

An accepted response requires a successful HTTP status, valid JSON, a usable `access_token`, a case-insensitive `token_type` equal to `Bearer`, and an integer `expires_in` between 1 and 604,800 seconds. `refresh_token` is optional and may rotate. The body is limited to 64 KiB. HTTP 2xx alone does not authenticate.

## Renewal and binding

- Expiration triggers renewal at the same endpoint.
- A DAT 401 allows one authentication recovery on the initial request.
- `invalid_grant` allows one acquisition attempt using client credentials.
- Signing out with **L** ends the local session, without calling revocation or deleting jobs.
- Profile changes invalidate resident secrets and the preload; they do not automatically copy credentials between destinations.

The profile binds credentials and downloads to storage, DAT URL, token URL, client ID, and scope. Do not supply a different refresh destination: the client has no such contract.

## DAT key

Use standard padded Base64 that decodes to exactly **32 bytes**. This is the raw AES key, without password derivation. Login validates the syntax; only DAT GCM authentication confirms that the key matches the reference.

An incorrect key requires signing out and signing in again with the correct key. Header, length, or SHA failures are envelope/transfer problems and must be corrected before attributing the failure to the key. See the [PGMENC01 contract](https://github.com/osvaldoandrade/matchpoint/wiki/EN-PGMENC01-transport).

## Protection boundaries

Application-controlled DAT and key mappings are locked and zeroed on normal release. Not all internal library buffers are locked. Inputs, job copies, and exports retain original identifiers on disk and are not encrypted by the application. Protect storage according to the sensitivity of the data.

**Implementation:** [Matching authentication](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/auth.rs), [key and envelope](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
