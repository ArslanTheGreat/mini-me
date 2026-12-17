# Girls live audit (BETA place, version 755)

Added 2026-12-17 by Buffy (repo-side note for the next model).

## Source

- Audit target: the LIVE BETA place, universe `10783977372`, place `102583151469622`, place version 755, 239 scripts.
- Method: read-only scan in Roblox Studio on the owner's laptop. No save, no publish, no edits to the place.
- Raw audit file: `docs/GIRLS-LIVE-READ-RAW.md`, the raw scan with a two-line header. The owner's local file `girls-live-read.md` was checked 2026-12-17: after line endings and the two-line header, it matches the repo copy exactly.
- Repo side read for comparison: `projects/hidden-gems-beta/src/shared/Roster.luau` (43 girls).
- The findings below are copied from the audit report. They were not re-run against the live place from this repo.

## Findings

### Girl count and live-only girls

- Live has 50 girls in a live-only script `GemkinMining`. Each girl has 2 abilities, 100 abilities in total.
- Repo `Roster.luau` has 43 girls.
- 7 extra live-only girls are not in `Roster.luau`: `roselle`, `isolde`, `nellmoon`, `sakura`, `oren`, `vireo`, `halo`. Each has 2 abilities.
- 4 girls have a different first ability name in the live mining table than in `Roster.luau`: `pippa`, `anwe`, `lyn`, `letty`.
  - Repo first ability names (checked in `Roster.luau`): pippa = "Brave Stand", anwe = "Bark Skin", lyn = "Low Guard", letty = "Hearth Guard".
  - The live first ability names for these 4 girls: UNKNOWN (not in the repo; in the laptop raw file).

### Live-only active scripts

Live-only active scripts that are not in the repo:

| script | in repo? |
| --- | --- |
| `GemkinMining` | no |
| `GemkinMine` | no |
| `GemkinPools` | no |
| `GemkinGuidebook` | no |
| `GemGrowth` | no |
| `OreRevamp` | no |
| `Guide` | no |
| `Party` | no |
| `GemkinPanel` | no |
| `GuidePanel` | no |

- Also 62 live-only active scripts in total.
- 33 retired scripts in `ServerStorage.HG_Retired`.
- Repo references to some of these names exist in `projects/hidden-gems-beta/src/shared/Config.luau` (comments) and `SAVE-LOCK.md` (GemkinPools), but no script with those names is in the repo at the time of the audit.
- Since the audit, `GemkinPools`, `GemkinGuidebook`, `GemkinPanel` and `GuidePanel` are in repo `projects/hidden-gems-beta/src` (commits `45d6f17a` and `b47da5f1`). The other 6 named here (`GemkinMining`, `GemkinMine`, `GemGrowth`, `OreRevamp`, `Guide`, `Party`) are still live-only.

### Live wiring bug

- Live `Roster` has no `.mining` field.
- The live `GemkinMine` runner reads girls from the mining table through that missing field, so it sees zero girls and returns zero or an empty result.
- This is a real wiring bug in the live place.
- The fix is not done and not designed here. UNKNOWN: which side (repo or Studio) owns the fix and what the correct field or table shape should be.

### Boofy attribution

- The whole live place has one mention of Boofy: a comment in `PlayerMoves`, line 709.
- Authorship of the live abilities cannot be confirmed from the live place.
- UNKNOWN: who wrote the 100 abilities and the live-only girl rows.

### Rows that match the repo

- 43 Roster rows match the repo exactly.
- 22 art ids match the repo exactly.
- Ultimates match the repo exactly.
- Gear values match the repo exactly.

### Repo features not present in the live place

- `GirlGear` persistence (repo has it, live does not).
- `UltimateBar` 3 s hold (repo has it, live does not).
- `UltimateCinema` playToken (repo has it, live does not).
- `DeepWell` cooldown and refund (repo has it, live does not).

### Hollow Lanterns map girls

- `GemkinPools` has 3 Hollow Lanterns map girls: `tamwick`, `nessagill`, `orieltallow`.
- None of these 3 names appear in `projects/hidden-gems-beta/src`.

## Still unknown

| item | status | what is needed |
| --- | --- | --- |
| Boofy authorship of the live abilities and live-only rows | unknown from the live place (one mention only, a `PlayerMoves` line 709 comment) | Ask Boofy / the owner, or find the original authoring source |
| Live wiring bug: live `Roster` has no `.mining` field, so `GemkinMine` sees zero girls | confirmed bug; repo fix landed 2026-12-17 (TEST ONLY) | Studio read-back and one Play check on the live place |
| Laptop raw file `girls-live-read.md` | resolved 2026-12-17: in repo as `docs/GIRLS-LIVE-READ-RAW.md`; the local copy matches after its two-line header | nothing |
| Live first ability names for pippa, anwe, lyn, letty | resolved 2026-12-17 from the raw file section 1.3: Spark Chorus, Bark Wrap, Low Cradle, Hearth Bloom | nothing |
| The 62 live-only active scripts and 33 retired `HG_Retired` scripts (only 10 active names listed above) | names of the other live-only scripts unknown | Read the full list from the laptop raw file |
| Whether the 7 live-only girls and the 4 ability-name differences should move into repo `Roster.luau` | not decided | Owner decision; no code changed here |
| Whether the 4 repo features missing live (`GirlGear`, `UltimateBar` hold, `UltimateCinema` playToken, `DeepWell` cooldown/refund) should be ported to the live place | not decided | Build/Studio side; no code changed here |
| Live state of the Hollow Lanterns map girls beyond the 3 ids in `GemkinPools` | raw file gives the 3 rows: `tamwick` (LanternGrotto, floors 1/2, tier 2, share 0.18), `nessagill` (ColonnadeHall, floor 2, tier 2, share 0.18), `orieltallow` (Shrine, floor 2, tier 3, share 0.18); live state beyond that is unknown | live scan if the HollowLanterns map runs |

