# Gem Muses (v56)

Version 56 adds the relationship layer to the twelve living gems. The cards already gave
each gem a face, a colour and a playable stat line; the Muses turn those same characters
into companions with a name, a point of view and a bond that remembers time spent in the
frontier. The loop is intentionally simple: **choose a Muse, break veins together, watch
the bond rank and the spirit companion change, fill the album.**

No new currency, no random affection, no purchasable affection and no hidden stat bonus.
Mining power still belongs to the existing pickaxe, gem and card systems. See
[`src/shared/Muses.luau`](../projects/hidden-gems/src/shared/Muses.luau),
[`MuseSummon.luau`](../projects/hidden-gems/src/server/MuseSummon.luau) and the
authored primitive sheet [`assets/specs/muses.md`](../projects/hidden-gems/assets/specs/muses.md).

## Why this road, not the last one

The previous passes went through the same Roblox creator docs and the same GitHub tooling
list. This pass deliberately looked at a different body of evidence:

- **Companion bonding:** Project Horseshoe's companion report separates shared experience,
  vulnerability, player-directed choices and investment from repetitive dialogue and
  superficial writing. The Muse is selected by the player, ranks through shared mining and
  speaks one authored line per rank — no generic bark pool.
- **Character attachment:** CHI PLAY's seven attachment forms include competence,
  role-model admiration and concern for wellbeing. Each Muse has a role and a voice (the
  surveyor, the lantern, the ember dancer) rather than being a recoloured portrait.
- **Retention without appointment pressure:** Roblox's retention and onboarding guidance
  supports short/mid/long goals; Animal Crossing research links NPCs to retention but not
  as the only driver. A daily check-in was rejected because it adds absence guilt. Bonding
  rides the vein loop the player already chose.
- **Collection psychology:** GameRefinery and the Roblox collection notes recommend a
  visible index, greyed silhouettes and a finite completion path. The gallery shows all
  twelve, with a dimmed portrait silhouette under a `?` veil for an undiscovered Muse, a
  visible `points/next` counter, and a five-rank track capped at 30 breaks per Muse.
- **Server-owned companion pattern:** the MIT-licensed Pet-System and the gachapet/companion
  repos separate inventory ownership and selection from the visible follower. Hidden Gems
  keeps selection and bond points server-owned and makes the companion a local presentation
  layer, like the existing party trail.
- **New asset library:** Kenney's 430-piece UI Pack is CC0 and is recorded as a future
  interface source. Quaternius was checked and its newer QAL terms mean each character pack
  must be checked individually. v56 uses the existing vector portrait language and
  code-authored primitives, so it ships without an upload or a new licence dependency.

The comparison and scores are in the Build Brain: [`brain/STATE.md`](../brain/STATE.md).
The alternatives considered were a daily ritual, a walkable museum wing, a photo studio,
trading, voice lines and more elaborate vignettes. Each is a row in
[`brain/candidates.json`](../brain/candidates.json) with its reason.

## The bond

| Rank | Points | Name | What changes |
| --- | ---: | --- | --- |
| 0 | 0 | New Bond | The Muse is discovered; her card is selectable. |
| 1 | 3 | Kindred | The spirit companion appears; first spoken line. |
| 2 | 7 | Confidante | Second line; the gallery track advances. |
| 3 | 12 | Luminary | The companion gains a tilted halo. |
| 4 | 20 | Soulbound | Fourth line; the bond banner is warmer. |
| 5 | 30 | Eternal | A particle crown; the album marks her complete. |

One point is earned when the player lands the **breaking hit** on a vein while that Muse
is selected. The point is server-awarded, once per break, only to the player who broke it.
Mica's demonstration swings and other players' contributions cannot farm a bond. The
ceiling is 30 points per Muse; a corrupt save is clamped and a rank cannot be bought.

The player can switch Muses at any time from the four HUD portraits or the gallery. The
selection is independent of the combat loadout: changing Muse never weakens the pickaxe,
the equipped gem or the party. The first discovery defaults the Muse to that gem, and a
pre-v56 save defaults to its strongest owned gem.

### Taste boundary

The cast is the existing set of adult-coded fantasy gem characters: a keeper, a surveyor,
a lantern, a dancer, a scholar, not objectified "rewards". The writing is friendship and
camaraderie, not romance or possession. No outfit, pose or line is sexualized; the bond
is not purchasable; there is no "affection meter" that can be bought, traded or lost. The
portraits and the spirit are stylized fantasy art, and the spirit is a gem constellation
rather than a second humanoid rig.

