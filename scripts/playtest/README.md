# Playtest + capture loop (Windows / Roblox Studio)

> **Not verified on Windows yet.** These scripts were written and unit-tested on Linux, where
> Roblox Studio and ffmpeg's `gdigrab` cannot run. The Python review step is tested end to
> end; the PowerShell launcher and the Luau harness have only been checked for structure.
> Run `-WhatIf` first, then a 1-minute real run, and expect to adjust the window/timing
> settings once on your machine. `studio_mcp_capture.py` is the direct Play-mode path: its
> JSON-RPC handshake, tool sequence and PNG saving are unit-tested against a fake stdio MCP
> server, but no real Studio handshake has been run from this Linux sandbox.

## Direct Studio MCP capture (recommended)

The direct client does the real loop: start Play, wait for the character, walk to a vein, hold
E, save `screen_capture` PNGs, check the player's gem count, and stop. It needs Studio open
with MCP enabled, but no HTTP endpoint and no ffmpeg:

```powershell
cd C:\path\to\mini-me
py -3 scripts\playtest\studio_mcp_capture.py `
  --place "projects\hidden-gems\build\Hidden Gems.rbxlx" `
  --out "captures\playtest"
```

See [`docs/visual-capture.md`](../../docs/visual-capture.md) for the exact PC setup and the
self-hosted runner workflow. The older ffmpeg/Claude harness below is retained for manual
recordings but is no longer the capture path the `roblox-capture` workflow uses.

## Look tour (the visual pass)

The mining capture proves the loop; the look tour is for judging the place. It frames the
spawn, quarry, nearest vein, Muse gallery, nearest gate and Wilds arch, and saves one PNG per
shot:

```powershell
cd C:\path\to\mini-me
py -3 scripts\playtest\tour_capture.py `
  --place "projects\hidden-gems\build\Hidden Gems.rbxlx" `
  --out "state\playtests\tour"
```

The six shots and their camera offsets are in
[`tours/hidden-gems.json`](tours/hidden-gems.json). The `roblox-tour` workflow runs the same
tour on the self-hosted `roblox-studio` runner and records the desktop with ffmpeg's `gdigrab`,
so its artifact contains both the stills and `tour.mp4`. The desktop must stay unlocked and
Studio maximized; install ffmpeg with `winget install Gyan.FFmpeg`. Exit `0` is a complete
tour, `3` is a partial tour with the failed shot named in `tour-report.json`, and `2` is a
backend/Studio connection failure.

This is the "play it, record it, judge if it works, fix it, test again" half of the Roblox
department. It turns a built `.rbxlx` into a recorded, reviewable playtest:

```
place.rbxlx ──► run_playtest.ps1 ──► playtest.mp4 + frames/*.png + manifest.json
                                                   │
                                                   ▼
                                         review_captures.py ──► review-request.md
                                                   │            └► review.json (verdict)
                                                   ▼
                                    pipeline: pass → publish, fail → fix → re-test
```

## Prerequisites

- Windows 10/11 with an **interactive desktop session** (`gdigrab` cannot capture a headless
  or disconnected RDP session).
- **Roblox Studio** installed and signed in. `run_playtest.ps1` finds it at
  `%LOCALAPPDATA%\Roblox\Versions\*\RobloxStudioBeta.exe`, or set `ROBLOX_STUDIO_PATH`.
- **ffmpeg** on `PATH`, or `FFMPEG_PATH`, or `-FfmpegPath`:
  `winget install Gyan.FFmpeg`
- **run-in-roblox** (optional but recommended) for an automated PASS/FAIL:
  download a release from https://github.com/rojo-rbx/run-in-roblox/releases, or
  `cargo install run-in-roblox`. Without it the script opens Studio and records a manual
  session, and there is no automatic verdict.
- Python 3.10+ for `review_captures.py` (this part also runs on Linux/macOS; it only reads
  files).

## Legacy fallback (not recommended)

The rest of this file is the older edit-session recorder. The pipeline and the self-hosted
workflow now use `studio_mcp_capture.py` above; keep these commands only for troubleshooting a
machine where the MCP client cannot connect.

## Build the place first

```powershell
cd C:\path\to\mini-me
rojo build -o build/hidden-gems.rbxlx
```

## One command

```powershell
# From mini-me\scripts\playtest
.\run_playtest.ps1 -PlacePath ..\..\build\hidden-gems.rbxlx -Minutes 4
```

That launches Studio through `run-in-roblox`, runs `StudioSmokeTest.server.luau`, records the
desktop for four minutes, extracts a frame every five seconds, and writes the manifest.

Useful variants:

```powershell
.\run_playtest.ps1 -PlacePath ..\..\build\hidden-gems.rbxlx -WhatIf          # show the plan, start nothing
.\run_playtest.ps1 -PlacePath ..\..\build\hidden-gems.rbxlx -WindowTitle "Roblox Studio"
.\run_playtest.ps1 -PlacePath ..\..\build\hidden-gems.rbxlx -Interactive      # you press Play
```

