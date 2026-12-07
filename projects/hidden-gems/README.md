# Hidden Gems — first playable slice

An original mining-and-collection prototype for Roblox, built from
`initiatives/hidden-gems.md`. One small map, six crystal veins, four gem character portrait
cards, Mica the miner NPC in the world, and a pickaxe upgrade pad. No imported meshes or UI
assets, no remotes: the server owns every reward.

Published to the operator's private test experience as version 34 on 2026-12-07 (version 7 was
the first slice; versions 10–12 added save safety, discovery, persistence and HUD polish;
versions 13–34 add a static floor, spawn and edit-view map so the place is never an empty void,
build the map before DataStore setup, explicitly auto-load the player character, give the
player a real equipped pickaxe, add original vector portrait cards and a first-discovery
reveal, add Mica, a visible NPC who walks the seams and mines them, add Roblox-provided
client-shipped sound cues, and run the exact boot through a headless inspector). Version 18
appeared between this repo's v17 and v19 and was not produced by this repo; close Studio
without saving if it is open. The v34 published place
booted successfully in the Open Cloud Luau inspector: static map, floor, spawn, six veins,
pickaxe pad, shared modules, pickaxe Tool factory, Mica's Humanoid/root, 19 positional sound instances across four cue types with exact
6/6/6/1 counts and all 19 loaded, plus the separate client-local discovery cue (20 instances and
five cue types total), and 6.2–8.5 studs of travel across inspector runs with three vein strikes
all asserted ok with no Luau errors. The inspector cannot create a
Player or equip it, so a live player's swing/reveal is still a separate visual check. The
place is private; open it with the operator's account at
<https://www.roblox.com/games/10782124458>.

In the **Studio edit view** there is no player character until you press **Play**; that is
Roblox's editor behaviour, not a missing avatar. v34 puts the title, six vein models, the
pickaxe pad, mine mouth, rails, paths, rim rocks and a static preview of **Mica · Miner** into
the place file itself, so the edit view shows a real character before any script runs.
Mica is an NPC preview there; on Play the server replaces her preview with the animated walker.
The interactive prompts, particles, HUD, portrait cards, first-discovery reveal and the
player's equipped pickaxe are added on Play/join. The player's own avatar still only appears
on Play/join; the delayed `LoadCharacter` fallback in the server is a safety net, not a way to
make an edit-view avatar.

## Concept art (not in-game screenshots)

These are original key-art illustrations made for this project. They are **concept art, not
captures** of the Roblox place: the in-game HUD portraits are separate procedural vector cards.
The actual player/Mica gameplay still requires the Windows Studio capture described in
[`docs/visual-capture.md`](../../docs/visual-capture.md).

![Mica swings a pickaxe at a mint crystal vein in the cavern](art/mica-mining-key-art.jpg)

| Mica · Common | Sable · Rare | Cinder · Epic | Halcyon · Legendary |
| --- | --- | --- | --- |
| [![Mica concept portrait](art/mica-portrait-thumb.jpg)](art/mica-portrait.jpg) | [![Sable concept portrait](art/sable-portrait-thumb.jpg)](art/sable-portrait.jpg) | [![Cinder concept portrait](art/cinder-portrait-thumb.jpg)](art/cinder-portrait.jpg) | [![Halcyon concept portrait](art/halcyon-portrait-thumb.jpg)](art/halcyon-portrait.jpg) |

[![Watch the concept teaser](art/concept-teaser-poster.jpg)](art/hidden-gems-concept-teaser.gif)

*[Watch the 5-second concept teaser](art/hidden-gems-concept-teaser.gif) (GIF, 2.5 MB) · concept art, not gameplay.* See
[`art/README.md`](art/README.md) and [`art/ART_PROMPTS.md`](art/ART_PROMPTS.md) for provenance,
prompts and the reproduction recipe.

Art files: the five full stills, four 256 px thumbnails, the teaser GIF, its poster,
`art/make_teaser.py` and `art/ART_PROMPTS.md`. Thumbnails link to the full-size pieces.

## The loop

1. Spawn by the crystal field. The pickaxe auto-equips; **click** to swing it at the nearest
   glowing vein. Holding **E** at the prompt is the fallback interaction.
2. Every hit pays gems scaled by your power. A vein takes three hits, then regrows as a
   random rarity after 5–9 seconds.
3. The first time you find a gem, an original portrait card opens in the discovery reveal and
   the matching framed card in the HUD's **GEMS FOUND** row lights up. It auto-equips if it is
   stronger.
4. **Mica**, the mint-haired NPC miner by the first vein, walks a short route and swings her
   pickaxe at a vein every few seconds. She demonstrates the mining loop; only the player's
   own hits award the player gems.
5. Stand on the pickaxe pad and hold **E** to buy the next level (40, 160, 360, … gems).
   Power is `pickaxe level × equipped gem power`, so every discovery speeds the loop up.
6. Find all four: **Mica** (Common, 1.25×), **Sable** (Rare, 1.6×), **Cinder** (Epic, 2.1×),
   **Halcyon** (Legendary, 3.0×).

## Sound

The mining loop is wired to Roblox-provided, client-shipped sounds for the pickaxe swing,
impact, vein break, first-discovery chime and pad purchase. They need no Creator Store asset ID
or upload quota. That is a code and server check, not a listening test; the mix still needs a
Windows Play session. The research, license checks and the CC0 Kenney candidates that still need an
`asset:write` key are in [`docs/free-assets.md`](../../docs/free-assets.md).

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
| `src/shared/SoundAssets.luau` | The one cue table: Roblox-provided paths plus volume, speed and rolloff tuning. |
| `src/shared/Sfx.luau` | Pure factory: cue lookup and Sound property assignment from an injected constructor. |
| `src/server/Main.server.luau` | Live-server entry point; requires the boot module. |
| `src/server/Boot.luau` | World, veins, prompts, pickaxe Tool, shop, player state, DataStore. A module so the cloud inspector can require the exact same startup path. |
| `src/client/Main.client.luau` | HUD, hint and discovery toasts built in code. |
| `tests/Mining.spec.luau` | Headless checks for the mining/roster functions. |
| `tests/SaveRules.spec.luau` | Headless checks for the no-overwrite save policy. |
| `tests/Persistence.spec.luau` | Fake-store integration: failed reads never write; recovery and clamping work. |
| `tests/SoundAssets.spec.luau` | Headless checks for the five cue records and contract. |
| `tests/Sfx.spec.luau` | Fake-Sound checks for positional and client-local property assignment. |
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
