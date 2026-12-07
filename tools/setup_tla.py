#!/usr/bin/env python3
"""Download and verify the pinned TLA+ tools jar without Nix.

Run from anywhere:

    python3 tools/setup_tla.py

The jar is written to tools/tla2tools.jar. The expected SHA-256 is read from
tools/TLC-SHA256.txt. Re-running is safe; use --force to replace a corrupt jar.
"""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import sys
import tempfile
import urllib.error
import urllib.request

URL = "https://github.com/tlaplus/tlaplus/releases/download/v1.7.4/tla2tools.jar"
TOOLS = Path(__file__).resolve().parent
JAR = TOOLS / "tla2tools.jar"
CHECKSUM = TOOLS / "TLC-SHA256.txt"
CHUNK = 1024 * 1024


def expected_sha256() -> str:
    try:
        for line in CHECKSUM.read_text(encoding="utf-8").splitlines():
            fields = line.split()
            if len(fields) >= 2 and fields[-1].lstrip("*") == JAR.name:
                return fields[0].lower()
    except OSError as exc:
        raise SystemExit(f"Cannot read {CHECKSUM}: {exc}") from exc
    raise SystemExit(f"No {JAR.name} SHA-256 entry in {CHECKSUM}")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as src:
        for chunk in iter(lambda: src.read(CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--force", action="store_true", help="replace an existing or corrupt jar"
    )
    parser.add_argument(
        "--url", default=URL, help="alternate download URL; the pinned hash is still checked"
    )
    args = parser.parse_args()
    expected = expected_sha256()

    if JAR.is_file() and not args.force:
        actual = sha256_file(JAR)
        if actual == expected:
            print(f"TLC jar already present and verified: {JAR}")
            print(f"SHA-256: {actual}")
            return 0
        print(
            f"Existing jar has the wrong SHA-256:\n  expected {expected}\n  actual   {actual}\n"
            "Re-run with --force to replace it.",
            file=sys.stderr,
        )
        return 1

    fd, tmp_name = tempfile.mkstemp(
        prefix=".tla2tools-", suffix=".tmp", dir=TOOLS
    )
    tmp = Path(tmp_name)
    try:
        print(f"Downloading TLA+ tools v1.7.4 from {args.url}")
        with os.fdopen(fd, "wb") as out:
            request = urllib.request.Request(
                args.url, headers={"User-Agent": "tla-workshop-setup/1.0"}
            )
            with urllib.request.urlopen(request, timeout=60) as response:
                size = 0
                while True:
                    chunk = response.read(CHUNK)
                    if not chunk:
                        break
                    out.write(chunk)
                    size += len(chunk)
        actual = sha256_file(tmp)
        if actual != expected:
            print(
                f"Downloaded jar has the wrong SHA-256:\n  expected {expected}\n  actual   {actual}",
                file=sys.stderr,
            )
            return 1
        os.chmod(tmp, 0o644)
        os.replace(tmp, JAR)
        print(f"Downloaded {size} bytes")
        print(f"Verified SHA-256: {actual}")
        print(f"TLC jar ready: {JAR}")
        print("No Nix is required. See SETUP.md for the preflight commands.")
        return 0
    except (urllib.error.URLError, OSError) as exc:
        print(f"Download failed: {exc}", file=sys.stderr)
        return 1
    finally:
        try:
            tmp.unlink()
        except FileNotFoundError:
            pass


if __name__ == "__main__":
    sys.exit(main())
