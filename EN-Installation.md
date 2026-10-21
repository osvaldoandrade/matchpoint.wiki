# Installation

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Instalacao) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Installation) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Instalacion)**

Install from the terminal. The script prepares the build tools, retrieves the project source, and installs **MatchPoint** for your user. Matching remains local.

| System | Path |
| --- | --- |
| macOS | Bash, Apple tools, and a local Rust build |
| Linux | Bash and distribution packages; Debian/Ubuntu, Fedora, Arch, or openSUSE |
| Windows | PowerShell → Ubuntu on **WSL2** → the same Linux installer |

## macOS and Linux

Run as a normal user in an interactive terminal:

```sh
curl --proto '=https' --tlsv1.2 -fsSL https://raw.githubusercontent.com/osvaldoandrade/matchpoint-install/main/install.sh | bash
```

When it finishes, open another terminal and run:

```sh
matchpoint --version
matchpoint tui
```

**First use:** on macOS, complete the Apple Command Line Tools installation dialog and repeat the command. If CMake is missing, it is obtained from the official distribution with a SHA-256 checksum. On Linux, the installer uses `sudo` only to install build packages; the build and executables belong to the user. The initial download requires `curl` to be available already.

## Windows with WSL2

In **PowerShell**:

```powershell
curl.exe --proto '=https' --tlsv1.2 -fSL https://raw.githubusercontent.com/osvaldoandrade/matchpoint-install/main/install.ps1 -o install-matchpoint.ps1
if ($LASTEXITCODE -eq 0) { powershell -NoProfile -ExecutionPolicy Bypass -File .\install-matchpoint.ps1 }
```

The bootstrap checks for Ubuntu and requests WSL2. On first use, Windows may require administrator privileges, virtualization to be enabled, and a restart. Open Ubuntu once, create your normal Linux user, exit, and repeat the command. Installation and restart steps follow the [official Microsoft procedure](https://learn.microsoft.com/en-us/windows/wsl/install).

Then open **Ubuntu** and use `matchpoint tui`. The application and Rust reside inside Linux. Windows files are accessible at `/mnt/c`; keep job state and the clone on the Linux filesystem, inside your home directory, to preserve locks and file semantics. This workflow does not provide a native `.exe`.

To select an already installed distribution:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\install-matchpoint.ps1 -Distribution Ubuntu-24.04
```

## Source access and tools

The small [matchpoint-install](https://github.com/osvaldoandrade/matchpoint-install) repository distributes only the scripts. The [application source](https://github.com/osvaldoandrade/matchpoint) is public; the default clone does not require a GitHub login.

If your environment requires Git authentication, existing credentials are reused. When necessary, the installer obtains the official GitHub CLI, verifies its checksum, and opens the standard browser login flow. The installer does not request tokens as parameters. In a noninteractive terminal with restricted access, configure Git access before installing.

Rust follows the exact version in `rust-toolchain.toml`, currently **1.94.0**. An existing compatible toolchain is reused; if necessary, the installer uses the [official rustup](https://rust-lang.github.io/rustup/installation/index.html), without changing your default toolchain. The build runs `cargo build --locked --release --bin pgm-data --target-dir target`.

Installation may take a few minutes on the first run and requires network access, space for dependencies, and build memory. Configure URLs, credentials, and the DAT key in the TUI as described in [Getting started](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Getting-started).

## Destinations and options

| Content | Default destination |
| --- | --- |
| `matchpoint` and `pgm-data` commands | `~/.local/bin` |
| Managed clone | `~/.local/share/matchpoint/source` |
| Per-commit executables and auxiliary tools | `~/.local/lib/matchpoint` |
| Record of the commit and Rust version used | `~/.local/share/matchpoint/installation.txt` |
| PATH configuration | `~/.local/share/matchpoint/env` |

The installer adds an identified line to Bash/Zsh profiles and preserves profiles that are symlinks. It prints how to activate PATH in the current terminal. To inspect the script or pass options, download it first:

```sh
curl --proto '=https' --tlsv1.2 -fSL https://raw.githubusercontent.com/osvaldoandrade/matchpoint-install/main/install.sh -o install-matchpoint.sh
bash install-matchpoint.sh --help
bash install-matchpoint.sh --prefix "$HOME/.local" --no-path
```

| Option | Effect |
| --- | --- |
| `--prefix /absolute/path` | Changes the clone, tools, and command destinations |
| `--ref TAG_OR_COMMIT` | Builds the selected Git reference; default `main` |
| `--skip-system-deps` | Requires build tools to be installed already |
| `--no-path` | Preserves shell profiles; invoke the executable by its absolute path |

If a `pgm-data` from `make install` or another installer already exists, the new workflow refuses to overwrite it. Remove it using the mechanism that installed it or select another prefix. Do not use `make uninstall` to remove this installer's symlinks.

## Update and return to a version

Repeat the same installation command. The installer rejects clones with local changes, directories without an ownership marker, and commands from other installers. A failed build preserves the previous executable. Earlier versions remain in `lib/matchpoint/versions`.

To return to an approved commit, run `bash install-matchpoint.sh --ref COMMIT` again. The code is rebuilt before the commands are switched. Before updating, close the application and preserve your jobs.

## Failures and diagnostics

The last line reports `result`, `stage`, and `elapsed_seconds`. Correct the reported cause and run again; never put passwords, tokens, or keys in diagnostic commands.

| Situation | Action |
| --- | --- |
| Repository access denied | Confirm that the account in use has access and that GitHub login is complete |
| Apple tools being installed | Complete the dialog and run again |
| WSL requests a restart or user | Complete the Windows/Ubuntu step and repeat |
| Clone with local changes | Preserve your work before updating; the installer does not reset it |
| Another installer running | Wait; after a forced shutdown, confirm that no process is active before removing the empty `lib/matchpoint/install.lock` directory |
| Build failed | Check the first Cargo message, network access, and available space; the previous executable remains |
| `matchpoint` not found | Open a new terminal or load the `share/matchpoint/env` file printed by the installer |
| DAT fails at `mlock` | See [Memory and parallelism](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Memory-and-parallelism); installing the program does not change system memory limits |

## Where data is stored

The data namespace remains `pgm-data`; installing or updating does not configure credentials or move datasets, jobs, or results.

| Environment | Default directory |
| --- | --- |
| macOS | `~/Library/Application Support/pgm-data` |
| Linux and WSL2 | `$XDG_DATA_HOME/pgm-data` or `~/.local/share/pgm-data` |
| Explicit override | Value of `PGM_DATA_HOME` |

A relative `PGM_DATA_HOME` is resolved from the process. For an isolated environment, use an absolute path. `matchpoint doctor` checks local information; it does not validate server access.

## Manual build and packages

The previous workflow remains available for development:

```sh
git clone https://github.com/osvaldoandrade/matchpoint.git
cd matchpoint
cargo build --locked --release --bin pgm-data
./target/release/pgm-data --help
```

For `.pkg`, `.dmg`, and the Ghostty launcher, see [macOS distribution](https://github.com/osvaldoandrade/matchpoint/wiki/EN-macOS-distribution) and [Terminal interface](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Terminal-interface).

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
