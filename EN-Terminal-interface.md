# Terminal interface

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Interface-terminal) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Terminal-interface) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Interfaz-de-terminal)**

Open `pgm-data tui` or run `pgm-data` in an interactive terminal. Home starts at **Sign in**. Actions that need the reference become available only after authentication.

## Workflow

```mermaid
flowchart LR
    A[Sign in] --> B[Home]
    B --> C[New Job]
    C --> D[Preparation and DAT]
    D --> E[Jobs and activity]
    E --> F[Complete result]
    B --> G[Settings]
    E --> H[Pause]
    H --> E
```

**New Job** contains the dataset path, key column, transformation, and threads. Header, delimiter, and trim defaults are in **Settings → Rules**. The job retains a copy of those rules, even if the defaults are changed later.

## Shortcuts by context

| Context | Key | Action |
| --- | --- | --- |
| Any screen | F1 | Open the searchable manual |
| Any screen | Ctrl+C | Exit with coordinated cancellation and cleanup |
| Home before login | F2 | Open advanced configuration |
| Home | N / J / S | New Job / Jobs / Settings |
| Authenticated Home | L | End the local session |
| Home | Tab / Shift+Tab, arrows | Select an option |
| Jobs | ↑ / ↓ | Select a job |
| Jobs | R / P | Run or resume / pause safely |
| Jobs | T | Change threads for a stopped job |
| Jobs | K / E | Verify checksums / export an additional copy |
| Jobs | X or Delete | Open deletion confirmation |
| Jobs | D | Preload the DAT for the next job |
| Forms | Tab / Shift+Tab | Move between fields |
| Forms | Ctrl+U | Clear the focused field |
| Settings | Ctrl+S | Save the current tab |
| Outside editors | Q | Exit |

Letters typed in a field are text; shortcuts should not be used as though the field were outside editing mode. **Esc** returns or cancels depending on context. In deletion confirmation, **Cancel** is the initial option.

## Command palette

Outside forms, `/` opens suggestions. Use the arrows to select, **Tab** to complete, **Enter** to execute, and **Esc** to close.

```text
/new      /jobs      /settings   /help
/download /run       /pause      /threads
/token    /refresh   /delete     /quit
```

The palette exposes application actions. Secrets and arbitrary arguments do not belong there. `/token` and `/refresh` require an authenticated session.

## Read activity

**LIVE ACTIVITY** distinguishes input copying and reading, token retrieval, waiting for DAT headers, transfer/retry, decryption, verification, and matching. It shows real elapsed time even when the server has not sent any bytes yet. An unknown total does not produce an artificial percentage.

## Manual and appearance

In F1, use **Tab/Shift+Tab** or **h/l** for chapters, **j/k** for lines, **Space/b** for pages, `/` for search, and **n/N** for results. **q/Esc** restores the previous screen and its form. Searching the manual does not execute commands.

**Settings → Appearance** offers IBM VGA/Menlo, sizes from 12 to 28, motion from 0 to 3, and visual scenes. Changing the terminal font requires reopening the Ghostty launcher; the application does not change the current window's font. In Ghostty, **Cmd +/−** adjusts the size and **Cmd 0** restores the default.

The PxPlus IBM VGA 8x16 font is by VileR, distributed unmodified under CC BY-SA 4.0. Notices and the license remain in `assets/fonts/`.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
