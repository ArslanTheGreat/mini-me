# Hidden Gems — first playable slice

An original mining-and-collection prototype for Roblox, built from
`initiatives/hidden-gems.md`. One small map, six crystal veins, four living gem miners and a
pickaxe upgrade pad. No imported assets, no remotes: the server owns every reward.

Published to the operator's private test experience as version 17 on 2026-12-07 (version 7 was
the first slice; versions 10–12 added save safety, discovery, persistence and HUD polish;
versions 13–17 add a static floor and spawn so the place is never an empty void, build the map
before DataStore setup, and run the exact boot through a headless inspector; the veins, shop
and HUD still depend on the server booting). It has not been playtested yet, and the original
startup failure has not been confirmed. The version counter advanced from 13 to 17 across this
repo's publishes; version 14 was not produced by this repo. The place is private; open it with
the operator's account at <https://www.roblox.com/games/10782124458>.

## The loop

1. Spawn by the crystal field. Hold **E** at a glowing vein.
2. Every hit pays gems scaled by your power. A vein takes three hits, then regrows as a
   random rarity after 5–9 seconds.
3. The first time you find a gem, a discovery card names it and the HUD's **GEMS FOUND** row
   lights it up. It auto-equips if it is stronger.
4. Stand on the pickaxe pad and hold **E** to buy the next level (40, 160, 360, … gems).
   Power is `pickaxe level × equipped gem power`, so every discovery speeds the loop up.
5. Find all four: **Mica** (Common, 1.25×), **Sable** (Rare, 1.6×), **Cinder** (Epic, 2.1×),
   **Halcyon** (Legendary, 3.0×).

Gems, pickaxe level, discoveries and the equipped gem persist in a DataStore
(`HiddenGems_v1`). The server saves on leave and every 90 seconds. If the save cannot be read
(two attempts), the session is still playable but **writes are disabled** for it, so a
transient DataStore failure cannot replace real progress with a fresh state; `Persistence.luau`
and its fake-store integration spec pin that behavior end to end.

## Files

| Path | What it owns |
| --- | --- |
| `src/shared/Mining.luau` | Pure rarity table, roster, pickaxe ladder, power and reward math. |
| `src/shared/SaveRules.luau` | Pure save policy: never overwrite an unreadable save. |
| `src/shared/Persistence.luau` | Load/save with an injected store; retries, sanitizes and refuses unsafe writes. |
| `src/server/Main.server.luau` | Live-server entry point; requires the boot module. |
| `src/server/Boot.luau` | World, veins, prompts, shop, player state, DataStore. A module so the cloud inspector can require the exact same startup path. |
| `src/client/Main.client.luau` | HUD, hint and discovery toasts built in code. |
| `tests/Mining.spec.luau` | Headless checks for the mining/roster functions. |
| `tests/SaveRules.spec.luau` | Headless checks for the no-overwrite save policy. |
| `tests/Persistence.spec.luau` | Fake-store integration: failed reads never write; recovery and clamping work. |
| `default.project.json` | Rojo map: shared, server and client scripts, plus the static `FallbackFloor`/`FallbackSpawn` in Workspace. |

There are no RemoteEvents or RemoteFunctions. ProximityPrompts are server-side and pass only
the player; the server checks distance, deposit state and a per-player cooldown before paying.

## Check it

From the repository root (the toolchain lives in `.tools/`):

```bash
.tools/rojo build projects/hidden-gems/default.project.json -o "projects/hidden-gems/build/Hidden Gems.rbxlx"
.tools/luau-analyze --mode=strict projects/hidden-gems/src/shared projects/hidden-gems/tests
(cd projects/hidden-gems && ../../.tools/luau tests/Mining.spec.luau && ../../.tools/luau tests/SaveRules.spec.luau && ../../.tools/luau tests/Persistence.spec.luau)
```

Or run the repository's own verifier, which does all three:

```bash
python3 - <<'PY'
import sys; sys.path.insert(0, "scripts")
from lib import roblox
v = roblox.verify("projects/hidden-gems")
for r in v.results:
    print(r.tool, "ok" if r.ok else "FAILED")
print("all green" if v.ok else "failures above")
PY
```

## Inspect the published place

A build and a publish do not prove the live place boots. The Open Cloud Luau Execution API can
load the published place and run one task inside it. The place keeps startup in a module for
this reason: the task requires `ServerScriptService.Server.Boot` and gets the world, veins,
shop and any startup error, without Studio.

```bash
python3 scripts/roblox_inspect.py
```

The same `ROBLOX_API_KEY` needs the Luau Execution scopes
`universe.place.luau-execution-session:write` and `:read`; publish access alone returns
`403 Scope not authorized`. The diagnostic returns a structured `{ok, failures}` assertion; a
task that finishes `COMPLETE` without an assertion, with `ok=false`, or with any failure is a
failed inspection. A task does **not** auto-run the place's scripts and does not run physics,
so this is server inspection, not a playtest or a screenshot.

## What is not checked

The server and client call Roblox globals, so the strict headless checker only covers
`src/shared` and `tests`. This slice has **not been playedtested**: no Studio, no capture and no
visual verdict on the machine that built it. Feel, fun and DataStore behaviour in a live server
still need a Studio session or a published test. The static floor and spawn guarantee somewhere
to stand, not that the full map or HUD started.
