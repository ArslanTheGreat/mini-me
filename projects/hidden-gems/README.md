# Hidden Gems — first playable slice

An original mining-and-collection prototype for Roblox, built from
`initiatives/hidden-gems.md`. One small map, six crystal veins, four gem character portrait
cards, Mica the miner NPC in the world, a pickaxe upgrade pad, and nine CC0 low-poly mesh cave
props. No imported UI assets, no remotes: the server owns every reward.

Published to the operator's private test experience as version 38 on 2026-12-07 (version 7 was
the first slice; versions 10–12 added save safety, discovery, persistence and HUD polish;
versions 13–34 and 36–38 add a static floor, spawn and edit-view map so the place is never an empty void,
build the map before DataStore setup, explicitly auto-load the player character, give the
player a real equipped pickaxe, add original vector portrait cards and a first-discovery
reveal, add Mica, a visible NPC who walks the seams and mines them, add Roblox-provided
client-shipped sound cues, and load five uploaded KayKit models as nine cave props). Version 18
appeared between this repo's v17 and v19 and was not produced by this repo; close Studio
without saving if it is open. Version 35 appeared between v34 and v36; this repo's next
published pass was v36. Version 36 was the first mesh pass; its inspector caught a `CFrame`
bounds bug before any prop appeared; v37 fixed it, and v38 adds the layout-key warning. The v38 published place
booted successfully in the Open Cloud Luau inspector: static map, floor, spawn, six veins,
pickaxe pad, shared modules, pickaxe Tool factory, Mica's Humanoid/root, **nine anchored,
non-collidable, textured MeshPart props covering all five uploaded asset IDs**, 19 positional
sound instances across four cue types with exact 6/6/6/1 counts and all 19 loaded, plus the
separate client-local discovery cue (20 instances and five cue types total), and 2.69–5.08 studs
of travel across inspector runs with three vein strikes all asserted ok with no Luau errors. All
nine props were also grounded at nine distinct positions with at least 5.79 studs of centre
clearance from every vein. The inspector
cannot create a Player or equip it, so a live player's swing/reveal is still a separate visual
check. The place is private; open it with the operator's account at
<https://www.roblox.com/games/10782124458>.

In the **Studio edit view** there is no player character until you press **Play**; that is
Roblox's editor behaviour, not a missing avatar. v38 puts the title, six vein models, the
pickaxe pad, mine mouth, rails, paths, rim rocks and a static preview of **Mica · Miner** into
the place file itself, so the edit view shows a real character before any script runs.
The nine CC0 mesh props are runtime-only and appear on Play. Mica is an NPC preview there; on
Play the server replaces her preview with the animated walker. The interactive prompts,
particles, HUD, portrait cards, first-discovery reveal, cave props and the player's equipped
pickaxe are added on Play/join. The player's own avatar still only appears on Play/join; the
delayed `LoadCharacter` fallback in the server is a safety net, not a way to make an edit-view
avatar.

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
Windows Play session. The licence/provenance research and the integrated CC0 KayKit prop pass
are in [`docs/free-assets.md`](../../docs/free-assets.md); the source models and licence are in
[`assets/kaykit/resource-bits/`](assets/kaykit/resource-bits/).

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
| `src/shared/PropAssets.luau` | The five uploaded KayKit model IDs and their target sizes. |
| `src/shared/SoundAssets.luau` | The one cue table: Roblox-provided paths plus volume, speed and rolloff tuning. |
| `src/shared/Sfx.luau` | Pure factory: cue lookup and Sound property assignment from an injected constructor. |
| `src/server/Main.server.luau` | Live-server entry point; requires the boot module. |
| `src/server/Boot.luau` | World, veins, prompts, pickaxe Tool, shop, player state, DataStore. A module so the cloud inspector can require the exact same startup path. |
| `src/client/Main.client.luau` | HUD, hint and discovery toasts built in code. |
| `tests/Mining.spec.luau` | Headless checks for the mining/roster functions. |
| `tests/SaveRules.spec.luau` | Headless checks for the no-overwrite save policy. |
| `tests/Persistence.spec.luau` | Fake-store integration: failed reads never write; recovery and clamping work. |
| `tests/PropAssets.spec.luau` | Headless checks for the five model IDs, unique keys and playable target sizes. |
| `tests/SoundAssets.spec.luau` | Headless checks for the five cue records and contract. |
| `tests/Sfx.spec.luau` | Fake-Sound checks for positional and client-local property assignment. |
| `assets/kaykit/resource-bits/` | CC0 source GLBs, glTF/bin originals, shared texture and licence. |
| `default.project.json` | Rojo map: shared, server and client scripts, plus the static `FallbackFloor`/`FallbackSpawn` in Workspace. |

There are no RemoteEvents or RemoteFunctions. ProximityPrompts are server-side and pass only
the player; the server checks distance, deposit state and a per-player cooldown before paying.

## Check it

From the repository root (the toolchain lives in `.tools/`):

```bash
.tools/rojo build projects/hidden-gems/default.project.json -o "projects/hidden-gems/build/Hidden Gems.rbxlx"
.tools/luau-analyze --mode=strict projects/hidden-gems/src/shared projects/hidden-gems/tests
(cd projects/hidden-gems && ../../.tools/luau tests/Mining.spec.luau && ../../.tools/luau tests/SaveRules.spec.luau && ../../.tools/luau tests/Persistence.spec.luau && ../../.tools/luau tests/SoundAssets.spec.luau && ../../.tools/luau tests/Sfx.spec.luau && ../../.tools/luau tests/PropAssets.spec.luau)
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
to stand, not that the full map or HUD started. The nine mesh props are proven to load and have
textured MeshParts on the server; no one has seen their framing in a viewport yet.
