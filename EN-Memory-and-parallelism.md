# Memory and parallelism

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Memoria-e-paralelismo) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Memory-and-parallelism) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Memoria-y-paralelismo)**

The transferred DAT, controlled decryption stages, and bit array use anonymous mappings locked with `mlock`. If the system does not allow memory locking, loading fails. The DAT has no fallback to a file or unlocked memory.

## Reference lifecycle

| Event | Effect |
| --- | --- |
| New OAuth job | New `client_credentials` token and DAT |
| Preload with D | One pending download, consumed by a single job |
| Pause in the same process | Filter remains associated with the same job |
| Completion, failure, or deletion | Reference released after joining workers |
| Sign out or normal exit | Session filters and key are released |
| Restart | No cache; resuming downloads the pinned snapshot again |

The last reference zeros the mapping before unmapping it. The login key may persist between jobs until logout/profile change/exit; this does not turn a job's filter into a cache reusable by other jobs.

## Size RAM

The `max_memory_mib` limit restricts resident bits, including paused jobs. The peak also includes transfer chunks, a contiguous AEAD buffer, still-compressed plaintext when applicable, decoded bits, queues, and CSV/Parquet buffers. The filter limit is not an absolute RSS ceiling.

Complete or delete paused jobs to release references. Check system locked-memory limits when `mlock` is denied. Increasing only the application limit does not increase the operating system limit.

These guarantees cover application-controlled mappings. Not all temporary HTTP/TLS/codec/cryptography buffers are locked. Privileged dumps, hibernation, and cleanup after `SIGKILL` or power loss are outside this guarantee. Inputs, checkpoints, and results remain on disk.

## Memory limit on Linux and WSL2

Check the limits of the shell that starts the application:

```sh
ulimit -Sl
ulimit -Hl
```

Bash locked-memory values are expressed in KiB. The peak of simultaneous mappings must fit within the available limit. If the hard limit already allows the required value, adjust the soft limit in the terminal before starting the application. If the hard limit is insufficient, the administrator must adjust the user/session policy according to the approved size and start a new session. Do not run the application as root to bypass the policy.

The installer does not grant capabilities to the binary or change global limits. Failure remains explicit when the reference cannot be locked.

## CPU threads

Use **New Job**, **Settings → Rules**, **T** in Jobs, or `--threads` to select 1–256 workers. The default is available CPUs capped at 32; old metadata without threads uses 1.

```sh
pgm-data match --input events.parquet --key device_id --transform sha256 --threads 8
pgm-data job resume JOB_ID --threads 4
pgm-data job threads JOB_ID --threads 2
```

The coordinator reads actual records in waves of up to 8,192, distributes chunks to persistent workers, and writes results in order. Each input queue has capacity 1; the result queue has capacity N. The filter is shared by reference and is not copied per thread.

Pause/cancellation joins all workers and commits a checkpoint. The number of threads may change between runs without changing the rule or fingerprint. More threads may worsen performance due to hashing, memory, parsing, or disk costs; compare against a one-thread baseline.

## Legacy cache policy

On the first launch under this policy, the service removes only recognized legacy cache files and writes `ram-only-v1.json`. Stop old binaries before this transition. Removing files from an SSD is not equivalent to forensic erasure of sectors.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
