# Card audit pass 63 - roster integrity, totals, starter/data sync and art fallback (TEST ONLY)

Pass 63 follows card audit pass 62 (`d5958bc72`) and keeps earlier passes intact. Pass 63 started on `d5958bc72`; fix/tests commit `4b2375b14`; fresh origin/main `8dce1e2d6` (pickaxe feel pass 100 and pass 59 first-find fix) was merged keeping both sides in `0e6798763`, then fresh origin/main `e81b33ed3` (map audit pass 58) was merged keeping both sides in `c953bb9f1`; final count mirror `10209` (origin `10189` + 20 pass 63 tests). This pass checks the roster itself instead of the UI. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Findings and fixes

1. **Roster integrity and art paths (rounds 01-05).** All 43 rows have unique ids, a name, a family, a rank and now one `g.artPath = Roster.artPathFor(g.id)` field derived from `Roster.ART_DIR = "assets/card-art"` and `assets/card-art/<id>.jpg`; all 43 ids are lowercase, unique and safe. CardArt path: assets/card-art/<id>.jpg matches the CardArt helper. The 43 canonical local art files do not exist in the repo; the list below is the exact missing set. Fault is in the art files, so they are reported here only; do not edit art.

### Missing art files (43)
- `assets/card-art/sable.jpg`
- `assets/card-art/orla.jpg`
- `assets/card-art/ines.jpg`
- `assets/card-art/brannoc.jpg`
- `assets/card-art/ysolde.jpg`
- `assets/card-art/corin.jpg`
- `assets/card-art/wrenna.jpg`
- `assets/card-art/cass.jpg`
- `assets/card-art/nell.jpg`
- `assets/card-art/ode.jpg`
- `assets/card-art/tamsin.jpg`
- `assets/card-art/rook.jpg`
- `assets/card-art/mira.jpg`
- `assets/card-art/pippa.jpg`
- `assets/card-art/bess.jpg`
- `assets/card-art/ivo.jpg`
- `assets/card-art/lune.jpg`
- `assets/card-art/sera.jpg`
- `assets/card-art/odile.jpg`
- `assets/card-art/fen.jpg`
- `assets/card-art/greta.jpg`
- `assets/card-art/pip.jpg`
- `assets/card-art/anwe.jpg`
- `assets/card-art/dora.jpg`
- `assets/card-art/tove.jpg`
- `assets/card-art/mica.jpg`
- `assets/card-art/tavi.jpg`
- `assets/card-art/hild.jpg`
- `assets/card-art/mara.jpg`
- `assets/card-art/nan.jpg`
- `assets/card-art/tobit.jpg`
- `assets/card-art/elska.jpg`
- `assets/card-art/wren.jpg`
- `assets/card-art/kit.jpg`
- `assets/card-art/sook.jpg`
- `assets/card-art/bree.jpg`
- `assets/card-art/coby.jpg`
- `assets/card-art/lyn.jpg`
- `assets/card-art/peg.jpg`
- `assets/card-art/letty.jpg`
- `assets/card-art/ria.jpg`
- `assets/card-art/june.jpg`
- `assets/card-art/ede.jpg`

2. **Totals add up (rounds 06-08).** Already correct on the base: Ranks: Prism 2, Radiant 4, Lustrous 7, Polished 12, Rough 18 (sum 43). Families: Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7 (sum 43). Both rank and family totals sum to 43. No source change was needed for target 2; the new audit report records the checks.

3. **Starter and data sync (rounds 09-15).** Ids: 43 rows, 43 unique ids, 0 duplicate ids, 0 missing required fields. Starter: mica is met and owned on a fresh save: `GirlCards.luau` has `local STARTER = "mica"`, `blank()` sets `met = { [STARTER] = true }` and `party = { STARTER }`, and `saved()` forces `met[STARTER] = true`; `Roster.STARTER = "mica"` and `g.starter` now mirror that starter id in the roster. COLOURS 43/43, CardArt.ART 43/43, TreeRoute 6/6, CardArtIds 22/22 subset. Outside-lane girl data mismatches are reported here only and not edited:

### GemkinMining ids missing from Roster (7)
- halo
- isolde
- nellmoon
- oren
- roselle
- sakura
- vireo

### GemkinPools map girls missing from Roster (3)
- nessagill
- orieltallow
- tamwick

### Roster girls missing from GemkinPools open rows (8)
- brannoc
- corin
- ines
- odile
- orla
- rook
- sable
- tamsin

