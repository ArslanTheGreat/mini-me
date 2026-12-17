# Girls live audit (BETA place, version 755)

Added 2026-12-17 by Buffy (repo-side note for the next model).

## Source

- Audit target: the LIVE BETA place, universe `10783977372`, place `102583151469622`, place version 755, 239 scripts.
- Method: read-only scan in Roblox Studio on the owner's laptop. No save, no publish, no edits to the place.
- Raw audit file: `girls-live-read.md` on the owner's laptop workspace. This file is NOT in the repo.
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
- Repo references to some of these names exist in `projects/hidden-gems-beta/src/shared/Config.luau` (comments) and `SAVE-LOCK.md` (GemkinPools), but no script with those names is in the repo.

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
| Live wiring bug: live `Roster` has no `.mining` field, so `GemkinMine` sees zero girls | confirmed bug, no fix yet | Decide the field/table shape and which files own the fix; then a repo fix and Studio proof |
| Laptop raw file `girls-live-read.md` | not in repo | Copy it into the repo from the owner's laptop |
| Live first ability names for pippa, anwe, lyn, letty | unknown (only "different" is recorded) | Read them from the laptop raw file or a live scan |
| The 62 live-only active scripts and 33 retired `HG_Retired` scripts (only 10 active names listed above) | names of the other live-only scripts unknown | Read the full list from the laptop raw file |
| Whether the 7 live-only girls and the 4 ability-name differences should move into repo `Roster.luau` | not decided | Owner decision; no code changed here |
| Whether the 4 repo features missing live (`GirlGear`, `UltimateBar` hold, `UltimateCinema` playToken, `DeepWell` cooldown/refund) should be ported to the live place | not decided | Build/Studio side; no code changed here |
| Live state of the Hollow Lanterns map girls beyond the 3 ids in `GemkinPools` | unknown | Read from the laptop raw file or a live scan |

## Not changed by this note

- No game code, config, Studio save or publish.
- No existing doc was edited. This is one new file only.
