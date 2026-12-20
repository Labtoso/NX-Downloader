# NX Downloader

Ultrahand download hub for Nintendo Switch (work in progress).

## Installation
1. Install Atmosphère and Ultrahand Overlay on a compatible Switch.
2. Download the ZIP from the latest GitHub Release (once published).
3. Extract to the root of your microSD card, preserving `switch/.packages/NX Downloader/package.ini`.
4. Open Ultrahand → Packages → NX Downloader.

## Roadmap
- Verified homebrew downloads and update channels
- Payload management and backup tools
- Advanced OS catalog: Linux, Android, **Armada OS** (pending official source and compatibility verification)
- Checksums, compatibility warnings, release notes

**Warning:** Do not flash partitions or install OS images without confirming your Switch hardware and backing up the SD card. This project is not affiliated with OmniNX. No OmniNX assets or code are copied without verifying their licenses.

## Releases
Every version tag `v*` triggers the GitHub Actions workflow to package an installable ZIP and publish a GitHub Release. This automation requires GitHub Actions and workflow write permissions.
