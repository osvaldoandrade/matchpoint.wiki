# CLI reference

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Referencia-CLI) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-CLI-reference) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Referencia-CLI)**

The executable is `pgm-data`. Each command accepts `--help`; `-h` shows short help, and `--help` includes the available examples.

## Main commands

| Command | Result |
| --- | --- |
| `pgm-data tui` | Opens Home and the interactive session |
| `pgm-data doctor` | Shows local source configuration, jobs, and the preload in RAM |
| `pgm-data manual` | Plain-text manual, suitable for piping |
| `pgm-data manual --roff` | Manual in Unix man format |
| `pgm-data --version` | Executable version |
| `pgm-data match --input FILE` | Prepares and runs a durable job |

Without a subcommand, the TUI opens when stdout is a terminal; without a terminal, the program exits with code 2. `manual` works without opening storage or Keychain.

## Configuration and authentication

```sh
pgm-data bloom configure --token-url https://auth.example.com/token \
  --dat-url https://data.example.com/filter.dat \
  --client-id YOUR_CLIENT_ID --scope reference.read --oauth
pgm-data auth credentials
pgm-data auth get-token
pgm-data auth refresh-token
pgm-data bloom download
```

`bloom configure` accepts `--dat-url` (`--url` is an alias), `--token-url`, `--client-id`, `--scope`, `--oauth [true|false]`, and `--allow-http-loopback [true|false]`. Omitted options preserve the saved value. The old `--reset-token-url` is accepted only when it is equal to the common token URL; a separate renewal URL is rejected.

`auth credentials` requests the client secret and optional refresh token in hidden prompts. `bloom token` configures a static bearer through a hidden prompt. There are no flags for tokens, secrets, or the AES key. Commands that download/consume DAT request the AES key in an interactive terminal for each process.

## Matching and rules

```sh
pgm-data match --input customers.csv --key customer_id \
  --transform sha256 --threads 8 --output results.txt
pgm-data match --input events.parquet --key device_id --transform sha256
pgm-data match --input keys.csv --key '#2' --headers false --delimiter ';'
```

| Option | Values and behavior |
| --- | --- |
| `--input FILE` | CSV or Parquet; required |
| `--output FILE_OR_DIRECTORY` | Primary destination; default `./result-JOB_ID.txt` |
| `--key NAME` | Exact column name or 1-based index, such as `'#2'`; alias `--key-column` |
| `--headers true\|false` | Presence of a CSV header |
| `--delimiter CHAR\|tab` | ASCII CSV separator |
| `--transform none\|sha256\|sha256-raw` | Lookup representation |
| `--trim true\|false` | Remove surrounding whitespace only for lookup |
| `--threads N` | 1–256 workers; uses the saved default if omitted |

Rules omitted by `match` and `job create` use the saved defaults. For the `bloom build` producer, the defaults are the native ones. Protect `'#2'` with quotes in the shell.

## Jobs

```sh
pgm-data job create --input customers.csv --key customer_id --transform sha256
pgm-data job list
pgm-data job status JOB_ID
pgm-data job run JOB_ID --threads 4
pgm-data job resume JOB_ID --threads 8
pgm-data job threads JOB_ID --threads 2
pgm-data job checksum JOB_ID
pgm-data job export JOB_ID --output exported-results.txt
pgm-data job delete JOB_ID --yes
```

`run` and `resume` have the same behavior. Jobs can be selected by UUID or an unambiguous prefix. `create` fixes the destination to the creation directory; it has no `--output`. `match --output` lets you choose the primary destination. `job export` creates an additional copy and uses the current directory by default. The CLI pauses with **Ctrl+C**; the current interface has no `job pause` subcommand.

## Producer and inspection

```sh
pgm-data bloom build --input members.csv --key member_id \
  --transform sha256 --output native.dat
pgm-data bloom inspect native.dat --max-memory-mib 512
```

These operations work on unencrypted local files. `inspect` shows JSON, including `wire_format`, parameters, and the fingerprint. It does not decrypt PGMENC01.

## Outputs and codes

| Code | Meaning |
| --- | --- |
| 0 | Command completed; a graceful pause may also return 0 |
| 1 | Runtime error |
| 2 | Clap argument error or interactive launch without a terminal |

To confirm complete processing, check `job status` and require `state = COMPLETED`; code 0 alone is not enough. Matching lines are stored in the result file, not stdout.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
