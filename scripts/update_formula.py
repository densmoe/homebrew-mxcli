#!/usr/bin/env python3
"""Point Formula/mxcli.rb at a new upstream mxcli release.

Downloads each release binary, computes its SHA-256, and rewrites the matching
`url`/`sha256` pair in the formula. Prints the old and new version to stdout.

Usage: scripts/update_formula.py <version>   # e.g. 0.16.0 (leading "v" is fine)
"""

import hashlib
import pathlib
import re
import sys
import urllib.request

REPO = "mendixlabs/mxcli"
PLATFORMS = ["darwin-arm64", "darwin-amd64", "linux-arm64", "linux-amd64"]
FORMULA = pathlib.Path(__file__).resolve().parent.parent / "Formula" / "mxcli.rb"


def sha256_of(url):
    digest = hashlib.sha256()
    with urllib.request.urlopen(url) as response:
        for chunk in iter(lambda: response.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if len(sys.argv) != 2:
        sys.exit(f"usage: {sys.argv[0]} <version>")
    new_version = sys.argv[1].lstrip("v")

    text = FORMULA.read_text()
    old_versions = set(re.findall(r"/releases/download/v([^/]+)/", text))
    if len(old_versions) != 1:
        sys.exit(f"expected exactly one version in {FORMULA}, found {sorted(old_versions)}")
    old_version = old_versions.pop()

    if old_version == new_version:
        print(f"already at {old_version}; nothing to do")
        return 0

    for platform in PLATFORMS:
        url = f"https://github.com/{REPO}/releases/download/v{new_version}/mxcli-{platform}"
        checksum = sha256_of(url)
        # Replace the sha256 that follows this platform's url line.
        pattern = re.compile(
            r'(url "https://github\.com/'
            + re.escape(REPO)
            + r"/releases/download/v)"
            + re.escape(old_version)
            + r'(/mxcli-'
            + re.escape(platform)
            + r'"\s*\n\s*sha256 ")[0-9a-f]{64}(")'
        )
        text, count = pattern.subn(rf"\g<1>{new_version}\g<2>{checksum}\g<3>", text)
        if count != 1:
            sys.exit(f"expected 1 url/sha256 block for {platform}, patched {count}")
        print(f"{platform}: {checksum}")

    FORMULA.write_text(text)
    print(f"old_version={old_version}")
    print(f"new_version={new_version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
