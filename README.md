# homebrew-mxcli

Homebrew tap for [mxcli](https://github.com/mendixlabs/mxcli) — a command-line tool that enables AI coding assistants (Claude Code, GitHub Copilot, Cursor, and others) to read, understand, and modify Mendix application projects. It provides MDL (Mendix Definition Language), a SQL-like syntax for querying and modifying Mendix models.

## How do I install these formulae?

```bash
brew install densmoe/mxcli/mxcli
```

The fully-qualified name matters on Homebrew 6+: naming the tap explicitly is
enough for Homebrew to load it. If you would rather tap first and install by
short name, you have to trust the tap, otherwise the install fails with
`Refusing to load formula ... from untrusted tap`:

```bash
brew tap densmoe/mxcli
brew trust densmoe/mxcli
brew install mxcli
```

Or, in a `brew bundle` `Brewfile` (also a short name, so it needs the same
`brew trust densmoe/mxcli` once):

```ruby
tap "densmoe/mxcli"
brew "mxcli"
```

## Upgrading

```bash
brew update
brew upgrade mxcli
```

## How this tap stays up to date

The formula tracks the latest **stable** release of `mendixlabs/mxcli`. Upstream
also publishes a rolling `nightly` pre-release; that one is deliberately ignored.

`.github/workflows/autoupdate.yml` checks daily for a new upstream release. When
it finds one it runs `scripts/update_formula.py`, which downloads each release
binary, computes its SHA-256, and rewrites the formula. The change is only
committed after `brew style`, `brew audit --strict --online`, `brew install` and
`brew test` all pass on the runner, so a bad release can't break `brew install`
for everyone.

You can also trigger it by hand from the Actions tab (optionally pinning a
version), or have mxcli's own release workflow notify the tap for an immediate
update:

```bash
gh api repos/densmoe/homebrew-mxcli/dispatches -f event_type=mxcli-release
```

## Documentation

- **mxcli documentation**: https://www.mxcli.org/
- **Source**: https://github.com/mendixlabs/mxcli
- **Issues**: https://github.com/mendixlabs/mxcli/issues

For Homebrew itself: `brew help`, `man brew` or [Homebrew's documentation](https://docs.brew.sh).
