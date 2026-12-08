# Gem Muses — authored view sheet (v56)

This sheet fixes the Muse presentation before a mesh or an upload exists. The cast reuses
the twelve vector portraits already authored in `Main.client.luau`; the in-world companion
is a code-built gem constellation, so v56 adds **no external model, texture or audio
dependency**.

## Hero view

The hero view is the wide gallery card at **208 × 148 px** inside the 940 × 590 modal. On
screens narrower than 760 px the modal becomes 320–420 px wide, keeps a 1:1 scale and uses
**two** 148 px-tall cards per row inside a vertical scroller; the portrait and labels shrink to
the cell width, while the type sizes stay fixed.

```
┌──────────────────────────────┐  208
│  portrait 180 × 92           │
│  ┌────────────────────────┐  │
│  │  head / hair / collar  │  │
│  │  gem crest             │  │
│  └────────────────────────┘  │
│  MICA              [MUSE]    │
│  Keeper of the First Seam    │
│  ★★☆☆☆                       │
└──────────────────────────────┘  148
```

- Portrait frame: 180 × 92, corner radius 7, 1 px gem-colour stroke.
- Name: GothamBold 12, gem colour; gold when selected.
- Title: Gotham 9, muted, truncated at the end.
- Bond track: five symbols at GothamBold 9; filled `★` in the Muse colour, empty `☆` in
  muted. A gold `MUSE` tag sits at the top-right of a selected card.
- Locked card: the portrait is replaced by a near-black veil with a central `?`; the title
  reads "Find her in the frontier" and the footer reads `LOCKED`.
- Grid: 4 columns × 3 rows, cell 208 × 148, gap 8 × 6, inside 880 × 456 on wide screens.
- Compact grid: 2 columns × 6 rows, cell `(modalWidth−32)/2 × 148`, gap 8 × 6, inside a
  `ScrollingFrame`; the close button is a fixed 44 × 44 px.

The HUD quick-select card is **64 × 86**:

```
portrait 56 × 50 at (4,4)
name     60 × 15 at (2,55)
rarity   60 × 10 at (2,69)
pips      5 × 4 at x=18+6n, y=80
```

The whole card is a transparent `TextButton`; a found card sends `SetMuse` and the server
re-validates ownership. A gold stroke marks the current Muse; a cyan stroke marks the
auto-equipped combat gem when it is not the Muse.

## Turnaround view

The twelve portraits share one construction and differ in silhouette:

| Muse | Silhouette / accessory | Palette |
| --- | --- | --- |
| Mica | short miner's bob, headlamp band | mint |
| Sable | deep hood, two locks, one lit eye | violet-black |
| Cinder | three ember spikes, scar | orange |
| Halcyon | halo, long side panels | gold |
| Lumen | calcite circlet with a lit centre | pale teal |
| Vesper | long veil with a glowing rim | fluorite |
| Amara | three amethyst blooms | magenta |
| Selene | silver wreath, still-water locks | silver |
| Petra | garnet ruin helm | garnet |
| Juno | high topknot, jade chisel mark | jade |
| Auric | sun disc and four rays | sun gold |
| Aster | faceted relic prism | prism blue |

The portrait camera is face-on at chest height; the gallery never crops below the crest.
The companion is a separate object and is never mounted on the portrait.

## Exploded structural view

```
Character (local workspace model)
├── Core                 Ball 1.05 × 1.05 × 1.05, Glass 0.18, gem colour
│   ├── MuseGlow         PointLight, brightness 0.85 + 0.08×rank, range 8 + rank
│   ├── MuseTrailTop     Attachment (0, 0.55, 0)
│   ├── MuseTrailBottom  Attachment (0, -0.55, 0)
│   ├── MuseTrail        Trail, lifetime 0.35, width 0.8 → 0
│   └── MuseCrown        rank 5 only; ParticleEmitter, rate 7, lifetime 0.8–1.6
├── Shard1..6           0.22 × 0.94 × 0.22, Neon, radius 0.82, alternating y ±
└── MuseOrbit           Model
    ├── Orbit1..8       0.16³ spheres, Neon, radius 1.65
    └── Halo1..6        0.12³ spheres, rank 3+, y 0.55, radius 1.35
```

