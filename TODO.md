# TODO — Future Improvements

## 1. Man page

If a man page is generated at build time and attached to the release, add:

```ruby
man1.install "mxcli.1"
```

## 2. Instant updates on release

`.github/workflows/autoupdate.yml` already accepts a `repository_dispatch` event
of type `mxcli-release`. Add a step to mxcli's own release workflow so the tap
updates within seconds instead of waiting for the daily schedule:

```yaml
- name: Notify Homebrew tap
  env:
    GH_TOKEN: ${{ secrets.TAP_DISPATCH_TOKEN }}   # PAT with contents:write on the tap
  run: gh api repos/densmoe/homebrew-mxcli/dispatches -f event_type=mxcli-release
```

## 3. Multi-version support

Consider adding an `mxcli@0.16` formula to allow `brew install mxcli@0.16` for
pinning to a specific major.minor version. Note that `scripts/update_formula.py`
targets `Formula/mxcli.rb` only and would need a `--formula` argument.

## 4. homebrew-core submission — not applicable

Previously listed as a goal. It isn't achievable in this form: homebrew-core
requires that a formula "must either build from source or install portable,
platform-independent output such as Java bytecode", and this formula installs
prebuilt platform-specific binaries.

To get into homebrew-core, mxcli would have to build from source in the formula
(`go build` via a `depends_on "go" => :build`), which also requires the source to
be publicly available under a suitable licence. Otherwise the alternative route
is a cask rather than a formula. Staying on this tap is fine in the meantime.