4. **Missing or failed art fallback (rounds 16-20).** `CardArt.hasPicture` now refuses a missing or invalid art path before any image is made. `CardArt.watchPicture` marks `LoadState` pending, uses `pcall` with `ContentProvider:PreloadAsync` and hides a failed picture via `CardArt.hideBrokenPicture` (`Visible = false`, `ImageTransparency = 1`, `LoadState = fallback`), with no error raised. Both card and hero pictures call `watchPicture` after parenting, while the drawn portrait under them is always built first, so a bad picture leaves her drawn face and the full title shown with no blank card. Title fit keeps `CardArt.NAME_FALLBACK = 12` and `heroName.Text = displayName`.

## Outside-lane notes (reported only, not edited)

- **Missing art files:** all 43 paths listed above are absent from `projects/hidden-gems-beta/assets/card-art/`; no art file or README was edited or created.
- **Girl data mismatches:** GemkinMining and GemkinPools mismatches listed above are outside the allowed card file lane and reported only.
- **Save.hydrate non-table cards:** Save.luau is outside the allowed card lane and not edited; a non-table `cards` value is rejected before `GirlCards.saved` can migrate it.
- **HG_TalkOpen no writer:** GirlCompanions reads `HG_TalkOpen`, and no writer exists in the repo. Not written by this pass.
- **HUD toast 16 vs server 14:** read-only HUD find toast is 16 studs while server meet radius is 14; recommendation unchanged: keep server 14 and align HUD to 14.

## Call coverage and owner notes

- Changed BETA/map pairs are byte-identical with `cmp`: `Roster.luau` and `CardArt.luau`. `GirlCardsClient.luau`, `GirlCompanions.luau`, `GirlCards.luau`, `FindTruth.luau`, `FindGround.luau` and `CardArtIds.luau` were not edited by pass 63. Card style rules untouched: no tween, no gold, no purple, no rainbow, no glow, no halo, BuilderSans only, stone 186,176,158, ink 23,19,16, one `TextScaled=true`, companion hides with B.
- `Save.luau`, any HUD file, `TalkBox.luau`, `NpcTalk.luau`, Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement, mine, `GemkinMining.luau`, `GemkinPools.luau` and card art files untouched by this pass. `SAVE-LOCK.md` untouched.
- **Owner Studio Play check owed:** one real Android phone / TahaLaptop Studio Play check of the pass 63 checklist plus earlier pass checklists; pass 59 first-find 25 Shards + 3 Glimmer once and repeat zero still needs owner confirmation.

## Checks

- Clean base `d5958bc72`: 20 pass 63 tests failed first `Ran 20 tests FAILED (failures=19, errors=1)` (`captures/card-audit-pass63/fail-first.log`).
- Focused pass 63 after fix: `Ran 20 tests OK` (`captures/card-audit-pass63/focused.log`).
- Card suite: `Ran 1398 tests OK (skipped=34)` (`captures/card-audit-pass63/card-suite.log`).
- Real proof: `captures/card-audit-pass63/real-proof.log`.
- Fresh `origin/main` fetch before push: `origin/main` advanced to `8dce1e2d6` (pickaxe feel pass 100 and pass 59 first-find fix) merged keeping both sides in `0e6798763`, then `8dce1e2d6..e81b33ed3` (map audit pass 58) merged keeping both sides in `c953bb9f1`; both sides kept.
- Merged tree after `0e6798763` and again after `c953bb9f1`: focused pass 63 `Ran 20 tests OK`, card suite `Ran 1398 tests OK (skipped=34)` (`captures/card-audit-pass63/focused-merged.log`, `captures/card-audit-pass63/card-suite-merged.log`).
- Count mirror: final `10209` Python tests (origin `10189` + 20 pass 63 tests); README and progress mirror updated; `test_count_mirror.py` passes.
- `python3 scripts/proof_ledger.py --check`: clean after 20 TEST ONLY rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`: Central-time `FROM: BUCK` heading names the open claim.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Owner Studio Play checks on the Android phone (one real check is enough)

1. Open the collection and a detail card: every girl still shows a full title and her drawn fallback portrait, and a card whose picture cannot load shows no blank window and no error.
2. Confirm Mica Vale is met and in the party on a fresh save; every rank and family filter still sums to the 43-girl roster.
3. Confirm pass 59 first-find 25 Shards + 3 Glimmer once and repeat zero, and earlier pass Play checks remain owed.
