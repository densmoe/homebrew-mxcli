#!/usr/bin/env python3
"""Point an mxcli formula at a new upstream release.

Downloads each release binary, computes its SHA-256, and rewrites the matching
`url`/`sha256` pair in the formula.

The target version defaults to the newest stable (non-prerelease, non-draft)
release. Versioned formulae such as `Formula/mxcli@0.16.rb` are pinned to their
own series: the series is taken from the filename unless --series is given, so
`mxcli@0.16` follows 0.16.x and never jumps to 0.17.

Usage:
  scripts/update_formula.py                              # Formula/mxcli.rb -> latest
  scripts/update_formula.py --formula Formula/mxcli@0.16.rb
  scripts/update_formula.py --version 0.15.0
  scripts/update_formula.py --series 0.16 --dry-run
"""

import argparse
import hashlib
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

REPO = "mendixlabs/mxcli"
PLATFORMS = ["darwin-arm64", "darwin-amd64", "linux-arm64", "linux-amd64"]
ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_FORMULA = ROOT / "Formula" / "mxcli.rb"


def api_get(path):
    req = urllib.request.Request(f"https://api.github.com{path}")
    req.add_header("Accept", "application/vnd.github+json")
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as response:
        return json.load(response)


def version_key(version):
    """Sortable key; returns None for versions that are not purely numeric."""
    parts = version.split(".")
    if not all(p.isdigit() for p in parts):
        return None
    return tuple(int(p) for p in parts)


def stable_versions():
    """Newest-first stable release versions, pre-releases and drafts excluded."""
    versions = []
    for release in api_get(f"/repos/{REPO}/releases?per_page=100"):
        if release.get("prerelease") or release.get("draft"):
            continue
        version = str(release.get("tag_name", "")).lstrip("v")
        if version_key(version) is not None:
            versions.append(version)
    return sorted(versions, key=version_key, reverse=True)


def resolve_version(series):
    versions = stable_versions()
    if series:
        prefix = f"{series}."
        versions = [v for v in versions if v == series or v.startswith(prefix)]
        if not versions:
            sys.exit(f"no stable release found in the {series} series")
    if not versions:
        sys.exit("no stable releases found")
    return versions[0]


def series_from_path(path):
    match = re.fullmatch(r"mxcli@(\d+\.\d+)", path.stem)
    return match.group(1) if match else None


def sha256_of(url):
    digest = hashlib.sha256()
    with urllib.request.urlopen(url) as response:
        for chunk in iter(lambda: response.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--formula", type=pathlib.Path, default=DEFAULT_FORMULA)
    parser.add_argument("--series", help="pin to a major.minor series, e.g. 0.16")
    parser.add_argument("--version", help="use this version instead of resolving one")
    parser.add_argument("--dry-run", action="store_true", help="report without writing")
    args = parser.parse_args()

    formula = args.formula if args.formula.is_absolute() else ROOT / args.formula
    if not formula.is_file():
        sys.exit(f"no such formula: {formula}")

    series = args.series or series_from_path(formula)
    new_version = (args.version or resolve_version(series)).lstrip("v")

    if series and new_version != series and not new_version.startswith(f"{series}."):
        sys.exit(f"version {new_version} is outside the {series} series of {formula.name}")

    text = formula.read_text()
    old_versions = set(re.findall(r"/releases/download/v([^/]+)/", text))
    if len(old_versions) != 1:
        sys.exit(f"expected exactly one version in {formula}, found {sorted(old_versions)}")
    old_version = old_versions.pop()

    if old_version == new_version:
        print(f"{formula.name}: already at {old_version}")
        return 0

    if args.dry_run:
        print(f"{formula.name}: would update {old_version} -> {new_version}")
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
        print(f"  {platform}: {checksum}")

    formula.write_text(text)
    print(f"{formula.name}: updated {old_version} -> {new_version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
