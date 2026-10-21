# Jobs, pausing, and recovery

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Jobs-e-recuperacao) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Jobs-and-recovery) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Jobs-y-recuperacion)**

A job is the durable unit of work: UUID, input copy, rules, filter fingerprint, primary destination, counters, and checkpoint. Resume this unit instead of recreating it after every failure.

## States and resuming

| State | Operational meaning |
| --- | --- |
| `PREPARED` | Input prepared; may be waiting for download or first run |
| `RUNNING` | Matching has started; after interruption, requires resuming and validation |
| `PAUSED` | Coordinated stop with a committed checkpoint |
| `PREPARE_FAILED` | Local processing failure recorded; correct the cause and resume |
| `COMPLETED` | Final result published; subsequent queries verify integrity |

Download or validation failures before processing may leave the job in its previously saved state. Therefore, also consider the activity phase and error message; the state name alone does not identify every cause.

```mermaid
flowchart LR
    A[Prepare input] --> B[PREPARED]
    B --> C[Obtain and validate DAT]
    C --> D[RUNNING]
    D --> E[PAUSED]
    E --> C
    D --> F[COMPLETED]
    D --> G[PREPARE_FAILED]
    G --> C
```

## Pause and resume

In the TUI, **P** requests a safe stop, and **R** resumes the selected job after the worker stops. In the CLI, **Ctrl+C** requests coordinated cancellation.

```sh
pgm-data job list
pgm-data job status JOB_ID
pgm-data job resume JOB_ID --threads 4
```

Checkpoints are committed every 100,000 records by default and when pausing. They preserve the CSV position or Parquet row offset, counters, and SHA-256 of the output prefix. A resume removes any uncommitted bytes before continuing.

**In the same process**, a paused job keeps its filter in RAM. **After exiting**, the token/DAT must be obtained again and the original filter's fingerprint reproduced. There is no on-disk DAT cache for offline resuming. If the server offers only a new snapshot, restore the exact snapshot or create another job.

## Failure during download

If the input has already been prepared, the UUID remains in Jobs: correct the source, authentication, or network and press **R**. Failures before preparation return the New Job form for correction. Read [Downloads and retries](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Downloads-and-retries) before changing limits.

## Deletion

In the TUI, **X/Delete** opens confirmation with Cancel selected. In the CLI:

```sh
pgm-data job delete JOB_ID --yes
```

This removes only that job's input copy, metadata, checkpoint, and internal outputs, releasing the paused filter. It preserves the original dataset, external primary result, and exports. Removing state is irreversible without your own backup.

Jobs in use are protected by stable locks. If deletion is interrupted after staging the directory, the next launch attempts to finish only recognized staging entries in `matching/deleting/`. Do not edit UUIDs or follow symbolic links to force cleanup.

## Backup

Pause or close the application, copy its data directory as a consistent unit, and copy external results separately. Do not rely on job backups to retain DAT or the AES key: these values are not persisted. Preserve the ability to obtain the exact snapshot from the provider.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
