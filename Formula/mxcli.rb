class Mxcli < Formula
  desc "CLI enabling AI assistants to read and modify Mendix projects"
  homepage "https://github.com/mendixlabs/mxcli"
  version "0.7.0"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/mendixlabs/mxcli/releases/download/v0.7.0/mxcli-darwin-arm64"
      sha256 "866491adf33de3cf99d706c4f5b1dc7b0b5582ca99936fc3af7c44e4bfaf9a5a"
    end

    on_intel do
      url "https://github.com/mendixlabs/mxcli/releases/download/v0.7.0/mxcli-darwin-amd64"
      sha256 "031a7606283491a76927b88580e0b22de1d4ee975ca72617597116a029d51456"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/mendixlabs/mxcli/releases/download/v0.7.0/mxcli-linux-arm64"
      sha256 "d132250dfdcb312db0fd94f0e5d4eb73b21f184c96dafb8b56d946133da982df"
    end

    on_intel do
      url "https://github.com/mendixlabs/mxcli/releases/download/v0.7.0/mxcli-linux-amd64"
      sha256 "6e044c243882b00a1f58ac6443e4516314c670c087bef057981faf6e7cf15876"
    end
  end

  def install
    binary = Dir["mxcli-*"].first || "mxcli"
    bin.install binary => "mxcli"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/mxcli --version")
  end
end
