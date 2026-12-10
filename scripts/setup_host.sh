#!/usr/bin/env bash
# Install everything git does not carry, so a fresh chat can build, verify, preview and
# render assets. Safe to re-run: every step skips what is already in place.
#
#   bash scripts/setup_host.sh               # everything (~2 GB, no root needed)
#   bash scripts/setup_host.sh --core        # rojo, luau, selene, yt-dlp only (~45 MB)
#   bash scripts/setup_host.sh --no-blender  # skip Blender and its X/GL libraries
#   bash scripts/setup_host.sh --no-ffmpeg   # skip the recorded-playtest recorder
#
# What goes where:
#   .tools/rojo, luau, selene, yt-dlp   scripts/setup_tools.sh, ~45 MB, needed to build
#   .tools/blender-* + .tools/blender   1.2 GB, needed only for asset meshes
#   .tools/sysroot                      289 MB of X/GL libraries and DejaVu fonts
#   .tools/ffmpeg-static                162 MB static ffmpeg for the harness playtest
#   ~/.local/bin/ffmpeg, ffprobe        symlinks onto PATH
#   ~/.local/lib/python3.12/site-packages  pillow, numpy, matplotlib, trimesh, requests,
#                                       pyyaml, av (~309 MB) for the preview renderer
#
# Delete .tools/blender-download afterwards: it keeps the 361 MB tarball.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TOOLS="$ROOT/.tools"
BIN="$HOME/.local/bin"
BLENDER_VERSION="4.5.14"
BLENDER_DIR="blender-${BLENDER_VERSION}-linux-x64"
BLENDER_URL="https://mirror.blender.org/release/Blender4.5/${BLENDER_DIR}.tar.xz"
FFMPEG_URL="https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz"
SYSROOT_LIBS=(
  libx11-6 libxext6 libxfixes3 libxi6 libxrender1 libice6 libsm6 libxkbcommon0 libgl1
  fonts-dejavu-core fonts-dejavu-mono
)
PIP_LIBS=(pillow numpy matplotlib trimesh requests pyyaml av)

CORE=0
WANT_BLENDER=1
WANT_FFMPEG=1
for arg in "$@"; do
  case "$arg" in
    --core) CORE=1 ;;
    --no-blender) WANT_BLENDER=0 ;;
    --no-ffmpeg) WANT_FFMPEG=0 ;;
    -h|--help) sed -n '2,20p' "${BASH_SOURCE[0]}"; exit 0 ;;
    *) echo "unknown option: $arg (try --help)" >&2; exit 2 ;;
  esac
done
if [ "$CORE" = 1 ]; then WANT_BLENDER=0; WANT_FFMPEG=0; fi

say() { printf '\n== %s\n' "$*"; }
have() { command -v "$1" >/dev/null 2>&1; }

mkdir -p "$TOOLS" "$BIN"

say "core tools (rojo, luau, selene, yt-dlp)"
if [ -x "$TOOLS/rojo" ] && [ -x "$TOOLS/luau" ] && [ -x "$TOOLS/selene" ]; then
  echo "   already installed: $("$TOOLS/rojo" --version 2>/dev/null || echo rojo)"
else
  bash "$ROOT/scripts/setup_tools.sh"
fi

if [ "$CORE" = 1 ]; then
  say "done (--core): nothing else was installed"
  exit 0
fi

say "python libraries for previews and clips"
missing=()
for mod in PIL numpy matplotlib trimesh requests yaml av; do
  python3 -c "import $mod" >/dev/null 2>&1 || missing+=("$mod")
done
if [ "${#missing[@]}" -eq 0 ]; then
  echo "   all present"
else
  echo "   missing: ${missing[*]}"
  if python3 -m pip install --user --break-system-packages --quiet "${PIP_LIBS[@]}"; then
    echo "   installed into ~/.local/lib"
  else
    echo "   warning: pip install failed; previews will not render until ${PIP_LIBS[*]} is present" >&2
  fi
fi

if [ "$WANT_FFMPEG" = 0 ]; then
  echo "   ffmpeg skipped (--no-ffmpeg)"
elif have ffmpeg && [ "$(command -v ffmpeg)" != "$BIN/ffmpeg" ]; then
  echo "   ffmpeg already on PATH: $(command -v ffmpeg)"
