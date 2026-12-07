# Hidden Gems — first playable slice

An original mining-and-collection prototype for Roblox, built from
`initiatives/hidden-gems.md`. One small map, six crystal veins, four living gem miners and a
pickaxe upgrade pad. No imported assets, no remotes: the server owns every reward.

Published to the operator's private test experience as version 12 on 2026-12-07 (version 7 was
the first slice; versions 10–12 added save safety, discovery, persistence and HUD polish). It
has not been playtested yet. The place is private; open it with the operator's account at
<https://www.roblox.com/games/10782124458>.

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
| `src/server/Main.server.luau` | World, veins, prompts, shop, player state, DataStore. |
| `src/client/Main.client.luau` | HUD, hint and discovery toasts built in code. |
| `tests/Mining.spec.luau` | Headless checks for the mining/roster functions. |
| `tests/SaveRules.spec.luau` | Headless checks for the no-overwrite save policy. |
| `tests/Persistence.spec.luau` | Fake-store integration: failed reads never write; recovery and clamping work. |
| `default.project.json` | Rojo map: shared, server and client scripts. |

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

## What is not checked

The server and client call Roblox globals, so the strict headless checker only covers
`src/shared` and `tests`. This slice has **not been playedtested**: no Studio, no capture and no
visual verdict on the machine that built it. Feel, fun and DataStore behaviour in a live server
still need a Studio session or a published test.