Recording always runs the full `-Minutes`; it is not trimmed when the harness exits early.
Set `-Minutes` to cover the playtest you want reviewed.

## What you get

Default output directory is `state/playtests/<UTC timestamp>/`:

| File | Meaning |
| --- | --- |
| `playtest.mp4` | Screen recording of the whole session (H.264, yuv420p). |
| `frames/frame_NNN.png` | One still every `-FrameSeconds`, in order. These are what the review looks at. |
| `manifest.json` | Place path and SHA256, harness kind and result, recording details, frame list, log excerpt, Studio version, machine. |
| `harness.stdout.log` / `harness.stderr.log` | Studio output including the `LEAD_SMOKE_RESULT:` line. |
| `ffmpeg.log` | Encoder/capture warnings. |
| `review-request.md` | Written by `review_captures.py`: rubric, frames, log excerpt, required JSON reply. |
| `review.json` | Written by `review_captures.py` only when a vision backend returned a verdict. |

Exit codes: `0` harness PASS and recording written, `1` harness FAIL, `2` missing prerequisite
(Studio, ffmpeg, place, harness script), `3` recording kept but no automated verdict,
`4` recording missing or empty.

The verdict comes from the `LEAD_SMOKE_RESULT: PASS|FAIL` line in the log, not from
`run-in-roblox`'s exit code (that tool exits 0 even when checks fail).

## Studio MCP backend (recommended on Windows)

Roblox Studio now ships a **built-in MCP server**. It runs as a local process and speaks the
Model Context Protocol over **stdio**; on Windows the launcher is
`%LOCALAPPDATA%\Roblox\mcp.bat`. It exposes the whole test loop to any connected AI client:

| Tool | What it gives the agent |
| --- | --- |
| `get_studio_state` | the open place, play state, available data models |
| `search_game_tree`, `inspect_instance` | every instance, property and attribute in Workspace/Explorer |
| `execute_luau` | run Luau in Edit/Client/Server and read the result |
| `start_stop_play` | start and stop a real playtest |
| `character_navigation`, `user_keyboard_input`, `user_mouse_input` | walk a route and simulate real input |
| `screen_capture` | a viewport screenshot, or a short recording during a playtest |
| `get_console_output` | the Output window: Luau errors, warnings, prints |
| `save_place` | Ctrl+S equivalent — never publishes. The bridge allows it. |

An MCP-capable client drives those tools. Roblox publishes an official plugin for it
(`Roblox/roblox-studio-agent-plugin`, connecting Claude and ChatGPT/Codex), and Claude
Code/Desktop can point at the same server.

### Does this remove the separate vision model?

**Mostly yes.** `screen_capture` returns image data to the client, and the client's own model
is what looks at it. If that model is multimodal (Claude, GPT-class), the agent sees the
viewport, the UI and the reveal animation directly — no ffmpeg, no `LEAD_VISION_CMD`, no
separate frame review. `get_console_output` gives it the runtime errors, and simulated input
plus `character_navigation` let it play the loop instead of guessing.

It does **not** help when:

- the client model cannot see images (then its "review" is prose about code, not gameplay);
- your MCP client is unavailable, or Studio is not open on this machine;
- you need a permanent recording for the audit trail (the MCP tool returns images to the
  client; the operator still decides what gets saved).

For those cases keep the ffmpeg + `review_captures.py` path below, which sends frames to a
vision backend. The two are interchangeable: both end in a `review.json` verdict.

### Run it

```bash
export LEAD_MCP_PLAYTEST_CMD='bash scripts/playtest/claude_mcp.sh'   # adjust to your client
python3 scripts/playtest/mcp_playtest.py "projects/hidden-gems/build/Hidden Gems.rbxlx" \
    --out projects/hidden-gems/captures-mcp --keep-prompt
```

PowerShell (Windows):

```powershell
$env:LEAD_MCP_PLAYTEST_CMD = 'pwsh -NoProfile -File scripts/playtest/claude_mcp.ps1'
python scripts/playtest/mcp_playtest.py "projects/hidden-gems/build/Hidden Gems.rbxlx" `
    --out projects/hidden-gems/captures-mcp --keep-prompt
