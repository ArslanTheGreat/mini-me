# Resume this project in a new chat

This public repo is the memory of the Hidden Gems build. If the old chat is lost, clone this repo
and continue from it. The repo deliberately tracks the working `.env`.

Snapshot date: 2026-12-10. Last commit: `90cf2af` (branch `main`, pushed).

## Live state

- Experience: https://www.roblox.com/games/10782124458 (Hidden Gems)
- Place id `103313615111046`, universe id `10782124458`
- Build **60** in this repo (`Configs.luau` `buildVersion = 60`)
- Live place is version **257** (build 60, Crown Isle and the crater descent). Published 2026-12-10
  through Open Cloud, HTTP 200.
- `scripts/check_resume.py` prints both numbers and checks them against the feed
- Feed: `projects/hidden-gems/progress.json` (`place_version`, `build_version`, `checks`). It must
  hold a check line that names the live version, or `check_resume.py` fails.

## What is live in build 60 / version 257

- The quarry hub, seven islands, Verdant Wilds, the Abyss, the Cinder Descent and the Atlas
  territories are built by `projects/hidden-gems/src/server/Boot.luau`.
- **49 places** are planned in `projects/hidden-gems/src/shared/WorldPlan.luau`; `crown-isle` is in
  the `sky` layer. Sheet: `projects/hidden-gems/assets/specs/world-plan.md`.
- Every player keeps a seven-band **rainbow run trail** that shows whenever the humanoid runs
  (`projects/hidden-gems/src/client/PartyTrail.luau`).
- **Crown Isle** is a second terraced sky island at `(-1150, 330, 0)`, radius 340, joined to
  Skyreach by an 18-stud bridge at Z 0. Four grass terraces step into a 130-stud cloud crater; a
  market shelf with nine huts, four stalls and a crane sits on the west rim; a stone rim wall
  carries twenty cream banners; 147 trees and eight seams dress the terraces. A stone platform
  under a timber headframe in the crater is the Endless Descent mouth, reached by a cloud bridge
  from the lip. Data: `projects/hidden-gems/src/shared/CrownPlan.luau` (pure, `validate()`);
  geometry: `projects/hidden-gems/src/server/CrownIsle.luau` (~2,030 parts);
  sheet: `projects/hidden-gems/assets/specs/crown-isle.md`.
- **The Endless Descent**: eight dungeon floors from y -150 to y -976, a fall that drops you one
  floor, DEEPER and SURFACE pads on every floor, 24 gem seams, and a sealed floor 8. The mouth is
  the crater centre of Crown Isle at `(-1150, 296, 0)`, not the quarry court.
  Data: `projects/hidden-gems/src/shared/DescentPlan.luau`; geometry:
  `projects/hidden-gems/src/server/EndlessDescent.luau`; note: `docs/hidden-gems-endless-descent.md`.
- **Travel**: the quarry portal at `(-62, 0, 48)` is labelled CROWN ISLE / TRAVEL and lands at the
  Skyreach bridge head `(-415, 332, 0)`; the Crown landing portal at `(-844, 330, 18)` returns to
  the quarry `(0, 0, 18)`.
- **Presentation layer** (in the build, therefore live): `src/shared/Showcase.luau` (pure palettes,
  rarity ladder, odds maths), `src/client/BiomeDirector.luau` (zone colour grade, bloom, accent
  ring, motes), `src/client/ActionCamera.luau` (shake, hit-stop, speed FOV, rare push-in),
  `src/client/ProspectScope.luau` (hold right mouse for a first-person 50° scope with vein
  distance, range status and live odds), `src/client/RarityReveal.luau` (rare-vein beat, then
  CONTINUE), `src/client/ArcadeHUD.luau` (LUCK / DEPTH / STREAK chips and a REACH bar),
  `src/client/MotionJuice.luau` (stretch, squash, dust), `src/client/SignGlow.luau` (zone outline
  on station signs). `projects/hidden-gems/tests/Showcase.spec.luau` has 46 checks.
  Each name was found in the published `build/Hidden Gems.rbxlx`.

## Proof: what was seen, and what was not

Seen on the live build or in Studio Play:

- Studio Play built Crown Isle with `8 seams, 147 trees, 2030 blocks` and no errors.
- A drop from the crater at Y 306 landed on Endless Descent floor 1 at `(-1136.8, -146.3, 13.2)`
  in state `Running` with `DescentFloor=1`.
- Captures were viewed: `projects/hidden-gems/captures/crown-isle/01-hero.jpg` (whole island),
  `02-crater.jpg` (cloud crater, headframe, market), `03-market.jpg` (huts, sign),
  `04-top.jpg` (layout from above).
- The playtest stills and a clip: `projects/hidden-gems/captures/playtest/` (`hud.png`,
  `scope.png`, `reveal-climb.png`, `reveal.png`, `reveal.mp4`). The client booted with no errors,
  the scope held FOV 50.0° and the HUD enabled after PLAY.
- `projects/hidden-gems/captures/showcase/` holds four stills and a 4.6 s clip. They are an
  **offline design preview** drawn from the real palette by
  `scripts/playtest/render_showcase_preview.py`, not in-game shots.
- Gate: `python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test`
  returned `{"ok": true}` with all 35 Luau specs. `python3 scripts/maintain.py --check` passed
  (535 Python tests, feed, docs and links).

Not proven, open problems:

1. **Portal travel** was never triggered. Both prompts exist, are enabled and in range (7 studs at
   the quarry), but a simulated `E` press and `InputHoldBegin` through the bridge did not fire
   them. Ask the user to walk up and press E, or test with a real key event.
2. **The Edit view is grey.** The last Studio bake (11,947 parts) was replaced by the plain Rojo
   publish, so the Edit view shows a small grey fallback until the preview runs again. Crown Isle
   and everything else appear on **Play**.
