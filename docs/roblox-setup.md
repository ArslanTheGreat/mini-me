# Roblox setup: publishing, playtests and screenshots

What this covers: the three credentials that let a run publish a place, the Windows Studio setup
that lets it playtest and take a build screenshot, and the local toolchain that builds a place in
the first place.

This page is written from the code in this repo (`scripts/lib/actions.py`,
`scripts/pipeline.py`, `scripts/playtest/`) and Roblox's current documentation. The publishing
path was exercised with a real Open Cloud key on 2026-12-07 (Hidden Gems, place versions 7 and
10–22; v22 booted and asserted in the Luau inspector); see [visual capture](visual-capture.md)
for the Windows bridge. The
Studio playtest path still has **not** been run from this repo. See
[What is proven](../README.md#what-is-and-is-not-proven) for what has actually been exercised.
Steps that are easy to get wrong carry the error you will see when they are wrong.

| You want | You need | Runs on |
| --- | --- | --- |
| Publish a verified place | `ROBLOX_API_KEY`, `ROBLOX_UNIVERSE_ID`, `ROBLOX_PLACE_ID` | any host, including a Linux VM |
| Playtest a place (verdict) | Windows + Studio + an MCP-capable, multimodal client | your Windows machine |
| Build screenshot after verification | the same MCP client, with the place open in Studio; only taken when the run has no playtest | your Windows machine |
| Build a `.rbxlx` at all | `rojo`, plus `luau`/`selene` for the checks | either (see [toolchain](#3-build-toolchain)) |

## 1. Publishing

Publishing is the only stage that changes the live place without Studio. It calls the Open Cloud
`POST /universes/v1/{universeId}/places/{placeId}/versions?versionType=Published` endpoint with
the place file bytes (`scripts/lib/actions.py`).

Open Cloud can also inspect a published place server-side, but that is a separate permission
(§1.7); it cannot produce screenshots or clips.

### 1.1 Create the experience and place

The API can only publish **into an existing place** — it cannot create an experience. In the
[Creator Dashboard](https://create.roblox.com/dashboard/creations), create an experience (New →
Experience). Keep it private while you test; a publish replaces the live place for real players.

### 1.2 Create an API key

1. Open [Credentials → API Keys](https://create.roblox.com/dashboard/credentials?activeTab=ApiKeysTab)
   and click **Create API Key**.
2. Name it something you will recognise later, e.g. `PLACE_PUBLISHING_KEY`.
3. Under **Access Permissions**, add the **`universe-places`** API system with the **write**
   operation (`universe-places:write`) and restrict it to that one experience. If this key will
   also upload models or audio, add the **Assets** API system with **write** (`asset:write`)
   and give it access to the same creator account.
4. Create it under your **user account, not a group**. Group-owned keys cannot be granted this
   permission.
5. Copy the key once — the dashboard will not show it again.

The publishing pipeline sends it as `x-api-key`; there is no OAuth flow and no client secret.
The Hidden Gems model pass used a key with both `universe-places:write` and `asset:write`.

### 1.3 Find the two IDs

- **Universe ID** — the experience's identifier. It is on the experience's page in the Creator
  Dashboard (and in the URL, `…/experiences/<UNIVERSE_ID>/…`).
- **Place ID** — open the experience, go to the **Places** tab, click the place; the redirect
  URL contains `…/places/<PLACE_ID>/configure`.

### 1.4 Put them in `.env`

`.env` already has empty lines for all three. It is gitignored — never commit
it or paste the values into chat or a prompt.

```
ROBLOX_API_KEY=…
ROBLOX_UNIVERSE_ID=…
ROBLOX_PLACE_ID=…
```

### 1.5 Prove the key before a run touches the experience

Run this yourself, with your own file, before any pipeline publish. It is the same request the
pipeline makes:

```bash
curl -i -X POST \
  -H "x-api-key: $ROBLOX_API_KEY" \
  -H "Content-Type: application/xml" \
  --data-binary @"build/hidden-gems.rbxlx" \
  "https://apis.roblox.com/universes/v1/$ROBLOX_UNIVERSE_ID/places/$ROBLOX_PLACE_ID/versions?versionType=Published"
```

| Response | Meaning |
| --- | --- |
| `200` + `{"versionNumber": N}` | credentials and scope are correct; that version is now published |
| `401` | the key is invalid or expired |
| `403` | the key lacks `universe-places:write`, or it is restricted to a different experience |
| `404` | wrong universe ID or place ID |
| `409` | the place is not part of that universe |

`Content-Type` matters: `application/xml` for `.rbxlx`, `application/octet-stream` for `.rbxl`
(the pipeline picks it from the file suffix).

### 1.6 Publish from a run

A plan that includes a `publish` task has it deferred until after verification (the pipeline
publishes only once the build checks pass). The upload happens only when you pass `--publish`:

```bash
python3 scripts/pipeline.py run initiatives/hidden-gems.md --publish …
python3 scripts/overnight.py run initiatives/hidden-gems.md --publish
```

The file that is uploaded is the exact place that just passed verification, not whatever is
newest in the folder. Outcomes, in the report, the progress message and the run's thread:

- `published as version N` — the upload succeeded.
- `deferred publish skipped: no --publish` — verification passed, nothing went live.
- `Deferred publish failed after verification: …` — the upload was attempted and refused; the
  run stops. This is the message you see when the three variables above are missing, so if it
  appears on a machine where you thought you had set them, check the environment the process
  actually inherited.

Rollback is done in the Creator Dashboard's version history; a bad publish does not need a code
change, but it does reach real players.

### 1.7 Inspect the published place without Studio

Open Cloud's **Luau Execution API** loads the current place in a headless task. The task can
read the real DataModel and `require` modules, so `scripts/roblox_inspect.py` requires
`ServerScriptService.Server.Boot` and reports the world, spawn, veins, shop and any startup
error.

Add both scopes to the **same key** (the value does not change):

1. [Credentials → API Keys](https://create.roblox.com/dashboard/credentials?activeTab=ApiKeysTab)
   → the key → **Access Permissions**.
2. Add the **Luau Execution API** with **write** and **read** operations:
   `universe.place.luau-execution-session:write` and
   `universe.place.luau-execution-session:read`.
3. Restrict it to the experience and save. `POST /api-keys/v1/introspect` will then list those
   scopes; publishing alone shows only `universe-places`.

```bash
python3 scripts/roblox_inspect.py          # current published version
python3 scripts/roblox_inspect.py --json
python3 scripts/pipeline.py run initiatives/hidden-gems.md --publish --inspect
```

The pipeline boots the place right after a live publish by default; `--no-inspect` opts out.
A missing Luau scope is recorded as `inspection_skipped` and does not undo the publish; a
returned task is recorded as `inspection` with its output in the digest. A task that finishes
`COMPLETE` but returns `ok=false` (missing world, vein, shop or spawn) is a failed inspection,
not a pass.

A task runs for at most five minutes, does **not** run the place's scripts automatically, and
has no physics. That is why the game's startup lives in `src/server/Boot.luau`: the task can
require it. A failed inspection is a failed check, not a playtest. Real screenshots and clips
still require Studio on Windows (§2).

## 2. Playtests and build screenshots (Windows)

Both use Roblox Studio's built-in **MCP server**, so one client covers gameplay review and the
post-verification build screenshot (`screen_capture` in edit mode). Neither works on Linux:
Studio has no Linux build and the recorder uses ffmpeg's `gdigrab`.

### 2.0 Direct Play-mode client (recommended)

Use this when you want the agent's own client to start Play, walk, mine and save screenshots,
not a Claude Code wrapper. On the Windows PC with Studio open on the built place and
**Assistant → MCP Servers → Enable Studio as MCP server** on:

```powershell
cd C:\path\to\mini-me
py -3 scripts\playtest\studio_mcp_capture.py `
  --place "projects\hidden-gems\build\Hidden Gems.rbxlx" `
  --out "captures\playtest"
```

It writes PNGs and `playtest-report.json`, and exits 3 if no screenshot was returned or the
player's gem count did not increase. The endpoint is the local `mcp.bat` stdio process, not a
URL; no port or tunnel is needed. The full setup and the self-hosted-runner form are in
[`visual-capture.md`](visual-capture.md). The older Claude prompt-wrapper path below still
works, but it cannot reliably write `screen_capture` bytes to disk.

### 2.1 Prerequisites

- Windows 10/11 with an **interactive desktop** session — locked screens and disconnected RDP
  sessions record black frames.
- Roblox Studio installed and signed in, with the place open.
- An MCP client whose model can see images (Claude Code, Claude Desktop, Cursor, VS Code, Codex
  CLI, Gemini CLI, Antigravity all offer quick connect). A client that cannot see images will
  describe the code instead of the gameplay, which is not a playtest.
- The place already built (see [toolchain](#3-build-toolchain)).

### 2.2 Enable Studio as an MCP server

1. Open **Assistant** in Studio.
2. Click **… → Manage MCP Servers** (**Settings → MCP Servers** in some versions).
3. Turn on **Enable Studio as MCP server**.
4. Use **Quick Connect** for your client (or the JSON/CLI configuration it shows), then restart
   the client. A green indicator shows how many clients are connected.

The tools that make the loop work: `get_studio_state`, `search_game_tree`, `inspect_instance`,
`execute_luau`, `start_stop_play`, `character_navigation`, `user_keyboard_input`,
`user_mouse_input`, `screen_capture`, `get_console_output`, `save_place`. `save_place` is the
Ctrl+S equivalent and never publishes.

### 2.3 Point the pipeline at your client

The template substitutes `{prompt_file}` (a path), `{place}` and `{out}` as plain strings; it is
not a shell. The prompt reaches the client on stdin. Start the client in the repo root so it
finds `.mcp.json`. Current Claude Code versions start `claude -p` in Manual mode, where a tool
that needs approval is denied; allow the Studio server and file edits for the session:

```powershell
# PowerShell (Windows)
$env:LEAD_MCP_PLAYTEST_CMD = 'pwsh -NoProfile -File scripts/playtest/claude_mcp.ps1'
```

```bash
# bash, e.g. WSL or a Linux client on the same machine
export LEAD_MCP_PLAYTEST_CMD='bash scripts/playtest/claude_mcp.sh'
```

The wrappers read `LEAD_MCP_PROMPT_FILE`, `LEAD_MCP_PLACE` and `LEAD_MCP_OUT`, which the
playtest script sets in the client's environment, so paths with spaces never have to survive a
command string. They also pass `--permission-mode acceptEdits --allowedTools
mcp__Roblox_Studio__*`: current Claude Code print-mode runs start in Manual mode and deny MCP
calls without that rule, and `acceptEdits` lets the client save files. Run the wrapper by hand
once with `--keep-prompt` before trusting it in a run.

One limit is worth knowing before you rely on this: the Claude wrapper receives the image in
its model context and has no supported way to write those bytes into `{out}`. A playtest that
otherwise passes will therefore land in `needs_review` (a pass with no file on disk). Use
`studio_mcp_capture.py` above when you need PNGs on disk; the Claude backend is best for
interactive work where the model just needs to look.

**This repo ships the Studio server config** in [`.mcp.json`](../.mcp.json): `cmd.exe /c` starts
`%LOCALAPPDATA%\Roblox\mcp.bat`, the stdio launcher Studio installs (Roblox's documented
Windows form; the `cd /d %LOCALAPPDATA%\Roblox && .\mcp.bat` variant is equivalent). Claude
Code reads project-scoped servers from `.mcp.json`; interactive `claude` asks once whether to
approve it (`claude mcp list` shows the status, `claude mcp reset-project-choices` forgets
approvals), while `claude -p` loads project servers without asking — which is also why you
should not run `claude -p` in a repo you do not trust.

Check the connection on Windows with `claude mcp list`: it should list `Roblox_Studio` as
`✔ Connected`, or `⏸ Pending approval` until you approve it once in an interactive `claude`
session. `claude mcp get Roblox_Studio` prints the command it spawns. Studio must be installed
and signed in; the launcher can start before a place is open.

For Claude Desktop, copy the `mcpServers` block from `.mcp.json` into
`%APPDATA%\Claude\claude_desktop_config.json` and restart it. Other JSON clients use their own
root key or shape (VS Code wants `servers`); prefer their quick-connect flow. The config is
Windows-only — `cmd.exe` and `%LOCALAPPDATA%` only exist there.

### 2.4 Legacy edit-recorder check (not the Play-mode capture path)

> The current Play-mode capture path is `scripts/playtest/studio_mcp_capture.py`, documented in
> [`docs/visual-capture.md`](visual-capture.md). This older client only sends a review prompt and
> does not start Play or walk the character.

```powershell
python scripts\playtest\mcp_playtest.py "projects\hidden-gems\build\Hidden Gems.rbxlx" `
    --out projects\hidden-gems\captures-mcp --keep-prompt
```

Exit codes: `0` pass with evidence, `1` fail, `2` bad input (place or rubric), `3` needs review
(no client, or a pass without a capture / a fail without a failing line), `5` client failure,
timeout or unusable output. `review.json` and `review-request.md` land in `--out`. A client that
answers without a capture or a failing line is reported as `3`, never as a pass.

### 2.5 The recorded fallback

If you want a permanent recording (or your client cannot see images), use the PowerShell
recorder. It needs:

```powershell
winget install Gyan.FFmpeg
# optional, for an automated PASS/FAIL instead of a manual session:
# https://github.com/rojo-rbx/run-in-roblox/releases
```

```powershell
cd scripts\playtest
.\run_playtest.ps1 -PlacePath ..\..\build\hidden-gems.rbxlx -Minutes 4 -WhatIf   # plan only
.\run_playtest.ps1 -PlacePath ..\..\build\hidden-gems.rbxlx -Minutes 4
```

It records the desktop, extracts a frame every five seconds and writes `manifest.json` into
`state/playtests/<stamp>/`. The verdict comes from the `LEAD_SMOKE_RESULT: PASS|FAIL` line in
the Studio log, not from `run-in-roblox`'s exit code. Frames are then reviewed by
`review_captures.py`, which prints a request and exits `3` unless a backend is configured:

```powershell
$env:LEAD_VISION_CMD = 'my-vision-cli --prompt {prompt_file} --images {images}'
python review_captures.py state\playtests\<stamp>\manifest.json
```

Without `LEAD_VISION_CMD` (or a working MCP client) frames stay unreviewed and the pipeline
reports `playtest_unavailable` rather than guessing. `scripts/playtest/README.md` has the full
contract, the harness checks and the troubleshooting list.

### 2.6 Which agent drives Studio — and what this chat can see

The Studio MCP server is a local stdio process, so its client must run on the machine where
Studio runs. This chat is a Linux sandbox with no MCP client and no access to your PC, so it
cannot be that client; it can build, verify and publish (section 1) and read captures a Windows
run posts to Discord. Two loops work:

**A. A local agent drives Studio.** Quick-connect a client (§2.1–2.2) and let it use the Studio
tools: `execute_luau` to change the place, `start_stop_play` and `character_navigation` to play
it, `screen_capture` to see the viewport, `get_console_output` to read errors. This is the
"change it, see it, change it again" loop, on your machine. The edits are real: work on a copy
and save versions. Connect only clients you trust; recent Studio versions can also call Open
Cloud with permissions you grant per game.

**B. The pipeline uses Studio as its playtest backend.** On Windows, clone the repo (it needs
Python 3.10+) and run it from the repo root — paths are `ROOT`-relative — copy `.env`, install
and quick-connect the client (§2.1–2.3), open the built `.rbxlx` in Studio, and run the
pipeline with `--playtest`. The prompt asks the client to
confirm the open place, play it, save `screen_capture` stills under
`projects/<slug>/captures/`, read the console and print the JSON verdict. The pipeline posts
the verdict and up to four captures (stills before clips) into the run's Discord thread when
the client saved them; a pass whose images stay inside the model is reported as `needs_review`.
The build screenshot is only taken when the run has no playtest.

Changes made here reach that machine with `git pull`, then a rebuild and `File → Open`. What
the run saw reaches me through the run thread: give me its name and I list the active threads,
fetch the messages and read the attachment images with the bot token. Playtest captures travel
through the same `post_media` path as the build preview; no real Studio capture has been
posted in this repo yet.

**Reaching a remote client.** The *pipeline* can only reach a client that is not local through
`LEAD_MCP_PLAYTEST_CMD`, and that command has to move the prompt out and the captures back.
`mcp_playtest.py` runs locally: it checks the place file, writes the prompt locally, and for a
`pass` requires at least one non-empty capture under its local `{out}` (a `fail` needs no
capture). The verdict arrives on stdout and the script writes `review.json` itself, so no
verdict file crosses. A wrapper therefore reads the prompt remotely, makes the place readable
there, and copies the captures back into the local output directory — otherwise a real pass is
rejected as a pass without a capture. SSH to the Windows box can work that way; this sandbox
has no MCP client, and it is not a supported path.

A publish from here rests on the compiler and spec checks because nothing on this side can
play the game; the checklist keeps the first publish on a private experience for that reason.

## 3. Build toolchain

The checks in `scripts/lib/roblox.py` shell out to three binaries:

| Tool | Used for |
| --- | --- |
| `rojo` | building the `.rbxlx` from the project tree |
| `luau` / `luau-analyze` | running pure modules headlessly and type-checking them |
| `selene` | style lint (on this host it fails to load its Roblox std; `luau-analyze` does the strict check) |

**Linux x86_64** (this repo's scripts pin that platform):

```bash
bash scripts/setup_tools.sh            # rojo, luau, selene into .tools/ (~42 MB)
bash scripts/setup_tools.sh rojo       # or one tool
```

`.tools/` is gitignored and rebuilt by that script — re-run it after a fresh checkout.

**Windows:** the script pins Linux binaries only, so install Rojo yourself
(`cargo install rojo`, or a release from https://github.com/rojo-rbx/rojo/releases) and put it on
`PATH`. `luau`/`luau-analyze` have Windows releases too if you want the checks there.

### 3.1 Preview stills and the reveal clip

`scripts/playtest/render_showcase_preview.py` draws the offline showcase preview: four stills and
a 13 s clip. One command installs everything on this page that git does not carry, and skips
whatever is already there:

```bash
bash scripts/setup_host.sh              # tools, fonts, ffmpeg, Python libraries and Blender
bash scripts/setup_host.sh --no-blender # skip the 1.2 GB Blender step
```

Three extras are optional, and each one fails with its own message:

| Missing | What you see | Fix |
| --- | --- | --- |
| DejaVu fonts | `OSError: cannot open resource`, raised by PIL, and no stills | the renderer reads `.tools/sysroot/usr/share/fonts/truetype/dejavu`, so unpack `fonts-dejavu-core` there (below) |
| PyAV | `PyAV is missing; stills only` and no `.mp4` | `python3 -m pip install --user --break-system-packages av` |
| `ffmpeg` on `PATH` | the `harness` playtest backend reports `playtest_unavailable` (§2.5 records with it) | put a static build on `PATH`, e.g. a symlink in `~/.local/bin` |

On a host without root, both the libraries and the fonts go into the same `.tools/sysroot` that
Blender uses, so nothing is installed system-wide:

```bash
mkdir -p .tools/sysroot
python3 -m pip install --user --break-system-packages pillow numpy matplotlib trimesh requests pyyaml av
curl -L --fail -o /tmp/ffmpeg.tar.xz \
  https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz
tar -xf /tmp/ffmpeg.tar.xz -C .tools && mv .tools/ffmpeg-*-static .tools/ffmpeg-static
ln -sfn "$PWD/.tools/ffmpeg-static/ffmpeg" ~/.local/bin/ffmpeg
ln -sfn "$PWD/.tools/ffmpeg-static/ffprobe" ~/.local/bin/ffprobe
mkdir -p .tools/debs && cd .tools/debs
apt-get -o Dir::State::lists=/tmp/aptroot/lists -o Dir::Cache::archives=. -y --download-only \
  install fonts-dejavu-core fonts-dejavu-mono
for d in ./*.deb; do dpkg-deb -x "$d" ../sysroot/; done
```

The `apt-get update` that fills `/tmp/aptroot/lists` needs no root either:

```bash
mkdir -p /tmp/aptroot/lists/partial
apt-get -o Dir::State::lists=/tmp/aptroot/lists -o Dir::Cache=/tmp/aptroot/cache update
```

## 4. End-to-end checklist

1. `bash scripts/setup_tools.sh` — rojo builds a place: `rojo build -o build/check.rbxlx`.
2. `.env` has the three publish variables; the `curl` in [1.5](#15-prove-the-key-before-a-run-touches-the-experience)
   returns `200` with a version number.
3. On Windows: Studio signed in, MCP server enabled, `claude mcp list` shows `Roblox_Studio`
   connected (approve it once in an interactive `claude` session if it says pending), and
   `mcp_playtest.py` exits `0` or `1` (a verdict) rather than `3`/`5`.
4. Set `LEAD_MCP_PLAYTEST_CMD` in the same environment the pipeline runs in.
5. A dry run first: `--plan-only` for the queue, then a run **without** `--publish` to see the
   `deferred publish skipped` line.
6. Then `--publish` against a **private** experience, and check the dashboard's version history
   for the version number the thread reported.

## 5. What stays manual

- Creating the experience/place, and the API key (there is no API for either here).
- Anything that needs a human judgement call when `playtest` exits `3`.
- Ad spend: the roblox cap exists in code (200 credits/month, 20/day) but nothing spends it yet.
- Publishing from Linux CI: possible with the three variables, but the playtest gate cannot run
  there, so a run on such a host publishes on verification alone.
