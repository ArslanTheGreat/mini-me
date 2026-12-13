# Visual capture: the real Studio MCP Play-mode path

Roblox Studio is a Windows desktop application. This build host is a Linux VM, so it can
build, publish and inspect the server DataModel, but it cannot run Studio, render a player
viewport, or take a Roblox screenshot. Studio's MCP server is a **local stdio process** on
the PC, not an HTTP URL. The new client in this repo replaces the old edit-only recording
scaffold with a real Play-mode run.

## Let the cloud agent see your Studio (bridge + tunnel)

A cloud agent can only look at the game if the Studio MCP server has a URL. The bridge in
[`scripts/playtest/mcp_http_bridge.py`](../scripts/playtest/mcp_http_bridge.py) is that URL:
it keeps Studio's stdio process on your PC and forwards the tools over local HTTP.

**On the PC**, with the built place open in Studio and MCP enabled, double-click
`scripts\playtest\start_capture.cmd`, or run:

```powershell
py -3 scripts\playtest\start_capture.py
```

It makes a random token, starts the bridge on `127.0.0.1:8787`, starts `cloudflared`, waits
for the public URL, and prints the two values. It also writes them to
`captures\bridge-secrets.txt` (gitignored). Save them in
**Freebuff → Settings → Project settings → Secrets** as `ROBLOX_MCP_BRIDGE_URL` and
`ROBLOX_MCP_BRIDGE_TOKEN`. Do not paste either value into the chat. Keep the window open;
Ctrl+C stops both. If `cloudflared` is missing, install it with
`winget install --id Cloudflare.cloudflared`. Then send the agent a message: project secrets
reach its commands only from the next message.

Check the whole path before you save the values:

```powershell
py -3 scripts\playtest\mcp_http_bridge.py check
```

It prints the tool count, whether `screen_capture` is present, the connected Studio and its
state. `check` and `capture` read `ROBLOX_MCP_BRIDGE_URL` and `ROBLOX_MCP_BRIDGE_TOKEN` from
the environment, so no secret goes on the command line. The agent then runs:

```bash
python3 scripts/playtest/mcp_http_bridge.py capture --out captures/start-screen --play --click-play
```

More than one Studio window? Start the hub once with
`py -3 scripts\playtest\studio_hub.py hub --tunnel`, then one
`py -3 scripts\playtest\studio_hub.py start` per window, and add `--target <place id or name>`
to every agent call. The full setup is in [`MULTI-STUDIO.md`](MULTI-STUDIO.md).

Manual alternative, if you want two terminals:

```powershell
$env:ROBLOX_MCP_BRIDGE_TOKEN = "<a long random secret>"
py -3 scripts\playtest\mcp_http_bridge.py serve --port 8787
cloudflared tunnel --url http://127.0.0.1:8787
```

What the agent gets back: `01-start-screen`, `02-start-screen-settled`, `03-after-play`,
`04-hud` PNGs and `capture-report.json` with the console output, the Play button rectangle it
clicked, and whether `HiddenGemsStart` was gone while `HiddenGemsHUD.Enabled` was true. That
is how the title screen, the pop and the Play handoff can be checked without a screenshot
from you.

**Call `screen_capture` with `capture_id` and `studio_id` only.** Pass 154 sent
`camera_position` and `look_at_position` with every shot, and every shot came back empty while the
studio side got real PNGs from the same tunnel. The bridge's own `look` and `capture` commands pass
no camera arguments; use that shape, or the command, not a hand-built call.

For anything other than the title screen, `look` takes N plain viewport shots after Play:

```bash
python3 scripts/playtest/mcp_http_bridge.py look --out captures/look --play --shots 4
```

Use it after a Luau call moves the camera or the character, so the agent can inspect the
pickaxe, a vein or a HUD state it just changed.

For motion, `clip` records a short playtest video:

```bash
python3 scripts/playtest/mcp_http_bridge.py clip --out captures/clip --play --click-play --seconds 6
```

