# NX Downloader v0.4.2-beta — Switch test checklist

This project is **only an Ultrahand package**. It does not install or update Ultrahand.

## Installation

1. Confirm Ultrahand is already working on the Switch.
2. Copy `switch/.packages/NX Downloader/package.ini` to the same path on the SD card.
3. Open Ultrahand → Packages → NX Downloader.
4. Press D-pad right to try the `Advanced` tab. If the tab does not appear, report the Ultrahand version and a screenshot.

## Test matrix (do not skip failures)

| Test | Expected result | Tested on real Switch? |
|---|---|---|
| Package opens | Downloads tab appears | No |
| D-pad right | Advanced tab appears | No |
| Developer Settings | Feature status table appears | No |
| Developer workspace | Downloads and backups folders created | No |
| JKSV | `/switch/JKSV/JKSV.nro` exists | No |
| Goldleaf | `/switch/Goldleaf.nro` exists | No |
| NX-Shell | `/switch/NX-Shell.nro` exists | No |
| ftpd | `/switch/ftpd.nro` exists | No |
| Homebrew App Store | `/switch/appstore.nro` exists | No |
| Advanced downloads | Four files downloaded without extraction | No |
| Hekate config backup | Backup exists, source unchanged | No |
| Reboot to Hekate | Only test after saving work | No |

## Safety

Do not execute or extract advanced ZIPs or payloads automatically. They may be model- or firmware-specific. Do not use the Hekate reboot test until other tests pass. This package does not install Armada OS. Download commands can overwrite existing files; back up the SD card first.

## Reporting

For any failed test, note the menu entry, error text, Ultrahand version, Atmosphère version, Switch model and whether Wi-Fi is enabled. No tests have been completed on physical hardware by the maintainer through this chat.
