# Operations and diagnostics

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Operacao-e-diagnostico) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Operations-and-diagnostics) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Operacion-y-diagnostico)**

Start with the job UUID, **LIVE ACTIVITY** phase, and last message. A lack of row progress during OAuth or download does not mean local matching is stuck.

## Diagnostics by symptom

| Symptom | What to check | Next action |
| --- | --- | --- |
| Home remains locked | Token URL, identity, secret, scope, and valid Bearer response | Correct and try Sign in again |
| Base64 key rejected | Standard padded Base64 and exactly 32 decoded bytes | Enter the correct key in the masked field |
| Slow headers | Phase, clock, last status, and DAT deadline | Wait within the deadline or pause; do not confuse this with body idle |
| DAT 401 | Authorization and profile | Correct the session; automatic recovery is limited |
| Persistent 429 | Retry-After and provider limits | Reduce load and respect service policy |
| Persistent 502/503/504 | Gateway/provider health and deadlines | Correct on the service side; then resume the same UUID |
| Interrupted body | Received/expected bytes, static category, and retry budget | Use bounded recovery; preserve the job |
| Inconsistent ETag or Range | Actual endpoint support for parallel mode | Switch to Single GET or correct the server |
| Invalid PGMENC01 header/length/SHA | Envelope and bytes delivered by the server | Correct the file/transfer before changing the key |
| GCM failure after valid SHA | Key, nonce, AAD, and producer | Sign out with L and correct the key/source; do not ignore the tag |
| Invalid Bloom after GCM | Raw/GZip format, internal header, checksum, and limits | Correct the DAT; do not use HTML/JSON as the body |
| Incompatible rule or invalid digest | Transformation, trim, and selected column | Correct the dataset/rule and create a job when necessary |
| Different fingerprint on resume | Offered snapshot vs. pinned snapshot | Restore the original or create another job |
| Locked memory denied | System limit, resident RAM, and paused jobs | Release references/adjust capacity; do not create an on-disk fallback |
| Destination already exists | Primary/export path and possible links | Choose a new destination; do not overwrite |
| Disk full or permission issue | Space for the snapshot, partial file, and result | Correct storage and resume the preserved checkpoint |
| Job is in use | Another run holds the lock | Pause/close the owner before resuming or deleting |

## Safe recovery procedure

1. Pause or wait for the worker to stop.
2. Record the UUID, phase, HTTP status, time, and static category without including secrets or identifiers.
3. Check `pgm-data job status JOB_ID` and the result path.
4. Correct the cause; preserve the input, checkpoint, and filter identity.
5. Run `pgm-data job resume JOB_ID` or use R in the TUI.
6. Confirm `COMPLETED`, check `job checksum`, and only then use the output as complete.

Do not manually edit pins, counters, or hashes to force a resume. Do not turn a failure into a negative result.

## Logs and local diagnostics

`matching/events.log` records lifecycle events, phases, and categories without key values or credentials. `pgm-data doctor` is local: present configuration and a verified preload do not prove current API availability.

Avoid sharing `job status` or input files without review; they may reveal paths and work metadata. Summarize evidence using the minimum required fields. Use the [glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ) to align terms with the team responsible for the producer.

## Files to preserve

Preserve the complete job directory and its checkpoints, external configuration, and results outside storage. For reinstallation, see [macOS distribution](https://github.com/osvaldoandrade/matchpoint/wiki/EN-macOS-distribution). The backup contains neither DAT nor the AES key; recovering a job after restarting still depends on the original snapshot.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
