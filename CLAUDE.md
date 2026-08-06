# homebrew-mxcli — Claude Code Instructions

## Git

This is a low-risk personal Homebrew tap: no production resources, no secrets,
and every change is verified by `brew style`, `brew audit --strict --online`,
`brew install` and `brew test` in CI before it reaches anyone.

Direct pushes to `master` are allowed here.

<!-- claude-allow-direct-push -->

Force-pushing is still blocked, as is rewriting published history.

## Formula changes

- Run `brew style Formula/mxcli.rb` and `brew audit --strict --online` before committing.
- The formula must stay installable on all four platforms it declares
  (darwin/linux × arm64/amd64); checksums are per-platform.
- Version bumps are normally made by `.github/workflows/autoupdate.yml`, not by
  hand. If you bump manually, use `scripts/update_formula.py <version>` so the
  URLs and checksums stay consistent.
- Track upstream *stable* releases only. `mendixlabs/mxcli` also publishes a
  rolling `nightly` pre-release, which must never be picked up.