3. **No view of version 257 in a running game.** The island was seen in Play before the publish,
   not after it.
4. `captures/crown-floor1-pass1-1.jpg` is dark; the session had reached night.
5. Floors 2 → 3 → 8 were gate-checked but never walked. The tube is now flush with the next floor.

## Start a new chat

```bash
git clone https://github.com/ArslanTheGreat/mini-me.git && cd mini-me
bash scripts/setup_host.sh                    # every tool git does not carry (~2 GB, no root)
python3 scripts/check_resume.py               # .env, build file and feed agree
python3 scripts/maintain.py --check           # 535 tests, feed and docs
python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test
```

`scripts/setup_host.sh` covers what a fresh host needs in one command: rojo, luau, selene and
yt-dlp, Blender 4.5 with its X/GL libraries and the DejaVu fonts, a static ffmpeg, and the
preview libraries (pillow, numpy, matplotlib, trimesh, requests, pyyaml, av). It skips whatever
is already in place, so it is safe to re-run. Use `--core` (45 MB), `--no-blender` or
`--no-ffmpeg` to install less.

`scripts/maintain.py --ack-source` refuses when the feed prose did not change. That is normal: only
run it after you change a feature line.

## Clone the repo

The repo is **public**, so a new chat reads or clones every file with no token:
https://github.com/ArslanTheGreat/mini-me

```bash
git clone https://github.com/ArslanTheGreat/mini-me.git
cd mini-me
```

A push still needs a token. Save it in Freebuff project settings as `GITHUB_TOKEN`; the shell then
has it. **Token trap:** the `GITHUB_TOKEN` inside `.env` is refused by GitHub ("Invalid username or
token"). Use the shell variable, not the file:

```bash
git -c credential.helper='!f(){ echo username=x-access-token; echo password=$GITHUB_TOKEN; };f' push origin main
```

## Publish a new build

Close the place in Studio first. An open Studio place makes Open Cloud refuse the publish
(HTTP 400/409 "Server is busy"); the lock can linger about 20 minutes.

```bash
python3 - <<'PY'
import sys; sys.path.insert(0, "scripts")
from lib import actions, env
env.load()
print(actions.execute("publish", "projects/hidden-gems/build/Hidden Gems.rbxlx",
                      department="world", note="what changed").as_dict())
PY
```

Expect `HTTP 200` and a version number. `actions.py` refuses to fake a success: a missing key or a
missing build raises. After a publish, update the feed `place_version`, add a check line that names
the version, and update this file, or `check_resume.py` fails.

## Verify the live place

```bash
python3 scripts/roblox_inspect.py --script scripts/roblox/diagnose.luau --json
```

Expect `ok: true`, `vein_count_after_boot=96`, `descent_floors=8`, `descent_depth=-976`,
`descent_vein_count=24`, `descent_dry=true`, and only the day/night loop skipped. A plain publish
replaces the bake, so the `static edit-view map` check is expected to fail until the preview runs.

## Studio and the bridge

- The bridge runs on the user's PC through `python3 scripts/playtest/start_capture.py`. Its tunnel
  URL changes when it restarts; `ROBLOX_MCP_BRIDGE_URL` and `ROBLOX_MCP_BRIDGE_TOKEN` live in the
  environment, not in `.env`.
- Modes: `check`, `look`, `capture`, `preview`, `clip`.
- In Play, `screen_capture` needs a `capture_id` and shows the Studio viewport, not the game
  camera. The helper `crown_shots.py` held the camera with RenderStepped and set Lighting ClockTime
  to 11 for the Crown captures.
- To restore the Edit map: open Studio on the place and run
  `python3 scripts/playtest/mcp_http_bridge.py preview --out captures/preview --timeout 600`.

## Where things are

- Source: `projects/hidden-gems/src/{shared,server,client}`.
- Tests: `projects/hidden-gems/tests/*.spec.luau` (Luau) and `scripts/test/` (Python).
- Build: `projects/hidden-gems/build/Hidden Gems.rbxlx` (1.5 MB, Rojo).
- Sheets: `projects/hidden-gems/assets/specs/`; design notes: `docs/`.
- Feed: `projects/hidden-gems/progress.json`.
- Captures: `projects/hidden-gems/captures/{crown-isle,playtest,showcase}/`; older sets in
  `captures/` at the repo root.
- Completeness check for a new chat: `git ls-files | wc -l` returns **898**, and `git status -sb`
  is clean and level with `origin/main`. The published build, the Crown captures, the playtest
  clip and `.env` are all tracked.

## What is not in the repo

- `.tools/` (2 GB): rebuilt by `scripts/setup_tools.sh`.
- Blender `.blend1` autosaves.

## Next steps, in order

1. Press Play on version 257 and look at Crown Isle, the quarry portal and a crater drop. Ask the
   user to send a screenshot, because the agent cannot open the game itself.
2. Fix portal travel if step 1 shows it broken. The prompts are in range; suspect the input path,
   not the trigger.
3. Re-run the preview in Studio so the Edit view stops being grey, then save.
4. Walk floors 2 → 3 → 8 and record a clip.
5. Give the floors their own identity: traps, gate rooms, a boss floor, per-floor hazards.
6. Build floors past eight while descending, instead of stopping at the sealed plug.
7. Give the descent its own gem collection instead of feeding the Meridian roster.

## Warning

The repo is public and tracks `.env`, so every live key in it is world-readable: Roblox, GitHub,
Anthropic, DeepSeek, Moonshot, Discord and YouTube. The operator chose this on 2026-12-10 so other
chats can read every file. Rotate the keys in the provider consoles if that changes. Keep `.env`
tracked; do not `git rm --cached` it unless you have another copy of the keys.
