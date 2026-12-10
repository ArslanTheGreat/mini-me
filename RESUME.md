# Resume this project in a new chat

This private repo is the memory of the Hidden Gems build. If the old chat is lost, clone this repo
and continue from it. The repo deliberately tracks the working `.env`.

Snapshot date: 2026-12-10.

## Live state

- Experience: https://www.roblox.com/games/10782124458 (Hidden Gems)
- Place id `103313615111046`, universe id `10782124458`
- Build **60** in this repo
- Live place is version **257** (build 60, Crown Isle and the crater descent)
- `scripts/check_resume.py` prints both numbers and checks them against the feed

## What is built

- The quarry hub, seven islands, Verdant Wilds, the Abyss, the Cinder Descent and the Atlas
  territories are built by `projects/hidden-gems/src/server/Boot.luau`.
- Every player keeps a seven-band **rainbow run trail**. It shows whenever the humanoid runs,
  with or without a card deck (`projects/hidden-gems/src/client/PartyTrail.luau`).
- **The Endless Descent** is new: eight dungeon floors from y=-150 to y=-976, a fall that drops
  you one floor, DEEPER and SURFACE pads on every floor, 24 gem seams, and a sealed floor 8.
  The mouth is now the crater centre of Crown Isle at `(-1150, 296, 0)`, not the quarry court.
- Layout: `projects/hidden-gems/src/shared/DescentPlan.luau` (pure, endless floor generator).
  Geometry: `projects/hidden-gems/src/server/EndlessDescent.luau`.
- **Crown Isle** is a second terraced sky island at `(-1150, 330, 0)`, radius 340, joined to
  Skyreach by an 18-stud bridge. Four grass terraces step into a 130-stud cloud crater; a
  market shelf with nine huts, four stalls and a crane sits on the west rim; a stone rim wall
  carries twenty cream banners; 147 trees and eight seams dress the terraces. A stone platform
  under a timber headframe in the crater is the Endless Descent mouth, reached by a cloud
  bridge from the lip. The quarry portal is at `(-62, 0, 48)`. Data:
  `src/shared/CrownPlan.luau`; geometry: `src/server/CrownIsle.luau`; sheet:
  `projects/hidden-gems/assets/specs/crown-isle.md`. Studio Play on 2026-12-10 built 8 seams,
  147 trees and 2,030 blocks, and a crater drop landed on floor 1 at Y -146.3 with
  `DescentFloor=1`. Captures: `projects/hidden-gems/captures/crown-isle/`. Published as place version **257** on
  2026-12-10 (Open Cloud HTTP 200).
- Design note: `docs/hidden-gems-endless-descent.md`.

## Showcase + playtest pass (source and Studio, not published)

Build 60 is still the live build. The working tree carries a presentation layer on top of the
same server and saves. It was exercised in Play mode through the Studio bridge on 2026-12-10;
`captures/playtest/` holds the real stills and a 7.9 s clip.

- `src/shared/Showcase.luau` (pure): eleven zone palettes, the rarity ladder, one-in-X maths from
  the real `Mining.weights` plus the server's one-step promotion chance, the speed lens and shake
  curves. `Mining.weights` is the read-only accessor the reveal uses.
- `src/client/BiomeDirector.luau`: smooth colour-correction, bloom, a thin segmented accent ring
  and ambient motes per zone. It never writes fog, ambient or the sun; those keep their owners.
- `src/client/ActionCamera.luau`: one camera owner for shake, hit-stop, speed FOV, the rare
  push-in, the scope's fixed lens and a local crew fade when a companion fills the lens. It yields
  to the cutscene controller and restores every value.
- `src/client/ProspectScope.luau`: hold right mouse (or press SCOPE) to lock first person at 50°,
  read a vein's distance, range status and live Legendary odds, and highlight the target. Q / E
  zoom, X closes. It never fires a remote; the server still owns every hit.
- `src/client/RarityReveal.luau`: multi-beat rare-vein sequence (three spinning dice, signal,
  climbing odds and stats, burst, name and badge, CONTINUE). A full beat needs one-in-eight or
  rarer; other Epic+ finds get a short badge. First finds keep the existing portrait card.
- `src/client/ArcadeHUD.luau`: LUCK / DEPTH / STREAK chips beside the depth map, tweened, plus a
  REACH bar that reads the next Atlas gate.
- `src/client/MotionJuice.luau`: take-off stretch, landing squash, dust puff.
- `src/client/SignGlow.luau`: zone-coloured outline on the existing station signs.
- `tests/Showcase.spec.luau`: 46 headless checks.