elif [ -x "$TOOLS/ffmpeg-static/ffmpeg" ]; then
  ln -sfn "$TOOLS/ffmpeg-static/ffmpeg" "$BIN/ffmpeg"
  ln -sfn "$TOOLS/ffmpeg-static/ffprobe" "$BIN/ffprobe"
  echo "   linked existing static build into $BIN"
else
  say "ffmpeg (static, no root)"
  curl -L --fail -o /tmp/ffmpeg.tar.xz "$FFMPEG_URL"
  tar -xf /tmp/ffmpeg.tar.xz -C /tmp
  rm -rf "$TOOLS"/ffmpeg-*-static
  mv /tmp/ffmpeg-*-static "$TOOLS/ffmpeg-static"
  ln -sfn "$TOOLS/ffmpeg-static/ffmpeg" "$BIN/ffmpeg"
  ln -sfn "$TOOLS/ffmpeg-static/ffprobe" "$BIN/ffprobe"
  echo "   installed: $("$BIN/ffmpeg" -version 2>/dev/null | head -1)"
fi

if [ "$WANT_BLENDER" = 0 ]; then
  echo "   blender skipped (--no-blender)"
  exit 0
fi

say "blender ${BLENDER_VERSION} (background mode)"
if [ -x "$TOOLS/blender/blender" ]; then
  # The wrapper sets LD_LIBRARY_PATH; the binary alone cannot load without .tools/sysroot.
  echo "   already installed: $(bash "$ROOT/scripts/blender/run_blender.sh" --version 2>/dev/null | head -1)"
else
  if [ ! -f "$TOOLS/blender-download/blender.tar.xz" ]; then
    mkdir -p "$TOOLS/blender-download"
    echo "   downloading 361 MB"
    curl -L --fail -o "$TOOLS/blender-download/blender.tar.xz" "$BLENDER_URL"
  fi
  tar -xf "$TOOLS/blender-download/blender.tar.xz" -C "$TOOLS"
  ln -sfn "$BLENDER_DIR" "$TOOLS/blender"
  echo "   unpacked to $TOOLS/$BLENDER_DIR"
fi

say "X/GL libraries and DejaVu fonts in .tools/sysroot"
if [ -f "$TOOLS/sysroot/usr/lib/x86_64-linux-gnu/libX11.so.6" ] \
   && [ -f "$TOOLS/sysroot/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf" ]; then
  echo "   already unpacked"
else
  have apt-get || { echo "error: apt-get is needed to fetch the libraries" >&2; exit 2; }
  have dpkg-deb || { echo "error: dpkg-deb is needed to unpack them" >&2; exit 2; }
  # Ubuntu lists go to /tmp so no root is required.
  mkdir -p /tmp/aptroot/lists/partial "$TOOLS/debs"
  apt-get -o Dir::State::lists=/tmp/aptroot/lists -o Dir::Cache=/tmp/aptroot/cache \
    -o Debug::NoLocking=1 update >/dev/null
  (
    cd "$TOOLS/debs"
    apt-get -o Dir::State::lists=/tmp/aptroot/lists -o Dir::Cache=/tmp/aptroot/cache \
      -o Dir::Cache::archives="$PWD" -o Debug::NoLocking=1 -y --download-only \
      install "${SYSROOT_LIBS[@]}"
  )
  mkdir -p "$TOOLS/sysroot"
  for deb in "$TOOLS"/debs/*.deb; do dpkg-deb -x "$deb" "$TOOLS/sysroot/"; done
  echo "   unpacked ${#SYSROOT_LIBS[@]} packages into $TOOLS/sysroot"
fi

say "check"
for tool in rojo luau selene yt-dlp; do
  printf '   %-13s %s\n' "$tool" "$([ -x "$TOOLS/$tool" ] && echo ok || echo MISSING)"
done
printf '   %-13s %s\n' ffmpeg "$(have ffmpeg && echo ok || echo MISSING)"
printf '   %-13s %s\n' blender "$(bash "$ROOT/scripts/blender/run_blender.sh" --version 2>&1 | head -1 || echo MISSING)"
printf '   %-13s %s\n' "python libs" "$(python3 -c 'import PIL,numpy,matplotlib,trimesh,requests,yaml,av;print("ok")' 2>/dev/null || echo MISSING)"

echo
echo "Host ready. Next: python3 scripts/check_resume.py"
