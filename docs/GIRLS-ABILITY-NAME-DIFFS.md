# Girls ability name differences: repo Roster vs live mining table

Added 2026-12-17 by Buffy (repo-side comparison). Repo/doc side only: no game code, no Studio
work, no live place edit. Facts below come only from
`projects/hidden-gems-beta/src/shared/Roster.luau` and `docs/GIRLS-LIVE-READ-RAW.md` (read-only
Studio scan of LIVE BETA place `102583151469622`, version 755, read 16 Dec 2026).

## Fact

Four of the 43 girls in repo `Roster.luau` have a different first ability name in the live-only
`GemkinMining` table (`ReplicatedStorage.Shared.GemkinMining`, raw read section 1.3) than the
single ability line in repo `Roster.luau`. The live `Roster` module (raw read section 1.1) has
the same 43 rows and the same ability text as repo `Roster.luau`, so the difference is between
`Roster.luau` and the live `GemkinMining` table. Repo `Roster.luau` has one ability per girl and
no second ability field. Live `GemkinMining` has two abilities per girl. The raw read gives the
live ability name plus detail fields (type, quality, bonus percent, effect, offline flag); it
does not give a separate sentence description for the live ability.

## The four girls

| id | name | family | repo first ability | repo description text | live mining-table first ability | live description / detail | live second ability | live second detail |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `pippa` | Pippa Posy | Radiant | Brave Stand | fights give more bond. | Spark Chorus | No separate sentence description in read; raw effect "crew progress on paired cuts" (conditional, q16, +35%, offline=true) | Good Cheer | passive, q16, +18%, crew progress, offline=true |
| `anwe` | Anwe Hatch | Verdant | Bark Skin | thorns do not bite. | Bark Wrap | No separate sentence description in read; raw effect "full efficiency time in tangled roots" (conditional, q10, +10%, offline=true) | Green Rest | passive, q19, +8%, full efficiency time, offline=true |
| `lyn` | Lyn Sallow | Umbra | Low Guard | takes a bump. | Low Cradle | No separate sentence description in read; raw effect "intact yield from low seams" (conditional, q11, +18%, offline=true) | Violet Pad | passive, q10, +9%, intact yield, offline=true |
| `letty` | Letty Brim | Ember | Hearth Guard | stands near the fire. | Hearth Bloom | No separate sentence description in read; raw effect "dust conversion yield near heat" (conditional, q17, +36%, offline=true) | Kiln Sweep | passive, q20, +20%, dust conversion yield, offline=true |

Second ability: live `GemkinMining` gives the second ability shown above for each girl; repo
`Roster.luau` has no second ability for any girl, so there is no repo second ability to compare.

## Sources

| girl | repo Roster row (Roster.luau) | live Roster row (raw read section 1.1) | live GemkinMining row (raw read section 1.3) |
| --- | --- | --- | --- |
| `pippa` | line 90: `Brave Stand: fights give more bond.` | line 33 (row 14), same text | line 97: `Spark Chorus` / `Good Cheer` |
| `anwe` | line 99: `Bark Skin: thorns do not bite.` | line 42 (row 23), same text | line 106: `Bark Wrap` / `Green Rest` |
| `lyn` | line 116: `Low Guard: takes a bump.` | line 57 (row 38), same text | line 121: `Low Cradle` / `Violet Pad` |
| `letty` | line 118: `Hearth Guard: stands near the fire.` | line 59 (row 40), same text | line 123: `Hearth Bloom` / `Kiln Sweep` |

The table `docs/GIRLS-MINING-TABLE.md` lists the same four differences (rows 14, 23, 38, 40).

## Options (this is an owner call; none is chosen here)

1. **Rename repo to live.** Edit the ability strings in
   `projects/hidden-gems-beta/src/shared/Roster.luau` (lines 90, 99, 116, 118) to the live
   names. Prose docs that quote the old repo names (`docs/GEMKINS.md`,
   `docs/GIRLS-MINING-TABLE.md`, `docs/GIRLS-LIVE-AUDIT.md`, `docs/LIVE-MINING-WIRING-PLAN.md`)
   would need the same names if they are to stay current. `docs/GIRLS-LIVE-READ-RAW.md` is the
   raw read record and stays as read. The live mining table gives no Roster-style sentence for
   the new names, so a sentence would have to be chosen. No code or test in the repo currently
   contains the old names outside `Roster.luau` and those docs.
2. **Rename live to repo.** Edit the four first ability names in the live place's
   `GemkinMining` module (raw read lines 97, 106, 121, 123) to Brave Stand, Bark Skin, Low
   Guard and Hearth Guard. This touches the live place, not the repo: it needs Studio under the
   save lock, then save, and it leaves repo files unchanged. `GemkinMining` is live-only and is
   not a repo file.
3. **Keep both as different tables.** Make no name change. Repo `Roster.luau` keeps its one
   ability line per girl; live `GemkinMining` keeps its two mining abilities per girl. This
   file records the split. Any future code that joins the two tables must pick one source for
   ability names and text.

No option is picked here. The owner decides which name is canonical.

## Update - 2026-12-17 (repo-side fix keeps both names)

Repo `Roster.luau` now carries the live 50-girl mining table as each row's `.mining` field. For
`pippa`, `anwe`, `lyn` and `letty` both first-ability names stay readable: the Roster `ability`
sentence keeps the repo name (Brave Stand, Bark Skin, Low Guard, Hearth Guard) and
`girl.mining.abilities[1].name` keeps the live mining-table name (Spark Chorus, Bark Wrap,
Low Cradle, Hearth Bloom). The canonical-name question is still the owner's call.
