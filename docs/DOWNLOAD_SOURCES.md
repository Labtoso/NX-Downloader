# Download sources and safety (v0.3.0-dev)

Checked GitHub release metadata on 2026-12-20:

- **JKSV**: J-D-K/JKSV, latest release asset `JKSV.nro`. Uses GitHub `releases/latest/download/JKSV.nro` to fetch the named asset. Destination `/switch/JKSV/JKSV.nro`.
- **Hekate**: CTCaer/hekate v6.5.6, official asset `hekate_ctcaer_6.5.6.bin`. Downloaded to `/switch/NX-Downloader/downloads/` only; not flashed or injected.
- **Ultrahand**: ppkantorski/Ultrahand-Overlay v2.6.5, official asset `sdout.zip`. Downloaded to `/switch/NX-Downloader/downloads/` only; no automatic extraction.

## Limitations

- These commands are **not yet tested on hardware**. Ultrahand command syntax, network permissions and SD path behavior require a real-device smoke test.
- A named GitHub latest asset URL works only while the upstream continues publishing that exact filename.
- Static Hekate/Ultrahand URLs are pinned to verified versions and are not automatic updates.
- No SHA-256 verification is implemented. Do not install unknown files or overwrite boot partitions automatically.
- The 21 advanced tools in ADVANCED_CATALOG.md are candidate entries, not installed applications.
- Armada OS installation is disabled until a credible official Switch build and hardware compatibility are verified.

## Required on-device tests

1. Open Ultrahand → Packages → NX Downloader; confirm all menus render.
2. With network enabled, download JKSV; verify `/switch/JKSV/JKSV.nro` exists and opens in Homebrew Menu.
3. Download the Hekate payload and Ultrahand ZIP; verify files are stored in the downloads directory, not executed.
4. Back up Hekate configuration; confirm source remains unchanged.
5. Only then consider tagging a release.