## Not changed by this note

- No game code, config, Studio save or publish.
- No existing doc was edited. This is one new file only.

## Update - 2026-12-17 (repo-side)

Source: owner planning file `GEMKIN-ROSTER-DUMP-2026-12-16.txt`. Header says the dump is from the live BETA place Edit window (50-girl table at `ServerStorage.HG_TempCheck.Roster`) and notes it matches saved v689. It is still not in the repo and was not re-read from v757.

Resolved unknowns:

- Live first-ability names for the 4 different rows: `pippa` Spark Chorus (conditional, quality 16, +35% crew progress on paired cuts, offline yes); `anwe` Bark Wrap (conditional, 10, +10% full efficiency time in tangled roots, offline yes); `lyn` Low Cradle (conditional, 11, +18% intact yield from low seams, offline yes); `letty` Hearth Bloom (conditional, 17, +36% dust conversion yield near heat, offline yes). Repo `Roster.luau` keeps Brave Stand, Bark Skin, Low Guard, Hearth Guard.
- The 7 live-only girls have full live rows (family, band_rarity, rank, tier, mining_rarity, mineral, mining_role, four stats, two abilities, personality, colours): `roselle` Roselle, Ember, Polished / 1 / Uncommon, Quartz, prospecting, 66 total, Bead Light + Rosehip Charm; `isolde` Isolde, Umbra, Lustrous / 2 / Rare, Obsidian, excavation, 168, Obsidian Edge + Ember Grip; `nellmoon` Nell, Tide, Lustrous / 1 / Rare, Moonstone, surveying, 79, Crescent Lantern + Moon Sheen; `sakura` Sakura, Verdant, Lustrous / 1 / Epic, Rhodonite, preservation, 97, Petal Press + Curator Wrap; `oren` Oren, Radiant, Radiant / 2 / Legendary, Amber, prospecting, 214, Resin Cast + Deep Pocket; `vireo` Vireo, Verdant, Prism / 2 / Mythical, Serpentine, endurance, 259, Serpent Scale + Gold Vein; `halo` Halo, Radiant, Prism / 3 / Diamond, Diamond, precision, 638, Diamond Set + White Measure.
- All 7 `notyet` girls have zone `notyet`, zone name `not placed yet`, no card art id and no pool rows in the dump.
- The 50-girl table carries the mining fields for all 50 rows (the 43 live girls plus the 7 `notyet` girls). Live `ReplicatedStorage.Roster` still has 43 girls with no `.mining` field, and live `GemkinPools` requires that Roster, so its rows resolve to 0 girls at runtime (same wiring bug, confirmed in the dump header).
- Current gemkin and mechanics summary (repo source + live facts): `docs/GEMKINS.md`; written origins table: `docs/GEMKIN-ORIGINS.md`.

Still unknown: live state after v689/v755; whether the live-only rows and 4 ability names move into repo `Roster.luau`; who owns the live `.mining` fix; full list of the 62 live-only active scripts (only 10 are named); live state of the Hollow Lanterns map girls beyond the 3 ids; authorship of the live abilities.

## Update - 2026-12-17 (repo-side fix landed, TEST ONLY)

The owner said go on the live mining wiring fix. Repo `projects/hidden-gems-beta/src/shared/Roster.luau`
now holds the 50 live mining rows (43 Roster ids plus the 7 `notyet` girls) and attaches
`girl.mining` to every row: `tier`, `rarity`, `mineral`, `role`, `Power`, `Speed`, `Luck`,
`Endurance`, `total`, `personality`, and 2 `abilities` each (100 total). `Roster.all` is 50 rows;
`Roster.placed()` stays the 43 world girls and `Roster.unplaced()` holds the 7 notyet girls.
`pippa`, `anwe`, `lyn` and `letty` keep both first-ability names (the repo Roster sentence and
the live mining-table name), so the canonical name call stays open. `scripts/test/test_live_mining_wiring.py`
fails on the old Roster (0 girls with `.mining`) and passes on the fix. No live place edit, save,
publish or Studio Play happened here; live Studio read-back and one Play check are still needed.

## Raw file check - 2026-12-17

The owner placed the local raw file `girls-live-read.md` in the workspace root. Checked against
`docs/GIRLS-LIVE-READ-RAW.md`: identical after CRLF/LF normalisation except the two-line
"Raw read-only Studio scan output..." header in the repo copy. Every number in the audit
summary, `docs/GIRLS-MINING-TABLE.md` and `docs/GIRLS-ABILITY-NAME-DIFFS.md` matches the raw
file, and the raw file adds no girl or ability beyond the 50 girls and 100 abilities already
recorded. The workspace copy is left in place and is not tracked by git.

