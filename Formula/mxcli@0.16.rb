class MxcliAT016 < Formula
  desc "CLI enabling AI assistants to read and modify Mendix projects"
  homepage "https://github.com/mendixlabs/mxcli"
  license "Apache-2.0"

  # Pinned to the 0.16 series. github_releases enumerates releases and skips
  # drafts and pre-releases, so the rolling "nightly" tag is ignored.
  livecheck do
    url :stable
    regex(/^v?(0\.16(?:\.\d+)*)$/i)
    strategy :github_releases
  end

  keg_only :versioned_formula

  on_macos do
    on_arm do
      url "https://github.com/mendixlabs/mxcli/releases/download/v0.16.0/mxcli-darwin-arm64"
      sha256 "e94330bc031b47ec432529e3351b5bc6046bab62cda1c5e6955e16a3e5db7566"
    end

    on_intel do
      url "https://github.com/mendixlabs/mxcli/releases/download/v0.16.0/mxcli-darwin-amd64"
      sha256 "d6cd4afc6b0e30695d6982bc6d3cf877de2eba7de71e36853b36af6748d9ca50"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/mendixlabs/mxcli/releases/download/v0.16.0/mxcli-linux-arm64"
      sha256 "5063ba9f8d873a630fbc166010fcbe2ba29239ae158165fe66ace23f705b55ae"
    end

    on_intel do
      url "https://github.com/mendixlabs/mxcli/releases/download/v0.16.0/mxcli-linux-amd64"
      sha256 "69a1fb7d349fccb1e8bdd753b922b1dbaa8106f725d9a7273bb9d44b555b2b0f"
    end
  end

  def install
    os = OS.mac? ? "darwin" : "linux"
    arch = Hardware::CPU.arm? ? "arm64" : "amd64"
    binary = "mxcli-#{os}-#{arch}"

    # Release assets are served as plain files (mode 644), so make the binary
    # executable before running it to generate completions.
    chmod "+x", binary
    bin.install binary => "mxcli"

    generate_completions_from_executable(bin/"mxcli", "completion")
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/mxcli --version")
  end
end
