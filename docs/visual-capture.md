# Visual capture: the real Studio MCP Play-mode path

Roblox Studio is a Windows desktop application. This build host is a Linux VM, so it can
build, publish and inspect the server DataModel, but it cannot run Studio, render a player
viewport, or take a Roblox screenshot. Studio's MCP server is a **local stdio process** on
the PC, not an HTTP URL. The new client in this repo replaces the old edit-only recording
scaffold with a real Play-mode run.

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
