# NX Downloader v0.6.0-beta.1 — Experimental Pre-Release

This is an **Ultrahand package**, not an Ultrahand installer. **Not tested on physical Switch hardware.**

## Included
- Apps: JKSV, Goldleaf, NX-Shell, ftpd, Homebrew App Store (direct NRO downloads).
- Pro Tools: MissionControl, Status Monitor, ovlSysmodules, Hekate (staged downloads only, no automatic installation).
- Advanced: developer guidance, workspace creation, backup commands for JKSV, NX-Shell and Hekate config, reboot-to-Hekate command.
- Help & Diagnostics: installation, paths, risks and smoke-test steps.

## Install
1. Back up your SD card and verify Ultrahand already runs.
2. Download **NX-Downloader-v0.6.0-beta.1.zip** from this release.
3. Extract it to the **root of the microSD**. Expected file: `sdmc:/switch/.packages/NX Downloader/package.ini`.
4. Open Ultrahand → Packages → NX Downloader.
5. Test navigation and a low-risk download. Verify the output manually.

## Limitations
No persistent Developer Mode toggle, automatic rollback, checksum verification, full compatibility detection, or 100+ working tools. Existing NROs can be overwritten by direct downloads. Advanced downloads are not auto-extracted. Armada OS, Linux and Android are informational only. Do not use this beta for destructive system modifications.

## Test feedback
Record Switch model, firmware, Atmosphère and Ultrahand versions, item selected, resulting file path, and exact error. A successful CI run checks packaging, **not** hardware functionality.