### Save the built world into the place

The world is built by `Boot` at run time, so a fresh place shows only the old `StaticMap` in
Edit. Build the real world in Edit, capture it, and save the place:

```bash
python3 scripts/playtest/mcp_http_bridge.py preview --out captures/preview
```

On the Studio PC, the same save runs without a tunnel:

```powershell
py -3 scripts\playtest\start_capture.py --preview
```

`preview` stops Play, requires `ServerScriptService.Server.Boot` in the Edit data model,
waits for `HiddenGemsWorld`, refuses a world under 1,000 descendants, renames it to
`StaticMap`, takes an overview and a hub shot, calls `save_place`, and reads the map back.
The rename keeps the old fallback rule: a successful Play build removes `StaticMap`, and a
failed Play build leaves it as the visible map. It never publishes. Add `--no-save` to look
without saving. The first build can take a few minutes; the bridge now waits up to 600
seconds for one call.

`--click-play` presses the title button first, so the clip shows the game, not only the title
screen. Leave it off to record the start-screen animation.

Studio writes the clip on your PC. The bridge reads that file and sends it to the agent, so
the agent gets a `clip-1.mp4` it can open. The bridge uses Studio's `video_capture` tool when
the build has one, and falls back to a video argument on `screen_capture`. `clip-report.json`
records the tool arguments and
the schema keys of your Studio build. If your build uses another argument name, pass it with
`--arg key=value` (for example `--arg record_video=true`).

Safety of that tunnel, read before you run it:

- the bridge refuses to start without `--token`, and answers `401` without it;
- it binds `127.0.0.1`, so only the tunnel reaches it;
- `save_place` is allowed: it is Ctrl+S and never publishes. Use `preview` to build the
  run-time world in Edit, capture it, and save the place so the viewport is not empty;
- anyone who has both the URL and the token can run Luau and drive Studio, so stop the
  tunnel and the bridge with Ctrl+C when the session ends;
- a quick tunnel is a throwaway hostname, not a service to leave running.

Verified on this host: `start_capture.py` starts the bridge and a fake tunnel, writes the
secrets file, and stops both on Ctrl+C; `check` reports the tools and the Studio; `capture`
writes four PNGs, `look` writes N shots, and `clip` inlines a local video file into a saved
MP4, all against a fake stdio MCP server. `401` without a token still holds, and `preview`
builds, captures and saves against a fake bridge. No real Studio handshake, real tunnel or
real Studio video has been run from here.

**If you would rather not open a tunnel**, run the same capture on the PC and attach the
PNGs to the chat:

```powershell
py -3 scripts\playtest\studio_mcp_capture.py --out "captures\playtest"
# or, for the start screen only:
py -3 scripts\playtest\mcp_http_bridge.py capture --url http://127.0.0.1:8787 --token <secret> `
  --out captures\start-screen --play --click-play
