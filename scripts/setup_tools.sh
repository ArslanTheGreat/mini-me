#!/usr/bin/env bash
# Install the Roblox build toolchain into lead-agent-system/.tools (Linux x86_64).
#
#   bash scripts/setup_tools.sh          # install rojo, luau, selene and yt-dlp
#   bash scripts/setup_tools.sh rojo     # install one tool
#
# Binaries are pinned, downloaded from their GitHub releases and never committed:
# `.tools/` is local build state, like `state/`. Re-run this after a fresh checkout.
# Override a version with ROJO_VERSION / LUAU_VERSION / SELENE_VERSION / YTDLP_VERSION.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOLS="$ROOT/.tools"
ROJO_VERSION="${ROJO_VERSION:-v7.7.1}"
LUAU_VERSION="${LUAU_VERSION:-0.749}"
SELENE_VERSION="${SELENE_VERSION:-0.33.0}"
# Added 2026-12-12 by the skills hunt (docs/SKILLS-HUNT.md). Versions are the ones that were tested.
LUAU_LSP_VERSION="${LUAU_LSP_VERSION:-1.70.1}"
GLTF_TRANSFORM_VERSION="${GLTF_TRANSFORM_VERSION:-4.5.1}"
GLTFPACK_VERSION="${GLTFPACK_VERSION:-v1.3}"
# Optional no-key YouTube metadata reader. Pinned, but only used by research.
YTDLP_VERSION="${YTDLP_VERSION:-2026.12.06}"
YTDLP_SHA256="${YTDLP_SHA256:-72dc239eb5d7706361f166198753981d5353ef2d44672d0a5034a57ce595b26d}"

# A checkout from the retired chat layout can carry a `.tools` symlink that points outside
# this repo. Replace it so the downloads land here instead.
if [ -L "$TOOLS" ]; then rm -f "$TOOLS"; fi
mkdir -p "$TOOLS"

ARCH="$(uname -m)"
if [ "$ARCH" != "x86_64" ]; then
  echo "error: only linux x86_64 binaries are pinned here (this host is $ARCH)" >&2
  exit 2
fi

command -v curl >/dev/null || { echo "error: curl is required" >&2; exit 2; }
command -v unzip >/dev/null || { echo "error: unzip is required" >&2; exit 2; }
command -v sha256sum >/dev/null || { echo "error: sha256sum is required" >&2; exit 2; }

# install_zip <url> <zip-name> <binary> [<binary>...]
install_zip() {
  local url="$1" zip_name="$2"
  shift 2
  local tmp
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' RETURN
  echo "fetching $url"
  curl -fsSL --retry 3 --retry-delay 2 "$url" -o "$tmp/$zip_name"
  unzip -qo "$tmp/$zip_name" -d "$tmp/unpacked"
  local binary found
  for binary in "$@"; do
    found="$(find "$tmp/unpacked" -type f -name "$binary" | head -n 1)"
    if [ -z "$found" ]; then
      echo "error: $zip_name does not contain $binary" >&2
      exit 2
    fi
    install -m 0755 "$found" "$TOOLS/$binary"
  done
}

wanted=("$@")
if [ "${#wanted[@]}" -eq 0 ]; then
  wanted=(rojo luau luau-lsp gltf-transform gltfpack selene yt-dlp)
fi

# expect_version <name> <actual> <expected> - a wrong download stops the script.
expect_version() {
  if [ "$2" != "$3" ]; then
    echo "error: $1 reports '$2', expected '$3'; refusing to use it" >&2
    exit 2
  fi
  echo "$1 $3"
}

