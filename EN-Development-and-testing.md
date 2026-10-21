# Development and testing

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Desenvolvimento-e-testes) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Development-and-testing) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Desarrollo-y-pruebas)**

The crate and binaries retain the `pgm-data` namespace. The product and its documentation use **MatchPoint**. Project source uses the [MIT license](https://github.com/osvaldoandrade/matchpoint/blob/main/LICENSE), also declared as `license = "MIT"` in the manifest. `publish = false` keeps publication to the crates registry disabled; this does not change the license. The third-party VGA font retains its CC BY-SA 4.0 license and attribution in `assets/fonts/`.

## Prepare the environment

```sh
git clone https://github.com/osvaldoandrade/matchpoint.git
cd matchpoint
cargo build --locked --bin pgm-data
cargo run --locked --bin pgm-data -- --help
```

The project pins Rust 1.94.0, including rustfmt and Clippy. Use `Cargo.lock`. After the first dependency fetch, `--offline` allows verification with the local cache.

## Verification before publication

```sh
bash -n install.sh
python3 tests/installers.py
pwsh -NoProfile -File tests/installers.Tests.ps1
cargo fmt --all -- --check
cargo clippy --locked --all-targets --all-features -- -D warnings
cargo test --locked --all-targets --all-features
cargo build --locked --release --bin pgm-data --bin pgm-bench
```

CI in `.github/workflows/ci.yml` runs formatting, Clippy, installer contracts, and tests on macOS and Linux for pushes and pull requests. The security job runs RustSec/Cargo Audit and Gitleaks with redacted output. A Windows job checks the PowerShell bootstrap with simulated WSL; this does not prove installation on a real Windows host. The release build above is an additional local check; it does not replace publication or distribution signing.

On Linux, tests with large filters require a sufficient locked-memory limit. CI increases this limit only in the test process; user installation does not change system policy. The PowerShell test requires PowerShell to be available and does not install WSL.

## What evidence the tests cover

| Area | Verification |
| --- | --- |
| Formats and cryptography | Independent vectors, headers, checksums, GCM/AAD, and corruption rejection |
| Data | Multiline CSV, Parquet/codec/projection, strings, order, duplicates, and key errors |
| Network | Local HTTP fixtures, retries, Range, ETag, deadlines, and interruption recovery |
| Session | Login, credentials in RAM, renewal, profile changes, and secret flag rejection |
| Jobs | Checkpoint, pause, resume, reference pinning, publication, and export without overwriting |
| Memory and concurrency | Shared reference, mlock denial, workers, and cleanup |
| Interface | Rendering at different sizes, focus, forms, help, and navigation |
| Installer | Real Git in a fixture, update, invalid ref, paths with spaces, denied authentication, checksum, build failure, ownership, lock, and PATH |
| Package | Installation/uninstall restricted to intended paths |

Synthetic fixtures and loopback servers do not prove acceptance by a real service. Render tests do not replace a session in a native terminal. Verify each integration and platform in its context.

If a sandbox prevents loopback `bind` with `PermissionDenied`, run the same tests in an authorized environment that allows local servers. Do not remove scenarios or change their meaning to bypass this limitation.

## Focused tests and performance

```sh
cargo test --locked --test matching_outputs
cargo test --locked --test matching_auth
cargo test --locked --test resident_parallel
cargo run --locked --release --bin pgm-bench -- --rows 1000000
```

The benchmark uses local synthetic data. Record hardware, format, row count, rules, threads, and filter size to compare results. A synthetic measurement does not guarantee throughput with real data.

## Hygiene and contribution

Local datasets and artifacts in `test-data/`, `target/`, and `dist/` are not committed to Git. The `tests/fixtures/` directory contains only small synthetic vectors. Use Gitleaks before publishing changes to credentials, examples, or fixtures, and review the files staged for commit.

Keep integrated help and CLI examples compatible with the executable. Update this Wiki alongside behavior changes and follow [Maintaining the Wiki](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Maintaining-the-Wiki). Third-party licenses and attribution remain with their respective assets; the VGA font is CC BY-SA 4.0 and remains unmodified.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