## Player-facing flow

1. **Discover** a gem. Her portrait card opens and she becomes the default Muse.
2. **Select** her from the HUD row or the full gallery. The card gets a gold Muse outline
   and the HUD says `MUSE · MICA  ★··`.
3. **Mine**. Every shattered vein adds one bond point. The HUD pips fill; at rank 1 the
   local spirit appears behind the character with six shards and an orbit.
4. **Rank up.** A compact banner shows the portrait, rank name and authored line. It waits
   for a first-discovery card to clear, so the two moments do not stack.
5. **Fill the album.** The gallery shows twelve cards, locked silhouettes, titles and
   five-symbol tracks. Rank 3 adds a halo; rank 5 adds a crown.
6. **Retest.** The companion and gallery are presentation only; the server attributes
   (`MuseId`, `MuseName`, `MuseRank`, `MuseData`) are the only source of truth.

## Persistence

Schema **4** adds:

```lua
muse = "mica"          -- chosen id, nil until the first discovery
museBond = { mica = 7 } -- id -> points, 0..30
```

The save cleaner only keeps a Muse id that is also in `discovered` and in the authored
Mining roster. Bond entries are filtered the same way and clamped to `Muses.max_points()`.
A schema-3 save loads with every gem, card and field note intact; if it has no Muse, the
strongest equipped gem becomes the first Muse. `Persistence.set_muse` is the only mutation
helper and marks the state dirty.

The client receives one packed `MuseData` string with all twelve ids (including zeroes), so
the gallery never needs a second lookup or a half-updated table. The server sets a
`MuseEvent` attribute only when a rank actually changes; loading the album does not replay
the celebration.

## Multiplayer and performance

- The bond is personal and server-owned. A second player sees their own HUD and their own
  companion; nobody can spend another player's bond.
- The spirit is local, anchored and non-collidable. It has no physics constraint, no
  network ownership and no collision query; it is roughly 15 small parts plus an orbit and
  an optional halo/crown. It cannot affect mining or movement.
- The gallery is a single modal with 12 cards and a `UIGridLayout`. On wide screens it is
  4 columns × 3 rows; below 760 px, or shorter than 420 px, it reflows to 2 columns inside
  a `ScrollingFrame` and drops the uniform modal scale, so cards and the 44 × 44 close
  button stay readable. It is rebuilt when it opens, when the viewport changes while open,
  or when a replicated Muse or album attribute changes. The geometry is a pure module
  (`MuseLayout.luau`) with a nine-viewport spec, including 760 × 240, 700 × 360, 320 × 240
  and 240 × 320 cases. The stats panel is 268 px tall, so on viewports shorter than 360 px
  the Muse button moves to `height − 56` instead of disappearing below the panel, and the
  bond banner is clamped into the top of the screen.
- The companion follows at a fixed offset and snaps if the character teleports more than
  30 studs, so a respawn or travel does not leave it behind.

## Research and verification

The Build Brain records 16 research rows, three decisions and two metric rows for this slice.
Run:

```sh
python3 scripts/brain.py check
python3 scripts/brain.py next --limit 3
python3 scripts/brain.py status
```

Verification for v56:

- `tests/Muses.spec.luau`: 12 authored Muses, rank thresholds, clamping, encoding and
  tamper rejection.
- `tests/Persistence.spec.luau`: schema 4, Muse/bond filtering, old-save fallback and
  `set_muse`.
- `tests/test_hidden_gems_v56.py`: source contract for the gallery, companion, server
  selection and brain.
- Selene: its Roblox std cannot load on this host (one metadata error), so it is not counted as a clean lint pass; the raw run still reports 0 parse errors and the same 15 pre-existing warnings.
- Strict Luau analysis on `src/shared` and `tests`: 0 errors.
- The full Python suite, `maintain.py --check`, and a fresh Rojo build.

**Not proven:** No Roblox Studio viewport of the Muse gallery, mobile device or live
multiplayer session is available here. Historical: v56 was place version 64 and the
server-side Open Cloud inspection passed, but the portrait layout, wide and compact gallery geometry, touch targets, companion
silhouette in motion, rank-up banner overlap and 12-Muse gallery readability are verified
from source and authored measurements only.
