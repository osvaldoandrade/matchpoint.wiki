# Maintaining the Wiki

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Manutencao-do-Wiki) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Maintaining-the-Wiki) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Mantenimiento-del-Wiki)**

This Wiki is MatchPoint's canonical documentation. The main repository keeps entry links, legal notices, and integrated program help. Full guides, contracts, and procedures are maintained here.

## Edit through GitHub

Open the page, choose **Edit**, review in **Preview**, and save with a message describing the change. Check links and navigation after saving. Wiki reading is public; writing follows repository permissions and is restricted to authorized maintainers.

## Edit through Git

The Wiki is a separate repository from the source code:

```sh
git clone https://github.com/osvaldoandrade/matchpoint.wiki.git
cd matchpoint.wiki
git branch --show-current
git pull --ff-only
```

Edit `.md` files at the root. The filename determines the page address; keep slugs stable, without accents or special characters, and use titles in the page's language within the content. `_Sidebar.md` defines navigation, and `_Footer.md` defines the footer.

```sh
git diff --check
git diff
git add Home.md _Sidebar.md UPDATED-PAGE.md
git commit -m "Clarify matching recovery workflow"
git push origin HEAD
```

`UPDATED-PAGE.md` is a placeholder: replace it with the edited files. Publish to the **Wiki's** default branch, checked with `git branch --show-current`; it does not need to have the same name as the source code branch. Work branches appear to readers only when their changes reach the Wiki's default branch.

## Review a change

| Change | Pages to check |
| --- | --- |
| Command or option | CLI reference, Getting started, integrated help |
| Configuration | Configuration, Authentication, Downloads |
| Rule or format | Datasets, DAT contracts, PGMENC01, fixtures |
| Job/result | Jobs, Results, Operations |
| Memory/performance | Architecture, Memory, Development |
| Build/distribution | Installation, Development, macOS distribution |

Keep examples executable, URLs fictitious, and secrets absent. Distinguish supported contracts, synthetic tests, local measurements, and real integration validation. Do not publish performance promises or mark a distribution ready just because the build passed.

## History and recovery

Use `git log` and `git show` in the Wiki clone to review versions. To undo published content, prefer a new correction commit or a reviewed `git revert`; preserve history and avoid force-push.

Code and Wiki changes have separate commits. Cross-reference hashes when behavior changes, and validate the documentation against the corresponding executable version. Keep an updated clone for backup and offline review.

**Platform reference:** [Editing pages locally](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages), [sidebar and footer](https://docs.github.com/en/communities/documenting-your-project-with-wikis/creating-a-footer-or-sidebar-for-your-wiki).

## Languages and equivalence

Home offers **Português · English · Español**. Each language has the same 23 pages: `PT-BR-*`, `EN-*`, and `ES-*`. The selector at the top of each page leads to the same topic in the other languages. The sidebar is shared across the entire Wiki; its indexes explicitly group the languages.

Unprefixed Portuguese pages remain available to preserve old links, with an indication of the corresponding localized page. Use prefixed addresses in new links. The unprefixed Home remains the general entry point.

There is no automatic translation or synchronization. When a contract, command, or procedure changes, update all three versions in the same publication set. Preserve flags, field names, magic bytes, executable examples, units, and limits; translate the explanation. Check the three equivalent links and internal destinations before pushing. The source code's MIT license and each third-party asset's license remain the same in all languages.

---

[← Documentation hub](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Glossary](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ)