```

## What the client does

[`scripts/playtest/studio_mcp_capture.py`](../scripts/playtest/studio_mcp_capture.py) launches
Studio's own `mcp.bat`, selects the open Studio instance, and calls:

1. `get_studio_state` and `start_stop_play` — starts an actual playtest.
2. `execute_luau` on the client to wait for the local player and the Pickaxe.
3. `character_navigation` — walks the character to the nearest vein.
4. `user_keyboard_input` — sends a real **E** hold, then a click fallback, so the tool's
   `Activated` path and the ProximityPrompt both get a chance.
5. `screen_capture` — saves the viewport as PNG (`spawn`, `at-vein`, `after-mining`).
6. `execute_luau` on the server — confirms `MicaTheMiner` exists with a Humanoid.
7. `get_console_output` and `start_stop_play` to stop.

It writes `playtest-report.json`. It **fails** (exit 3) when there is no valid PNG screenshot,
when the Pickaxe never equips, when `MicaTheMiner` is missing, or when the player's `Gems`
attribute did not increase, so a pretty picture cannot masquerade as a working pickaxe loop.

## One-time setup on the Windows PC

Run these steps on the same signed-in desktop session that will run Studio.

1. Install Roblox Studio and sign in.
2. Open the built place in Studio.
3. In Studio open **Assistant → MCP Servers** and turn on **Enable Studio as MCP server**.
   Leave Studio open and the desktop unlocked.
4. Install Python 3.10+ (the `py -3` launcher is enough). No Node package, open port or
   tunnel is needed. The mining capture needs no ffmpeg; the look tour uses ffmpeg to record
   the desktop (`winget install Gyan.FFmpeg`), but still captures stills without it.
5. Install Rojo once if it is not on `PATH` (the built `.rbxlx` is gitignored, so a clean
   clone has no place file): download `rojo.exe` from
   <https://github.com/rojo-rbx/rojo/releases> and put it on `PATH`, or use
   `cargo install rojo`. Then build from the clone root:

   ```powershell
   cd C:\path\to\mini-me
   rojo build projects/hidden-gems/default.project.json -o "projects/hidden-gems/build/Hidden Gems.rbxlx"
   ```

## The exact command to run on the PC

With Studio open on the built place and MCP enabled:

```powershell
cd C:\path\to\mini-me
py -3 scripts\playtest\studio_mcp_capture.py `
  --place "projects\hidden-gems\build\Hidden Gems.rbxlx" `
  --out "captures\playtest"
```

If more than one Studio window is open, name the one to use:

```powershell
py -3 scripts\playtest\studio_mcp_capture.py `
  --place "projects\hidden-gems\build\Hidden Gems.rbxlx" `
  --studio "Hidden Gems" `
  --out "captures\playtest"
```

Useful flags:

| Flag | Meaning |
| --- | --- |
| `--studio-id <id>` | exact id from `list_roblox_studios` |
| `--allow-any-studio` | skip the default name check against `--place` (only if a renamed place is intentional) |
| `--studio-wait 45` | seconds to wait for Studio to appear |
| `--startup-wait 8` | seconds for Play mode and the character to settle |
| `--keep-playing` | leave the playtest running for manual inspection |
| `--mcp-cmd "..."` | override the launcher; default `%LOCALAPPDATA%\Roblox\mcp.bat` |

The default launcher is `cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`. That is the whole
"capture endpoint": a local stdio process, not a public URL. Do not expose it on an
unauthenticated port; Studio MCP can edit and save the open place.

## Self-hosted runner: the unattended version

The checked-in [roblox-capture workflow](../.github/workflows/roblox-capture.yml) now runs the
same MCP client instead of the old edit-only screen recorder.

1. On the Windows PC, run
   [`scripts/playtest/setup_windows_runner.ps1`](../scripts/playtest/setup_windows_runner.ps1)
   from a **non-elevated** PowerShell as the user who is signed in to Studio:
   `powershell -ExecutionPolicy Bypass -File scripts\playtest\setup_windows_runner.ps1`.
   It downloads GitHub's official runner, asks for the one-time token from
   **Settings → Actions → Runners → New self-hosted runner** (Windows x64), and configures the
   `roblox-studio` label. Or install a GitHub Actions **self-hosted runner** for
   `ArslanTheGreat/mini-me` manually as that same user.
2. Give it the custom label `roblox-studio`.
3. Start it with `run.cmd` from the signed-in desktop session, **not** as a Windows service
   (a service runs in Session 0 and cannot open an interactive Studio window).
4. Keep Studio installed, signed in, and **MCP enabled**. The workflow can open a built place
   if Studio is not already running; if Studio is already open, make sure the built place is
   the open tab.
5. From GitHub, run **Actions → roblox-capture → Run workflow** with the place path. The
   artifact is named `roblox-mcp-capture-<run-id>`.

The runner needs only outbound GitHub/HTTPS. There is no inbound endpoint to configure.

### The look tour and desktop video

