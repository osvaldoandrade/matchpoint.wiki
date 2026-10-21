# macOS distribution

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Distribuicao-macOS) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-macOS-distribution) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Distribucion-macOS)**

The Makefile provides user installation, binaries, packages, and a disk image. Generating a `.pkg` or `.dmg` locally is not equivalent to a signed, notarized, and published version.

## Available targets

| Target | Result |
| --- | --- |
| `make build` | Release binary for the current machine |
| `make dist` | Binary in `dist/` and SHA256SUMS |
| `make pkg` | Unsigned component package |
| `make dmg` | Image with a package, checksum, and documentation link |
| `make sign` | Attempts an available Developer ID Application signature |
| `make notarize NOTARY_PROFILE=...` | Submission to notarytool and stapling |
| `make verify-dist` | Checks checksums and lists the package payload |
| `make install` / `make uninstall` | User binary installation/removal |

Package identifiers and paths remain in the `pgm-data` namespace. The default target name is `aarch64-apple-darwin`; the `TARGET` variable **labels the file** and does not configure cross-compilation by itself. Build in the intended environment/architecture or explicitly arrange a compatible toolchain before distributing another target.

## Produce a local package

```sh
make dist
make pkg
make dmg
make verify-dist
```

`pkgbuild`, `hdiutil`, `codesign`, and `notarytool` require suitable Apple tools. The version used for names and metadata comes from `VERSION`; keep it aligned with the manifest. The generation command does not install the package on the system.

The payload uses `/usr/local/pgm-data`, with an access link when permitted. The preinstall refuses to replace a foreign binary at the access location. The supplied uninstall removes only intended installation paths and preserves user data directories.

## Signing and notarization

Use existing Keychain identities and a previously configured notarytool profile. Do not put passwords, Apple tokens, or private certificates in shared command variables, commits, or the Wiki. The signing target reports when it cannot find an identity; a target-completed message does not prove a valid signature.

notarytool receives the already produced DMG. Check the signature, notarization acceptance, stapling, final checksums, and a real installation before calling the artifact ready for distribution. If you modify an artifact after generating `SHA256SUMS`, regenerate and verify that artifact's checksum.

## Updates, data, and returning to a version

Stop the application and preserve a consistent copy of jobs, preferences, and external results before switching binaries. The current policy does not store DAT on disk; an old binary with a cache must not run simultaneously. Reverting the executable does not restore a removed snapshot, session secrets, or deleted internal data.

Keep the last validated artifact and its checksum outside `dist/` before using `make clean`, because that target removes `target/` and `dist/`. The font license and attribution remain in `assets/fonts/` in the source.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