- Every part is anchored, non-collidable, non-queryable and non-touchable; the model is
  local-only and carries `LocalOnly = true`.
- Follow target: `HumanoidRootPart.CFrame * CFrame.new(2.15, 0.55 + bob, 1.75)`, with
  `bob = sin(t × 2.4) × 0.16`; interpolation `1 - exp(-delta × 7)`; snap at 30 studs.
- Orbit rotation: 1.25 rad/s around the follow point; the core rotates 0.55 rad/s.
- No physics constraint, no network ownership, no collision. This is a presentation
  object, not a pet simulation.

## UI and input

- Gallery opens from `MuseGalleryButton` under the stats panel. On narrow/tall layouts the
  Atlas stacks and the button moves to y=494, below it; on short landscape the Atlas hides
  and the button returns to y=304.
- Wide modal scale = `min(1, (viewport−32)/940, (viewport−32)/590)` with a 0.45 floor;
  the close button is divided by that scale so it stays 44 × 44 actual pixels.
- Below 760 px, or shorter than 420 px, the modal drops the `UIScale`, uses the 2-column
  scroller and keeps 44 × 44 close and Muse-gallery selection buttons. The HUD quick-select
  button is now 300 × 44.
- On viewports shorter than 360 px the HUD Muse button sits at `height − 56` rather than at
  y=304, and the bond banner at `height − 140`, clamped to y 12–250. On viewports narrower
  than 348 px the button narrows to `width − 48` (minimum 180 px) and the banner has the
  same 180 px floor, so neither can hang off the right edge.
- All of this geometry lives in `src/shared/MuseLayout.luau`; `tests/MuseLayout.spec.luau`
  checks 240 × 320, 320 × 240, 390 × 844, 700 × 360, 760 × 240, 760 × 360, 900 × 360,
  800 × 600 and 1280 × 720.
- Touch: each gallery card is one full-card button; the HUD card is 64 × 86, so the gallery
  remains the reliable touch path.
- Rank-up banner: 320–420 × 104 at y 250; waits 5.4 s if a first-discovery card is still
  on screen.

## Data

`Muses.luau` is pure: it derives the twelve entries from `Mining.gems`, asserts one lore
entry per gem, and owns the thresholds `{0, 3, 7, 12, 20, 30}`. It has no Roblox globals
and no stat fields. `MuseData` is the packed `id|points;…` attribute for all twelve;
`MuseId` is the selected id; `MuseRank` is its current rank.

Schema 4 persists `muse` and `museBond`; the save cleaner requires discovery membership,
clamps points to 30, drops unknown ids and falls back to the strongest equipped gem for
pre-v56 saves. `Persistence.set_muse` is the only mutation helper.

## Acceptance

- [x] Twelve unique Muses, each with a title, six lines and a matching Mining gem.
- [x] Points only on a player's own break; rank thresholds monotonic; rank 5 at 30.
- [x] Selection is server-validated against discoveries; no power is tied to rank.
- [x] Old saves load and default to an owned Muse; tampered bond ids/points are discarded.
- [x] Gallery shows all twelve, locked silhouettes, bond tracks and current Muse.
- [x] Companion appears at rank 1, adds a halo at 3 and a crown at 5.
- [x] No external asset, upload or new licence was used.
- [ ] Visual layout, motion and touch feel have not been seen in Studio or on a device.

## Not proven

This machine has no Roblox Studio, viewport, mobile device or live multiplayer session. The
numbers above are authored geometry and UI measurements, not a rendered screenshot. v56 is
live as place version 64 and the server-side Open Cloud inspection passed, but the wide and
compact gallery's readability on real phones, the HUD button's exact overlap with the Atlas
on every phone aspect, the companion's readability against bright and dark biomes, and the
banner timing under real latency remain for a Studio/mobile playtest.
