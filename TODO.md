# TODO — Future Improvements

## 1. Man page — blocked upstream

Not actionable from this repo. As of v0.16.0, mxcli neither ships a man page in
its release assets (only the six platform binaries) nor exposes a command to
generate one — there is no `mxcli man` or `mxcli docs`, unlike `mxcli completion`.

To unblock, mxcli would need to generate a man page at build time (cobra offers
`doc.GenManTree`) and attach `mxcli.1` to the release. Once it does, add to both
formulae:

```ruby
man1.install "mxcli.1"
```

## 2. Multi-version support — done

`Formula/mxcli@0.16.rb` pins the 0.16 series. It is `keg_only :versioned_formula`
so it does not conflict with the main formula.

To add a new series, copy the formula to `Formula/mxcli@X.Y.rb`, rename the class
(`mxcli@0.17` -> `MxcliAT017`), update the `livecheck` regex, and run:

```bash
scripts/update_formula.py --formula Formula/mxcli@X.Y.rb
```

The auto-update workflow picks up any `Formula/mxcli@*.rb` automatically — the
series comes from the filename, so no workflow change is needed.

Consider dropping old series formulae once nobody is pinning them; each one adds
a formula to install and test on every run.

## 3. homebrew-core submission — not applicable

Previously listed as a goal. It isn't achievable in this form: homebrew-core
requires that a formula "must either build from source or install portable,
platform-independent output such as Java bytecode", and this formula installs
prebuilt platform-specific binaries.

To get into homebrew-core, mxcli would have to build from source in the formula
(`go build` via a `depends_on "go" => :build`), which also requires the source to
be publicly available under a suitable licence. Otherwise the alternative route
is a cask rather than a formula. Staying on this tap is fine in the meantime.

---

Decided against: having mxcli's release workflow notify this tap via
`repository_dispatch` for instant updates. The daily poll is sufficient, and it
keeps everything inside this repository.
