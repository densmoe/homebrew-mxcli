# TODO — Future Improvements

## 1. Shell Completions

Once `mxcli completion bash/zsh/fish` is implemented, add to the formula:

```ruby
def install
  bin.install "mxcli"
  generate_completions_from_executable(bin/"mxcli", "completion")
end
```

## 2. Man Page

If a man page is generated at build time, add:

```ruby
man1.install "mxcli.1"
```

## 3. homebrew-core Submission

When the project exits alpha and hits ~75 downloads/day on the tap, submit a PR to homebrew/homebrew-core.

Requirements checklist:

- [ ] Stable release (no alpha/beta warning in README)
- [ ] Has a test block
- [ ] No external runtime dependencies
- [ ] Downloads from a versioned URL (not `latest`)
- [ ] Passes `brew audit --strict --online Formula/mxcli.rb`

## 4. Multi-version Support

Consider adding a `mxcli@0.7` formula to allow `brew install mxcli@0.7` for pinning to a specific major.minor version.