for tool in "${wanted[@]}"; do
  case "$tool" in
    rojo)
      if [ -x "$TOOLS/rojo" ]; then
        echo "rojo already installed: $("$TOOLS/rojo" --version)"
      else
        install_zip \
          "https://github.com/rojo-rbx/rojo/releases/download/$ROJO_VERSION/rojo-${ROJO_VERSION#v}-linux-x86_64.zip" \
          "rojo.zip" rojo
      fi
      ;;
    luau)
      if [ -x "$TOOLS/luau" ] && [ -x "$TOOLS/luau-analyze" ]; then
        echo "luau already installed (runtime + luau-analyze)"
      else
        install_zip \
          "https://github.com/luau-lang/luau/releases/download/$LUAU_VERSION/luau-ubuntu.zip" \
          "luau.zip" luau luau-analyze
      fi
      ;;
    luau-lsp)
      if [ ! -x "$TOOLS/luau-lsp" ]; then
        install_zip \
          "https://github.com/JohnnyMorganz/luau-lsp/releases/download/$LUAU_LSP_VERSION/luau-lsp-linux-x86_64.zip" \
          "luau-lsp.zip" luau-lsp
      fi
      expect_version luau-lsp "$("$TOOLS/luau-lsp" --version 2>/dev/null | head -n 1)" "$LUAU_LSP_VERSION"
      # The analyzer needs the Roblox API definitions, from the same tag.
      if [ ! -s "$TOOLS/globalTypes.d.luau" ]; then
        echo "fetching globalTypes.d.luau from luau-lsp $LUAU_LSP_VERSION"
        curl -fsSL --retry 3 --retry-delay 2 \
          "https://raw.githubusercontent.com/JohnnyMorganz/luau-lsp/$LUAU_LSP_VERSION/scripts/globalTypes.d.luau" \
          -o "$TOOLS/globalTypes.d.luau"
      fi
      lines="$(wc -l < "$TOOLS/globalTypes.d.luau")"
      if [ "$lines" -lt 10000 ]; then
        echo "error: globalTypes.d.luau is $lines lines, expected about 21000; the download is wrong" >&2
        rm -f "$TOOLS/globalTypes.d.luau"
        exit 2
      fi
      echo "globalTypes.d.luau $lines lines"
      ;;
    gltf-transform)
      command -v npm >/dev/null || { echo "error: npm is required for gltf-transform" >&2; exit 2; }
      if [ ! -x "$TOOLS/gltf/node_modules/.bin/gltf-transform" ]; then
        echo "installing @gltf-transform/cli $GLTF_TRANSFORM_VERSION"
        npm install --prefix "$TOOLS/gltf" --no-audit --no-fund \
          "@gltf-transform/cli@$GLTF_TRANSFORM_VERSION"
      fi
      expect_version gltf-transform "$("$TOOLS/gltf/node_modules/.bin/gltf-transform" --version 2>/dev/null | head -n 1)" "$GLTF_TRANSFORM_VERSION"
      ;;
    gltfpack)
      if [ ! -x "$TOOLS/gltfpack" ]; then
        install_zip \
          "https://github.com/zeux/meshoptimizer/releases/download/$GLTFPACK_VERSION/gltfpack-ubuntu.zip" \
          "gltfpack.zip" gltfpack
      fi
      expect_version gltfpack "$("$TOOLS/gltfpack" 2>&1 | head -n 1)" "gltfpack ${GLTFPACK_VERSION#v}"
      ;;
    selene)
      if [ -x "$TOOLS/selene" ]; then
        echo "selene already installed: $("$TOOLS/selene" --version)"
      else
        install_zip \
          "https://github.com/Kampfkarren/selene/releases/download/$SELENE_VERSION/selene-${SELENE_VERSION}-linux.zip" \
          "selene.zip" selene
      fi
      ;;
    yt-dlp)
      if [ ! -x "$TOOLS/yt-dlp" ]; then
        echo "fetching yt-dlp $YTDLP_VERSION"
        curl -fsSL --retry 3 --retry-delay 2 \
          "https://github.com/yt-dlp/yt-dlp/releases/download/$YTDLP_VERSION/yt-dlp" \
          -o "$TOOLS/yt-dlp"
        chmod 0755 "$TOOLS/yt-dlp"
      fi
      actual="$(sha256sum "$TOOLS/yt-dlp" | awk '{print $1}')"
      if [ "$actual" != "$YTDLP_SHA256" ]; then
        echo "error: yt-dlp checksum mismatch (expected $YTDLP_SHA256, got $actual); refusing to run it" >&2
        rm -f "$TOOLS/yt-dlp"
        exit 2
      fi
      echo "yt-dlp already installed: $("$TOOLS/yt-dlp" --version)"
      ;;
    *)
      echo "error: unknown tool '$tool' (expected rojo, luau, luau-lsp, gltf-transform, gltfpack, selene or yt-dlp)" >&2
      exit 2
      ;;
  esac
done

echo ""
echo "toolchain in $TOOLS:"
for binary in "$TOOLS"/*; do
  [ -x "$binary" ] || continue
  case "$(basename "$binary")" in
    rojo) echo "  rojo         $("$binary" --version)" ;;
    luau) echo "  luau         $("$binary" --help 2>&1 | head -n 1)" ;;
    luau-analyze) echo "  luau-analyze $("$binary" --help 2>&1 | head -n 1)" ;;
    luau-lsp) echo "  luau-lsp     $("$binary" --version 2>/dev/null | head -n 1)" ;;
    gltfpack) echo "  gltfpack     $("$binary" 2>&1 | head -n 1)" ;;
    selene) echo "  selene       $("$binary" --version)" ;;
    yt-dlp) echo "  yt-dlp       $("$binary" --version)" ;;
  esac
done