`captures/playtest/` is the in-game proof from the open Studio place: `hud.png`, `scope.png`,
`reveal-climb.png`, `reveal.png` and `reveal.mp4`. The client booted with no errors, the scope held
FOV 50.0°, and the HUD enabled after PLAY. The new scripts were injected into the open Edit place
on top of build 60 for the test and are **not saved there**; the repo source is authoritative.

`captures/showcase/` holds four stills and a 4.6 s clip. They remain an **offline design preview**
drawn from the real palette by `scripts/playtest/render_showcase_preview.py`.

## Important: the Edit preview is not baked in v257

The last Studio bake (11,947 parts) was overwritten when later builds were published. The current
place is the plain Rojo build, so its Edit view is the small grey fallback until someone runs the
preview command in Studio again:

```bash
python3 scripts/playtest/mcp_http_bridge.py preview --out captures/preview --timeout 600
```

That needs Studio open on the place with the bridge running.

## Clone a private repo

The repo is private. In a new chat, save the GitHub token in Freebuff project settings as
`GITHUB_TOKEN`, then clone with it (the shell has the variable):

```bash
git clone https://x-access-token:$GITHUB_TOKEN@github.com/ArslanTheGreat/mini-me.git
cd mini-me
```

The `.env` in the clone holds the same token, plus the Roblox, Discord, YouTube and model keys.

## Start

```bash
python3 scripts/check_resume.py               # .env, build file and feed agree
python3 scripts/maintain.py --check           # 535 tests, feed and docs
bash scripts/setup_tools.sh                   # rojo, luau, selene, yt-dlp into .tools/ (2 GB, gitignored)
python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test
```

## Publish a new build

Close the place in Studio first: an open Studio place makes Open Cloud return HTTP 400 "Server is
busy". Then:

```bash
python3 - <<'PY'
import sys; sys.path.insert(0, "scripts")
from lib import actions, env
env.load()
print(actions.execute("publish", "projects/hidden-gems/build/Hidden Gems.rbxlx",
                      department="world", note="what changed").as_dict())
PY
```

## Verify

```bash
python3 scripts/roblox_inspect.py --script scripts/roblox/diagnose.luau --json
```

Expect `ok: true`, `vein_count_after_boot=96`, `descent_floors=8`, `descent_depth=-976`,
`descent_vein_count=24`, `descent_dry=true`, and only the day/night loop skipped. A plain publish
replaces the bake, so `static edit-view map` is expected to fail until the preview runs again.

## Studio and the bridge

- The bridge runs on the user's PC through `python3 scripts/playtest/start_capture.py`. Its tunnel
  URL changes when it restarts; `ROBLOX_MCP_BRIDGE_URL` and `ROBLOX_MCP_BRIDGE_TOKEN` live in the
  environment, not in `.env`.
- Modes: `check`, `look`, `capture`, `preview`, `clip`.
- In Play, `screen_capture` ignores camera arguments and shows the Studio viewport. In Edit, set
  `workspace.CurrentCamera` through `execute_luau` and capture that.

## What is in the repo

- All source, tests, docs, the feed, the published build (`projects/hidden-gems/build/`), the
  current `.env`, the runtime `state/` and `journal/`, and the proof captures
  (`captures/endless-descent/` good set plus `captures/preview/`).

## What is not in the repo

- `.tools/` (2 GB): rebuilt by `scripts/setup_tools.sh`.
- Older capture sets from before the descent.
- Blender `.blend1` autosaves.

## Next steps

1. Open the place in Studio and Play: check the zone grade, the chips, a Legendary reveal and the
   squash. Re-run `start_capture.py --preview` to restore the Edit map, then publish only when the
   look is approved (a publish replaces the bake again).
2. Test floors 2 → 3 → 8 in Studio Play and record a clip. The last fix (tube flush with the next
   floor) is gate-checked but was not walked, because Studio was closed.
3. Give the floors their own identity: traps, gate rooms, a boss floor, per-floor hazards.
4. Build floors past eight while descending, instead of stopping at the sealed plug.
5. Give the descent its own gem collection instead of feeding the Meridian roster.

## Warning

The repo holds live keys and is private. If it is ever shared or made public, rotate every key in
`.env` and commit the new file. `.env` is tracked on purpose even though `.gitignore` lists it; do
not `git rm --cached` it unless you have another copy of the keys.