The [roblox-tour workflow](../.github/workflows/roblox-tour.yml) adds a visual pass on the same
runner. It starts Play, then captures six named frames: spawn eye-level, a quarry wide, the
nearest active `CrystalVein`, the open Muse gallery, the nearest expedition gate and the Wilds
arch. The shot list and camera offsets live in
[`scripts/playtest/tours/hidden-gems.json`](../scripts/playtest/tours/hidden-gems.json), so
framing can be tuned without editing Python.

At the same time, ffmpeg's `gdigrab` records the desktop for up to five minutes at 1280 px
wide. When ffmpeg is on `PATH`, the artifact `roblox-tour-<run-id>` contains `tour.mp4`, the
six PNGs, `tour-report.json` and the ffmpeg log; without it you still get the six PNGs. Keep
Studio maximized on the primary monitor and the desktop unlocked: a locked or disconnected
session records black. The workflow activates the Studio window before the tour, so minimize
the runner console as well. The recording is silent and desktop-only; the compact phone layout
and a guaranteed dusk/night frame are follow-ups, not claims of this pass.

Run it from **Actions → roblox-tour → Run workflow**, or let the agent dispatch it once the
runner is online. The manual command is:

```powershell
py -3 scripts\playtest\tour_capture.py `
  --place "projects\hidden-gems\build\Hidden Gems.rbxlx" `
  --out "state\playtests\tour"
```

The tour exits **0** only when all six frames were saved and no console error line appeared;
**3** means at least one shot failed and `tour-report.json` names it; **2** means the MCP
backend or Studio connection failed. A missing gallery button, a gallery that never became
visible, or a timed-out walk is reported as a failed shot, never rounded up to a pass. Like the mining client, the tour's JSON-RPC
sequence is unit-tested against a fake stdio server; the first real Windows run may need one
camera offset or stand-point adjustment.

## What is proven, and what still needs your PC

The v46 headless inspector proves the **server** side: the Quarry's **201 textured, anchored
mesh models** cover all **20 free map asset IDs**, including **25/25 ForestRing clones** outside
the walls with **0 cliff AABB overlaps**; the MineGate, Tunnel and five invisible
boundary parts exist with a **6.70-stud physical opening matching the arch**; the **three R6
crew** characters have three Animators, **nine successfully loaded animation tracks** and three
nameplates, with two held pickaxes and one lantern; all three stood on pavement and none
overlapped a cave prop or solid camp prop; Mica moved **10.15 studs** during `mica_walk_delta`; and the Tool takes
the **textured 3.20-stud mesh** path. The six veins
remain, the **nine cave props** are textured, anchored, non-collidable, prompt-free, grounded at
nine distinct positions, cover all five v38 KayKit asset IDs and keep 5.79 studs of minimum
centre clearance, and the 19 positional sounds are unchanged at 6/6/6/1 with 19/19 loaded.

That is open-cloud server evidence, not a player screenshot. MeshParts loading in the DataModel
does not show how the quarry is framed from the spawn camera, whether the 4-stud floor and 8-stud
walls line up from a player's eye height, whether Bram and Nell's R6 animation reads at distance,
or whether the held pickaxe sits in the hand. Those are exactly what the Play-mode MCP run below
captures.

The portrait cards and first-discovery reveal are built from original Roblox UI primitives; the
new cave props use uploaded CC0 models. All of them need a Play-mode client run to be seen. The
MCP client above, and the six-shot look tour, are
that run. It has only been unit-tested against a fake stdio MCP server on Linux, because this
host has no Studio. The first real Windows run may need one timing adjustment
(`--startup-wait` or the vein waypoint) before the gem count changes.

What remains impossible from this Linux host alone:

- running `RobloxStudioBeta.exe` — there is no Linux Studio build;
- rendering a client viewport through Open Cloud — Luau Execution runs the server, not a
  player client;
- treating the experience thumbnail as proof — it is still Roblox's default placeholder.

A server boot check and a visual capture are different evidence. The inspector proves the
map, NPC and tools exist; the MCP client is what shows the character, the HUD, the portrait
reveal and the swing.
