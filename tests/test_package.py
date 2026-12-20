#!/usr/bin/env python3
"""Static, offline sanity checks for NX Downloader's Ultrahand package."""
from pathlib import Path
import re
from urllib.parse import urlparse

p = Path("switch/.packages/NX Downloader/package.ini")
s = p.read_text(encoding="utf-8")
assert s.startswith(";title=NX Downloader"), "Not an NX Downloader package"
assert ";version=0.6.0-beta" in s
for section in ("[@Apps]", "[@Pro Tools]", "[@Advanced]", "[@Help & Diagnostics]"):
    assert section in s, f"Missing section {section}"
assert s.count("[") == s.count("]"), "Malformed bracket count"
downloads = re.findall(r"^download\s+'([^']+)'\s+'([^']+)'$", s, re.M)
assert len(downloads) == 9, f"Expected 9 audited downloads, found {len(downloads)}"
assert len({dst for _, dst in downloads}) == len(downloads), "Duplicate download destination"
for url, dest in downloads:
    u = urlparse(url)
    assert u.scheme == "https" and u.hostname == "github.com", url
    assert "/releases/" in u.path, url
    assert dest.startswith("/switch/"), dest
    assert not any(x in dest.lower() for x in ("atmosphere/", "bootloader/", "emummc/", "nand")), dest
for line in s.splitlines():
    if line.startswith("download "):
        assert "ultrahand" not in line.lower(), "Must not download Ultrahand"
for forbidden in ("flash ", "format ", "dd ", "unzip ", "extract "):
    assert not re.search(r"(?m)^\s*" + re.escape(forbidden), s), forbidden
for marker in ("[Developer Settings]", "[Backup existing JKSV app]", "[Backup Hekate launch configuration]", "[Step 0 - Verify package location]"):
    assert marker in s, marker
print(f"PASS: {len(downloads)} release downloads, staged pro tools, no Ultrahand installer or flashing commands")
