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
# The place-file reader (`rhr`, docs/ASSET-REGISTER.md). Python 3.12, pip, no account and no key.
RHR_VERSION="${RHR_VERSION:-1.0.0rc1}"
# Blender builds the pickaxe tiers (tools/blender/pickaxe.py). The portable Linux build is ~1.2 GB
# unpacked, so it lives in .tools/ and is never committed.
BLENDER_VERSION="${BLENDER_VERSION:-4.5.9}"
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
  wanted=(rojo luau luau-lsp gltf-transform gltfpack blender selene yt-dlp rhr)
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
    blender)
      EXPECT="Blender $BLENDER_VERSION LTS"
      if [ ! -x "$TOOLS/blender/blender" ]; then
        echo "fetching Blender $BLENDER_VERSION (about 360 MB compressed, 1.2 GB unpacked)"
        curl -fsSL --retry 3 --retry-delay 2 \
          "https://download.blender.org/release/Blender${BLENDER_VERSION%.*}/blender-$BLENDER_VERSION-linux-x64.tar.xz" \
          -o "$TOOLS/blender.tar.xz"
        tar -xf "$TOOLS/blender.tar.xz" -C "$TOOLS"
        rm -f "$TOOLS/blender.tar.xz"
        ln -sfn "blender-$BLENDER_VERSION-linux-x64" "$TOOLS/blender"
      fi
      # A host with no X11 or GL cannot start Blender even headless. Those libraries come from
      # Ubuntu packages pulled into .tools/blender-libs, which .tools/blender-run puts on
      # LD_LIBRARY_PATH. Best effort: a host that has them needs nothing here.
      if [ ! -e "$TOOLS/blender-libs/libX11.so.6" ] && command -v apt-get >/dev/null; then
        echo "fetching the X11/GL libraries Blender needs into .tools/blender-libs"
        mkdir -p "$TOOLS/blender-libs" "$TOOLS/dl/deb"
        ( cd "$TOOLS/dl/deb" && apt-get \
            -o Dir::State::lists="$TOOLS/dl/apt-lists" \
            -o Dir::Cache="$TOOLS/dl/apt-cache" \
            -o APT::Get::List-Cleanup=0 download \
              libx11-6 libx11-data libxrender1 libxfixes3 libxi6 libxkbcommon0 libsm6 libice6 \
              libxext6 libxxf86vm1 libxrandr2 libxcursor1 libxinerama1 libxcb1 libxau6 \
              libxdmcp6 libbsd0 libmd0 libglvnd0 libglx0 libgl1 libegl1 libdrm2 ) || \
          echo "warning: could not fetch the X11/GL libraries; install them with your package manager if Blender will not start" >&2
        for deb in "$TOOLS"/dl/deb/*.deb; do
          [ -f "$deb" ] || continue
          dpkg-deb -x "$deb" "$TOOLS/blender-libs" 2>/dev/null || true
        done
        if [ -d "$TOOLS/blender-libs/usr/lib/x86_64-linux-gnu" ]; then
          cp -a "$TOOLS/blender-libs/usr/lib/x86_64-linux-gnu/." "$TOOLS/blender-libs/"
          rm -rf "$TOOLS/blender-libs/usr"
        fi
      fi
      if [ -x "$TOOLS/blender-run" ]; then
        expect_version blender "$("$TOOLS/blender-run" --version 2>/dev/null | head -n 1)" "$EXPECT"
      else
        expect_version blender \\
          "$(LD_LIBRARY_PATH="$TOOLS/blender-libs" "$TOOLS/blender/blender" --version 2>/dev/null | head -n 1)" "$EXPECT"
      fi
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
    rhr)
      # A Python tool, not a release binary: one venv under .tools/, pinned to the tested version.
      if [ -x "$TOOLS/rhr" ]; then
        echo "rhr already installed: $("$TOOLS/rhr" --version 2>/dev/null | head -n 1)"
      else
        python3 -m venv "$TOOLS/rhr-venv"
        "$TOOLS/rhr-venv/bin/pip" install --quiet --pre "roblox-headless-renderer==$RHR_VERSION"
        ln -sf "rhr-venv/bin/rhr" "$TOOLS/rhr"
      fi
      expect_version rhr "$("$TOOLS/rhr" --version 2>/dev/null | head -n 1)" "rhr $RHR_VERSION"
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
      echo "error: unknown tool '$tool' (expected rojo, luau, luau-lsp, gltf-transform, gltfpack, blender, selene, yt-dlp or rhr)" >&2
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
    rhr) echo "  rhr          $("$binary" --version 2>/dev/null | head -n 1)" ;;
  esac
done
