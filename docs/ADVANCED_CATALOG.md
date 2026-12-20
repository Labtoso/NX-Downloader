# Advanced App Catalog (planning)

This is a curated candidate list, **not** a list of working installers. Each app needs a verified official release URL, license check, supported hardware/firmware, correct extraction path and an on-device test before download buttons are enabled. Never install an unknown archive or write to NAND automatically.

| Category | Candidate | What it does | Notes |
|---|---|---|---|
| Backups | JKSV | Backup and restore save data | User must check game and storage target |
| Backups | Checkpoint | Save manager | Check supported firmware |
| Files | NX-Shell | On-device file browser | Avoid destructive file operations |
| Files | ftpd | Transfer files over FTP | Use trusted local network |
| Files | nxmtp | Transfer files over USB MTP | Requires compatible host |
| Apps | Homebrew App Store | Browse homebrew | Separate project and update channel |
| System | Hekate | Bootloader and emuMMC management | Payload; hardware-dependent |
| System | TegraExplorer | File maintenance and scripts | Expert only; backup first |
| System | Lockpick_RCM | Key extraction for owned device | Legal restrictions vary; no bundled keys |
| Diagnostics | Status Monitor Overlay | Performance metrics | Overlay prerequisites |
| Diagnostics | sys-clk | Clock profile management | Risk of heat/instability |
| Diagnostics | NX-Activity-Log | Activity statistics | Verify project maintenance |
| Network | sys-ftpd-light | Background FTP server | Disable when not needed |
| Network | Moonlight-NX | Stream from compatible host | Network setup required |
| Streaming | sys-dvr | Capture/stream output | Model/firmware constraints |
| Controllers | MissionControl | Bluetooth controller support | Compatibility required |
| Controllers | sys-con | USB controller support | Compatibility required |
| Themes | NXThemes Installer | Install custom themes | Firmware/theme compatibility critical |
| Linux | switchroot Linux | Linux distributions for supported models | Never auto-partition |
| Android | switchroot Android | Android builds for supported models | Model-specific instructions |
| Experimental | Armada OS | Information and compatibility research | No verified Switch installer; disabled |

## Planned metadata for every app
- Official project and release page
- Version, changelog, license and SHA-256 if available
- Switch model, firmware, Atmosphere and Ultrahand requirements
- Installation path and rollback/backup steps
- Risk level: low / medium / high / experimental
- Download and install status: verified / manual / unavailable

## Implementation milestones
1. Source verification and comparison with OmniNX catalog (no blind copying).
2. Download-only commands for tested homebrew archives.
3. Safe extraction and rollback, checksum verification.
4. Device-specific payloads and OS guides; never silently flash partitions.
5. Automated tagged release builds and on-device smoke testing.