```

The wrappers read `LEAD_MCP_PROMPT_FILE` (plus `LEAD_MCP_PLACE` and `LEAD_MCP_OUT`), which the
script sets in the client's environment, so no path is spliced into a command string. A custom
template can still use `{prompt_file}`, `{place}` and `{out}` as plain strings — the template is
not a shell. The wrappers also pass `--permission-mode acceptEdits --allowedTools
mcp__Roblox_Studio__*`: current Claude Code print-mode runs deny MCP calls without an allow
rule. Run the wrapper by hand once with `--keep-prompt` and confirm it prints the JSON verdict.

`screen_capture` returns image data to the client's model, and Claude Code has no way to write
those bytes to a `.png`; a `pass` without a file under `--out` is reported as `needs_review`,
not as a pass. Use the recorded fallback below when you need frame evidence on disk.

Setup checklist: latest Studio installed and signed in; MCP enabled in the Studio Assistant
UI; the client running on the same machine with the Roblox plugin/MCP entry configured — the
repo's [`.mcp.json`](../../.mcp.json) registers `%LOCALAPPDATA%\Roblox\mcp.bat` for Claude Code
(see [`docs/roblox-setup.md`](../../docs/roblox-setup.md) §2.3); the place built (see **Build
the place first**).

Exit codes: `0` pass with evidence, `1` fail, `2` bad input (place or rubric), `3` needs
review (no client, or a pass without a capture / fail without a failing line), `5` client
failure, timeout or unusable output. `review.json` and `review-request.md` are written into
`--out`.

## Getting a verdict from the frames

```powershell
python review_captures.py state\playtests\<stamp>\manifest.json
```

Without a backend it writes `review-request.md` and exits **3** (`needs visual review`) — hand
it to a human or a vision model. To automate it, set a command that accepts the prompt file
and the frame paths:

```powershell
$env:LEAD_VISION_CMD = 'my-vision-cli --prompt {prompt_file} --images {images}'
python review_captures.py state\playtests\<stamp>\manifest.json
```

- `{prompt_file}` is replaced with the generated request Markdown (which also lists every
  frame path, so a CLI that can open paths itself can ignore `{images}`).
- `{images}` is replaced with the quoted frame paths.
- The command must print JSON: `{"verdict": "pass"|"fail", "failing": [...], "notes": "..."}`.

Exit codes: `0` pass, `1` fail (another iteration), `2` bad manifest/missing captures,
`3` no backend configured, `5` backend error or unusable output. The script never reports a
verdict it did not receive.

## Pipeline contract

Until the overnight pipeline wires this stage up, run the two commands above by hand. The
contract the pipeline should use (a `LEAD_PLAYTEST_CMD` that runs `run_playtest.ps1` on your
Windows machine and copies the output directory back), by exit code:

- `0` — harness passed and the recording exists: the run may continue.
- `1` — harness failed or `review.json` says fail: feed `failing` into the next iteration.
- `3` — no verdict: stop as `needs_operator` and review `review-request.md` yourself.
- `2` / `4` — no playtest happened: never report the stage as passed.

## What the Luau harness checks

`StudioSmokeTest.server.luau` prints one line per check with a timestamp:

- data model loaded within 30 s;
- a `SpawnLocation` exists (or `Players.RespawnLocation` is set);
- at least one `BasePart` is tagged **Checkpoint**, ordered by an `Order` number attribute;
- counts interactables tagged **Interactable** / **MineTrigger** and remotes under
  `ReplicatedStorage` (informational — the Reviewer still checks validators);
- starts the simulation with `RunService:Run()` when running headless through
  `run-in-roblox` (guarded: logged as skipped if the API rejects it);
- in Play mode only, walks each checkpoint with `Humanoid:MoveTo` and fails if a checkpoint
  is not reached within 20 s;
- asks `CaptureService` for screenshots (`TakeScreenshotCaptureAsync` if present, otherwise
  `CaptureScreenshot`), all inside `pcall`; if the capture capability is unavailable it says
  so and relies on the ffmpeg recording instead.

Tag the parts the game must have, or the checks will fail honestly:

```lua
CollectionService:AddTag(checkpointPart, "Checkpoint")
checkpointPart:SetAttribute("Order", 1)
CollectionService:AddTag(depositPart, "MineTrigger")
```

## Troubleshooting

- **Black or empty video.** `gdigrab` needs an interactive desktop. Keep Studio on the
  primary monitor, maximized, and awake; do not lock the screen or use a disconnected RDP
  session.
- **`title=` captures nothing.** Window titles change with the place name. Leave
  `-WindowTitle` off (whole desktop) or copy the exact title from the taskbar.
- **Studio not found.** Pass `-StudioPath`; the newest `RobloxStudioBeta.exe` under
  `%LOCALAPPDATA%\Roblox\Versions` is used otherwise.
- **`run-in-roblox` hangs.** It waits for Studio to come online; the script kills it after
  the recording window plus two minutes and records `result: timeout`.
- **Everything skips.** A headless edit-mode run has no player, so the walking pass is
  skipped by design. For the route, use `-Interactive` and press Play, or run the harness as
  a server script in a real playtest.
- **Frames are huge.** 4K desktops produce large PNGs; lower `-Fps`, raise `-FrameSeconds`,
  or cap `--max-frames` in `review_captures.py`.
