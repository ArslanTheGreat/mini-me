# Resume this project in a new chat

This repo is the memory of the Hidden Gems build. If the old chat is lost, clone this repo and
continue from it. The repo is **private** and it deliberately contains the working `.env`.

## Live state

- Experience: https://www.roblox.com/games/10782124458 (Hidden Gems)
- Place id: `103313615111046`, universe id: `10782124458`
- Published build: **59**, place version **240**
- Last publish note: "build 59 shaft tube flush with each floor"

## What is in the world now

- The quarry hub, seven islands, Verdant Wilds, the Abyss, the Cinder Descent and the Atlas
  territories are all built by `projects/hidden-gems/src/server/Boot.luau`.
- **The Endless Descent** is new: a round mine hole in the quarry courtyard at `(20, 0, -15)`,
  eight dungeon floors from y=-150 to y=-976, a fall that drops you one floor, DEEPER and
  SURFACE pads on every floor, 24 gem seams, and a sealed floor 8.
- Layout data: `projects/hidden-gems/src/shared/DescentPlan.luau` (pure Luau, endless floor
  generator). Geometry: `projects/hidden-gems/src/server/EndlessDescent.luau`.
- Design note: `docs/hidden-gems-endless-descent.md`.
- The Edit preview is baked: `StaticMap` holds 11,947 parts, so Studio no longer shows the grey
  fallback.

## Start a new chat

```bash
git clone https://github.com/ArslanTheGreat/mini-me.git
cd mini-me
python3 scripts/maintain.py --check          # 535 tests, feed and docs
bash scripts/setup_tools.sh                  # rojo, luau, selene, yt-dlp into .tools/ (2 GB, gitignored)
python3 scripts/roblox_build.py build --project projects/hidden-gems --lint --test
```

`.env` is already in the clone (13 keys: Roblox, GitHub, Discord, model keys). If the clone is
made with a different account, the GitHub token in `.env` still works for push.

## Publish a new build

```bash
python3 - <<'PY'
import sys; sys.path.insert(0, "scripts")
from lib import actions, env
env.load()
print(actions.execute("publish", "projects/hidden-gems/build/Hidden Gems.rbxlx",
                      department="world", note="what changed").as_dict())
PY
```

Close the place in Studio first: an open Studio place makes Open Cloud return HTTP 400 "Server is
busy". Reopen it with the Studio MCP tool after the publish.

## Verify

```bash
python3 scripts/roblox_inspect.py --script scripts/roblox/diagnose.luau --json
```

Expect `ok: true`, `vein_count_after_boot=96`, `descent_floors=8`, `descent_depth=-976`,
`descent_vein_count=24`, `descent_dry=true`, and only the day/night loop skipped.

## Studio and the bridge

- The MCP bridge runs on the user's PC through `python3 scripts/playtest/start_capture.py`.
  The tunnel URL changes when it restarts; the URL and token live in the environment
  (`ROBLOX_MCP_BRIDGE_URL`, `ROBLOX_MCP_BRIDGE_TOKEN`), not in `.env`.
- Useful bridge modes: `check`, `look`, `capture`, `preview`, `clip`.
- In Play, `screen_capture` ignores camera arguments and shows the Studio viewport; use Edit
  mode with `workspace.CurrentCamera` set through `execute_luau` for framed shots.

## What is not in the repo

- `.tools/` (2 GB): rebuilt by `scripts/setup_tools.sh`.
- Old capture sets: only `captures/endless-descent/` and `captures/preview/` are included.
- Blender `.blend1` autosaves: gitignored.

## Next steps

1. Test floors 2 → 3 → 8 in Studio Play and record a clip. The last fix (tube flush with the
   next floor) is gate-checked but was not walked, because Studio was closed.
2. Give the floors their own identity: traps, gate rooms, a boss floor, per-floor hazards.
3. Build floors past eight while descending, instead of stopping at the sealed plug.
4. Give the descent its own gem collection instead of feeding the Meridian roster.

## Warning

The repo holds live keys. Keep it private. If it is ever made public or shared, rotate every key
in `.env` and update the file.
