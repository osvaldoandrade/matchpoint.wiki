# Downloads, limits, and retries

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Downloads-e-retries) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Downloads-and-retries) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Descargas-y-reintentos)**

The download obtains a binary reference for the job; identifier comparison begins only after full authentication and validation. DAT transfers use **HTTP/1.1 with verified TLS**. The OAuth client retains its own configuration.

## Choose the mode

| Mode | Use | Server requirement |
| --- | --- | --- |
| Single GET | Default; one streaming response | Complete binary DAT body |
| Parallel GET | Parts over bounded connections | Precise Range support, known size, and strong ETag |
| Multipart POST | Endpoint that requires form metadata | Explicit multipart contract |

Choose under **Settings → API → Download request**. HTTP parallelism and matching threads are independent settings.

### Parallel GET

The first request probes `Range: bytes=0-0`. A 206 response must have an exact `Content-Range`, a bounded total, and a strong ETag. Each part sends `Range` and `If-Match` and must return the same ETag/total, exact range, and exact number of bytes.

If the **initial probe** returns 200, the client consumes that same response as a single stream, without an extra GET. A later part returning 200, a missing/weak ETag, or an inconsistent version/range aborts the operation. Use Single GET when the required Range contract is not supported.

### Multipart POST

`download_form` accepts a JSON object with string values, for example:

```json
{"format":"dat","compression":"gzip"}
```

Up to 16 fields, 4,096 combined bytes; names of 1–64 bytes containing letters, numbers, `_`, `.`, and `-`; values of up to 2,048 bytes without control characters. These are persisted, **nonsecret** metadata. The form contains no binary files; authorization is in the header. The client generates the boundary and `Content-Type`.

POST is not a parallel mode and does not automatically retry an interrupted body or transient error. Initial 401 recovery is limited separately.

## Time and retry budget

| Limit | Default | Coverage |
| --- | --- | --- |
| Connection | 10 s | Establishing the connection |
| OAuth | 60 s | Token request |
| DAT total | 600 s | Requests, parts, retry waits, 401 recovery, and body reading |
| Body idle | 60 s | Waiting for the next body chunk |
| GET retries | 2 | Global DAT budget, shared across all parts |

The DAT total starts after the job's initial token acquisition and does not include in-memory decryption/decoding after the transfer. Body idle does not limit the wait for headers. Old configurations without an explicit DAT deadline use at least 600 s and preserve a longer old timeout.

GET 429/502/503/504, interruptions, and body idle share the same budget with exponential backoff and jitter. An error in each part does not multiply the number of retries. An integer `Retry-After` up to 30 s is honored; larger values, dates, or invalid instructions end the attempt instead of bringing forward a forbidden retry.

## Recover an interrupted body

With a strong ETag and known total, the client keeps the prefix in locked RAM and requests only the suffix with Range/If-Match. The response must repeat the version, range, total, and count. Without a safe validator, the prefix is zeroed before restarting the full GET. A 200 during single-stream recovery replaces the prefix; parallel parts still require an exact 206.

Consistent headers/body do not replace AES-GCM and checksums. Redirects and transparent `Content-Encoding` are rejected: serve the DAT's GZip as binary bytes, without intermediate HTTP recompression.

## After retries are exhausted

The prepared job remains available for **R** or `job resume`. HTTP 504 is a gateway response; increasing the local timeout does not change the server's deadline. A speed drop or stream reset alone does not prove rate limiting. Use status 429, Retry-After, and provider evidence to draw that conclusion.

See [Operational diagnostics](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Operations-and-diagnostics).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
