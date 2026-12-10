# Resume this project in a new chat

This private repo is the memory of the Hidden Gems build. If the old chat is lost, clone this repo
and continue from it. The repo deliberately tracks the working `.env`.

Snapshot date: 2026-12-10.

## Live state

- Experience: https://www.roblox.com/games/10782124458 (Hidden Gems)
- Place id `103313615111046`, universe id `10782124458`
- Build **60** in this repo
- Live place is version **240** (build 59) until build 60 is published
- `scripts/check_resume.py` prints both numbers and checks them against the feed

## What is built

- The quarry hub, seven islands, Verdant Wilds, the Abyss, the Cinder Descent and the Atlas
  territories are built by `projects/hidden-gems/src/server/Boot.luau`.
- Every player keeps a seven-band **rainbow run trail**. It shows whenever the humanoid runs,
  with or without a card deck (`projects/hidden-gems/src/client/PartyTrail.luau`).
- **The Endless Descent** is new: a round mine hole in the quarry courtyard at `(20, 0, -15)`,
  eight dungeon floors from y=-150 to y=-976, a fall that drops you one floor, DEEPER and
  SURFACE pads on every floor, 24 gem seams, and a sealed floor 8.
- Layout: `projects/hidden-gems/src/shared/DescentPlan.luau` (pure, endless floor generator).
  Geometry: `projects/hidden-gems/src/server/EndlessDescent.luau`.
- Design note: `docs/hidden-gems-endless-descent.md`.

## Important: the Edit preview is not baked in v240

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

1. Test floors 2 → 3 → 8 in Studio Play and record a clip. The last fix (tube flush with the next
   floor) is gate-checked but was not walked, because Studio was closed.
2. Give the floors their own identity: traps, gate rooms, a boss floor, per-floor hazards.
3. Build floors past eight while descending, instead of stopping at the sealed plug.
4. Give the descent its own gem collection instead of feeding the Meridian roster.

## Warning

The repo holds live keys and is private. If it is ever shared or made public, rotate every key in
`.env` and commit the new file. `.env` is tracked on purpose even though `.gitignore` lists it; do
not `git rm --cached` it unless you have another copy of the keys.
