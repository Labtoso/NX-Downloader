# NX Downloader — Master specification and developer prompts

**Goal:** A powerful, **Ultrahand-only** Nintendo Switch homebrew package. It must never install Ultrahand itself. A D-pad-right Advanced page should provide developer and diagnostic features. All functions must be usable, not decorative placeholders.

## Acceptance criteria
1. Opening Ultrahand → Packages → NX Downloader displays a working Downloads page.
2. D-pad right switches to Advanced (verify against the installed Ultrahand version).
3. Homebrew entries identify a real upstream asset, describe what it does and download to the correct SD path.
4. Advanced ZIPs and payloads are staged for manual review, **never auto-flashed**.
5. A failed download must not delete a previously working installation.
6. Downloads should be checked against an official checksum when the upstream provides one. Otherwise clearly state 'checksum not verified'.
7. Each candidate has supported models, firmware constraints, risk, source, version policy, target path and manual rollback instructions.
8. CI validates syntax, links, duplicate paths, required folder structure and package archive contents. Physical Switch smoke testing is mandatory before 'stable'.
9. GitHub tagged versions produce a ZIP containing only the Ultrahand package directory, release notes and the test matrix.
10. Armada OS remains informational until a verifiable compatible image, license and installation method exist.

## Developer workflow prompts

### Prompt A — Source audit
'For every candidate in docs/ADVANCED_CATALOG.md, identify the upstream author, official repository, release asset name, license, hardware requirements, Atmosphère/HOS compatibility, checksum availability and install path. Do not fabricate URLs or mark unsupported assets as working. Produce a structured manifest and evidence links.'

### Prompt B — Ultrahand command validation
'Read the official Ultrahand package command reference for the exact target version. Verify every ini command, page syntax, path and confirmation flag. Produce a syntax validator and minimal on-device smoke test. Never infer support from an unrelated package.'

### Prompt C — Safe installation
'Implement staged downloads to a temporary folder, verify asset type and SHA-256 where possible, back up the target, then install only if the source and destination are confirmed. Never automatically overwrite Hekate, emuMMC, NAND or boot partitions. On failure retain the old version.'

### Prompt D — Advanced mode
'Build the D-pad-right Advanced tab with functional developer settings, verbose diagnostics, path inspection, version info, config backup and dry-run operations. Distinguish status labels from interactive toggles. Never describe a label as a setting.'

### Prompt E — Compatibility
'Add hardware profiles for Erista, Mariko, Lite, OLED and modchipped variants only where officially supported. Treat uncertain firmware or modchip requirements as unknown and block risky installers.'

### Prompt F — Catalog growth
'Expand to 100+ **distinct, verifiable** tools only after licensing and download validation. Group by saves, files, networking, controllers, overlays, diagnostics, streaming, themes, emulators and OS. No fake download buttons or duplicated entries.'

### Prompt G — Release engineering
'Add unit tests for all URLs and destination paths, build a reproducible ZIP, run CI on every push and mark early releases as pre-release. Only claim success after GitHub reports a successful run and the release asset is visible.'

## Current implementation status (2026-12-20)
- Implemented in package.ini: five NRO download commands, four advanced download-only commands, backup, reboot command and a developer-status page.
- CI validation has succeeded on the previous main branch commits, but this is **not** equivalent to a Switch hardware test.
- Not implemented: transaction-safe installer, checksums, working developer toggles, automatic version resolution for every app, 100+ apps, hardware detection, real device testing.
- The user explicitly does **not** want Ultrahand itself installed or updated.
