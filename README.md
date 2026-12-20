# NX Downloader v0.5.0-beta

**An Ultrahand package only.** It does **not** install, replace or update Ultrahand.

## Install the beta

1. Back up your microSD card. Make sure Atmosphère and Ultrahand already work.
2. Download this repository as ZIP (Code → Download ZIP), or obtain a tagged GitHub release when one is published.
3. Copy the folder `switch/.packages/NX Downloader/` to the **same** path on the microSD card. The result must be `sdmc:/switch/.packages/NX Downloader/package.ini`.
4. Open Ultrahand → Packages → NX Downloader.
5. Navigate between **Apps**, **Pro Tools**, and **Advanced** with the directional controls if supported by your Ultrahand version.
6. Test the low-risk Apps downloads before trying any advanced commands. Downloading may overwrite existing homebrew NROs; back them up first.

## Features

- **Apps**: JKSV (save manager), Goldleaf and NX-Shell (files), ftpd (FTP), Homebrew App Store (discovery).
- **Pro Tools**: ovlSysmodules, Status Monitor, MissionControl, Hekate. These are **download-only** to `/switch/NX-Downloader/downloads/`; not auto-installed.
- **Advanced**: workspace preparation, Hekate configuration backup, Hekate reboot, developer-status information and experimental OS guidance.
- **Developer Mode**: advanced page is present, but a persistent on/off toggle is **not yet implemented**. Do not assume every experimental feature is enabled.
- **Linux / Android / Armada OS**: informational only; no flashing or partition changes.

## Known beta limitations

- No real-Switch hardware test has been completed through this project session.
- No cryptographic download verification, rollback, automatic firmware compatibility detection, or universal app version resolution.
- URLs were selected from official GitHub release metadata, but upstream releases and asset names may change.
- The 21 candidate tools in `docs/ADVANCED_CATALOG.md` are not all implemented.
- Package UI syntax and commands require on-device validation. Do not call this stable.

## Tests and roadmap

See [Switch test plan](docs/SWITCH_TEST_PLAN.md), [download sources](docs/DOWNLOAD_SOURCES.md), and [master plan and developer prompts](docs/MASTER_PLAN_AND_PROMPTS.md).

## GitHub prereleases

The Actions workflow validates every push. Pushing a tag such as `v0.5.0-beta.1` is configured to create a GitHub **pre-release** with an installable ZIP. A source commit alone does not create a release. A successful workflow run and visible Release asset must be verified separately.

This project is not affiliated with OmniNX. Do not redistribute third-party code or assets without respecting their licenses.
