# Getting started

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Primeiros-passos) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Getting-started) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Primeros-pasos)**

By the end of this guide, you will have validated the installation and learned how to run a complete job. The installer provides the `matchpoint` command; the name `pgm-data` remains available for the same commands.

## 1. Validate the installation without accessing services

Follow [Installation](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Installation) and confirm:

```sh
matchpoint --version
matchpoint --help
```

Create a small synthetic dataset to learn how to select the key:

```sh
mkdir matchpoint-demo
cd matchpoint-demo
cat > customers.csv <<'CSV'
customer_id,segment
customer-000042,retail
customer-000099,business
customer-000042,retail
CSV
```

You can validate the local producer without credentials:

```sh
pgm-data bloom build --input customers.csv --key customer_id \
  --transform sha256 --output reference.dat
pgm-data bloom inspect reference.dat
```

`build` generates an unencrypted native binary DAT; `inspect` checks this local file and shows metadata in JSON. Consumption by the application requires the integration described below. Do not point the encrypted download at this file without the [PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/EN-PGMENC01-transport) envelope.

## 2. Obtain the integration details

Ask the reference owner for the HTTPS token URL, HTTPS DAT URL, client ID, client secret, scope when required, and the Base64 AES-256 key. Also confirm whether the reference keys were transformed with SHA-256 and which whitespace and encoding rules were used.

Example URLs use `example.com`; replace them with your integration's approved URLs. Enter secrets only in masked fields or hidden prompts.

## 3. Open and configure the interface

```sh
matchpoint tui
```

1. In Home, press **F2**, open **Settings → API**, enter **DAT URL**, and save with **Ctrl+S**.
2. Return to Home and enter **Client ID**, **Client secret**, **Token URL**, and **DAT key**. The key is standard padded Base64 representing exactly 32 bytes.
3. Use **Sign in**. A valid token unlocks the workspace. The AES key's authenticity will be checked when the first DAT is opened.
4. Press **N**. Enter `customers.csv`, the `customer_id` key, the transformation matching the reference, and the number of threads.
5. Press **Enter**. The job prepares the input, obtains the token/DAT, validates the filter, and compares records locally.
6. In **Jobs**, confirm **COMPLETED**, check the absolute **Result** path, and press **K** to verify integrity.

The primary result is stored in `./result-JOB_ID.txt`, fixed to the directory where the job started. This destination remains the same after pausing or restarting.

## CLI alternative on macOS

```sh
pgm-data bloom configure \
  --token-url https://auth.example.com/token \
  --dat-url https://data.example.com/filter.dat \
  --client-id YOUR_CLIENT_ID --scope reference.read --oauth
pgm-data auth credentials
pgm-data match --input customers.csv --key customer_id \
  --transform sha256 --threads 4 --output results.txt
```

`auth credentials` persists credentials using the macOS Keychain. On Linux/WSL2, use the TUI login, which keeps credentials in RAM for the session. `auth credentials` requests secrets without echo. `match` requests the AES key without echo and prints the status and result destination; it does not print result lines to stdout. Read [Authentication](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Authentication-and-secrets) to understand the difference between the TUI session and CLI credentials.

**If the operation fails:** preserve the UUID, correct the cause, and resume the same job. See [Jobs and recovery](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Jobs-and-recovery).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
