# Headless Blender asset pipeline

This project uses **Blender 4.5 LTS in background mode** on the Linux host. No desktop
Blender is required for source generation, export, previews or the asset upload.

The binary is installed under the ignored `.tools/blender/` directory. A fresh host can
restore it with:

```bash
mkdir -p .tools/blender-download
curl -L --fail -o .tools/blender-download/blender.tar.xz \
  https://mirror.blender.org/release/Blender4.5/blender-4.5.14-linux-x64.tar.xz
tar -xf .tools/blender-download/blender.tar.xz -C .tools
ln -sfn blender-4.5.14-linux-x64 .tools/blender
```

Blender needs a few X/GL runtime libraries even in background mode. On a host without
root, download the packages with `apt-get ... install --download-only`, extract them with
`dpkg-deb -x` into `.tools/sysroot`, and run through `scripts/blender/run_blender.sh`. The
wrapper sets `LD_LIBRARY_PATH`; it does not install anything system-wide.

Without them `blender --version` stops at `error while loading shared libraries: libX11.so.6`.
These nine libraries were enough on Ubuntu 24.04:

```bash
mkdir -p /tmp/aptroot/lists/partial .tools/debs
apt-get -o Dir::State::lists=/tmp/aptroot/lists -o Dir::Cache=/tmp/aptroot/cache update
cd .tools/debs
apt-get -o Dir::State::lists=/tmp/aptroot/lists -o Dir::Cache=/tmp/aptroot/cache \
  -o Dir::Cache::archives="$PWD" -y --download-only install \
  libx11-6 libxext6 libxfixes3 libxi6 libxrender1 libice6 libsm6 libxkbcommon0 libgl1
for d in ./*.deb; do dpkg-deb -x "$d" ../sysroot/; done
```

Add `fonts-dejavu-core fonts-dejavu-mono` to that list too: the preview renderer
(`scripts/playtest/render_showcase_preview.py`) loads DejaVu from
`.tools/sysroot/usr/share/fonts/truetype/dejavu` and exits with `OSError: cannot open resource`
from PIL when it is absent. See `docs/roblox-setup.md` §3.1 for the preview and clip extras.

## Rule: spec before geometry

Every asset starts as a **three-view, seven-landmark** sheet in `projects/hidden-gems/assets/specs/`.
The sheet fixes the pivot, dimensions, palette, collision, LOD and fallback before a Blender
helper is written. The existing primitive stays in the game until the mesh load succeeds.

## Build the Tideferry

```bash
bash scripts/blender/run_blender.sh --background \
  --python scripts/blender/build_tideferry.py
```

Outputs:

- `projects/hidden-gems/assets/original/tideferry/tideferry.blend`
- `projects/hidden-gems/assets/original/tideferry/tideferry.glb`
- `projects/hidden-gems/assets/original/tideferry/tideferry-preview.png`
- a printed dimension/triangle report

The GLB is self-contained: solid PBR materials, no external texture files, no third-party
model data.

## Upload the model

The upload script uses the same Open Cloud key as publishing; it needs `asset:write` and
the creator user ID in `ROBLOX_CREATOR_USER_ID`.

```bash
python3 scripts/roblox_upload_asset.py \
  --file projects/hidden-gems/assets/original/tideferry/tideferry.glb \
  --name "Hidden Gems Tideferry (original)" \
  --out projects/hidden-gems/assets/original/tideferry/upload.json
```

The key is read from `.env` and never printed. The script polls the operation, refuses a
rejected moderation result, and writes only the asset ID/operation metadata to the JSON file.
Then put the ID in `src/shared/OriginalAssets.luau`, build, inspect and publish.

## Interactive Blender

If you want to edit the source by hand, install Blender 4.5 LTS on your own machine and open
`tideferry.blend`. This chat cannot drive a desktop Blender or Roblox Studio on your
computer: it has no route to your local filesystem. It can keep driving the headless source
here. A local Blender MCP bridge would only work if it listens on a machine this chat can
reach; that is not the current setup.
