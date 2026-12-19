# Card audit pass 64 (TEST ONLY)

Pass 64 follows card audit pass 63 (`881f2fde3`) and keeps earlier passes intact. Pass 64 started on `881f2fde3`; fix/tests commit `932362bc8`; fresh origin/main `4fbf2c237` (pickaxe feel pass 101) merged keeping both sides in `609eccdfa`; final count mirror `10254` (origin `10229` + 25 pass 64 tests). TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. It takes the two pass 63 findings seriously: all 43 art files are missing, and eight girls have no open pool rows.

## Target 1 - no-art page, 43 cards and party edge

- All 43 `assets/card-art/<id>.jpg` files are missing in the repo. The page still works with no error, no blank card and a full title every time, for every girl one by one, not a sample.
- Players can open page `openPage`: it shows the page and calls `drawPageNow`; `drawPageNow` walks the canonical `Roster.all` 43 rows and overlays live state by id, so no state row can add, drop or blank a card.
- For each of the 43 girls the card face builds her drawn portrait first and keeps her full title on the hero name row. `CardArt.artMode(g)` marks every missing or invalid picture as `drawn`; `CardArt.hasPicture(g)` sends every missing or invalid art path to the drawn fallback.
- The party edge draws each companion through `CardArt.byId[girl.id] or girl`; each of the 43 girls can be the second party slot and gets the same full-title drawn card and tap detail. The open detail page uses the same canonical row for draw and page.

## Target 2 - drawn fallback for all 43

- With no art, every card shows the right name, the right rank colour and the right family, and the rank letter matches the rank on the card and in the world find label.
- Right name: all 43 names are unique and checked against `displayName`; the hero name row keeps the full name at 12 px fallback with no dots. Each detail title `CARD - <name>` fits the phone width at 280 and 320 px.
- Right rank colour: `CardArt.RANK` maps Rough D, Polished C, Lustrous B, Radiant A, Prism S to their fixed colour tokens. The card band, rank badge, hero rank, tap page rank and facts line all use that colour.
- Right family: each row has her family, family colour and crest. The art crest and page facts line show the right family; the family colour is on the crest, trim and card cloth. All 43 rows have a colour row in `COLOURS`.
- Rank letter: `Roster.rankLetters` and `Roster.rankForRarity` are the one source. `CardArt.rankFor` and the RANK sync use that source, so the card face `Rank` attribute, hero rank, page rank and world find label `g.rank` all show the same letter for all 43 girls.
- Roster facts line on the tap page: family - role - rarity, in the rank colour, with no art present.

## Target 3 - obtainable paths for the eight girls

- The eight roster girls absent from the open GemkinPools rows are `brannoc`, `corin`, `ines`, `odile`, `orla`, `rook`, `sable` and `tamsin`.
- They are obtainable today. All eight are placed by `Roster.placed()` in built zones: `brannoc` and `orla` on the Great Tree route (`TreeRoute` stops), `corin` and `rook` at the mine mouth cave, and `ines`, `odile`, `sable` and `tamsin` at the bottom of the mine deep zone.
- `GirlCards.buildFinds` makes a find plinth, gem and world find label for every `Roster.placed()` girl at `Roster.spot(g)`; walking to the find spot meets her. `Roster.hasFindPath(g)` now reports that path directly.
- No Gemkin data change is needed for the player to find these eight girls today. All 43 girls have an obtainable path: every one has a built find spot, and some also appear in pool rows.
- Gemkin data untouched: this pass did not edit `GemkinMining.luau` or `GemkinPools.luau`. Reported to owner only: the eight girls still have no open pool rows, so they cannot drop from the open ore pools. If the owner wants ore drops too, the exact minimal data change is one pool row `girls` list addition per girl in `projects/hidden-gems-beta/src/shared/GemkinPools.luau` (for example add `"sable"` to a floor 2 Deep row, or one new open row). This was not made.

## Target 4 - drift guard

- Added `scripts/test/test_card_pass64_drift_guard.py` and shared checks in `scripts/test/card_pass64_pin.py`.
- The drift guard fails if a roster girl has no obtainable path (no built find spot and no pool row), if rank or family totals stop summing to 43 or stop matching 2/4/7/12/18 and 8/8/8/7/5/7, or if a roster girl has no `artPath`.
- Injected drift checks prove each guard fails on a missing path (`sable`), missing art path (`ines`), rank total 42 and family total 42.

## Per-girl proof (43)

Each line proves that girl one by one with no art: page, card, party edge, detail, drawn fallback, full title, rank letter, rank colour, family and obtainable find spot.

- `sable` | Sable Vane | Umbra | Prism | S | rank colour rgb(255,255,255) | family colour rgb(84,70,100) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot deep OK | pool no
- `orla` | Orla Quill | Radiant | Prism | S | rank colour rgb(255,255,255) | family colour rgb(196,168,108) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot tree OK | pool no
- `ines` | Ines Marrow | Ember | Radiant | A | rank colour rgb(176,132,242) | family colour rgb(168,84,58) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot deep OK | pool no
- `brannoc` | Brannoc Wisp | Gale | Radiant | A | rank colour rgb(176,132,242) | family colour rgb(142,140,124) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot tree OK | pool no
- `ysolde` | Ysolde Fen | Verdant | Radiant | A | rank colour rgb(176,132,242) | family colour rgb(96,124,78) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cave OK | pool yes
- `corin` | Corin Slate | Tide | Radiant | A | rank colour rgb(176,132,242) | family colour rgb(74,108,122) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cave OK | pool no
- `wrenna` | Wrenna Pike | Tide | Lustrous | B | rank colour rgb(78,224,230) | family colour rgb(74,108,122) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `cass` | Cass Loom | Ember | Lustrous | B | rank colour rgb(78,224,230) | family colour rgb(168,84,58) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `nell` | Nell Farrow | Verdant | Lustrous | B | rank colour rgb(78,224,230) | family colour rgb(96,124,78) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `ode` | Ode Ashby | Gale | Lustrous | B | rank colour rgb(78,224,230) | family colour rgb(142,140,124) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot tree OK | pool yes
- `tamsin` | Tamsin Vell | Umbra | Lustrous | B | rank colour rgb(78,224,230) | family colour rgb(84,70,100) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot deep OK | pool no
- `rook` | Rook Halloway | Radiant | Lustrous | B | rank colour rgb(78,224,230) | family colour rgb(196,168,108) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cave OK | pool no
- `mira` | Mira Sedge | Tide | Lustrous | B | rank colour rgb(78,224,230) | family colour rgb(74,108,122) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `pippa` | Pippa Posy | Radiant | Polished | C | rank colour rgb(138,206,120) | family colour rgb(196,168,108) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cutting OK | pool yes
- `bess` | Bess Crag | Ember | Polished | C | rank colour rgb(138,206,120) | family colour rgb(168,84,58) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot plaza OK | pool yes
- `ivo` | Ivo Penn | Tide | Polished | C | rank colour rgb(138,206,120) | family colour rgb(74,108,122) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot plaza OK | pool yes
- `lune` | Lune Mock | Verdant | Polished | C | rank colour rgb(138,206,120) | family colour rgb(96,124,78) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot plaza OK | pool yes
- `sera` | Sera Thistle | Gale | Polished | C | rank colour rgb(138,206,120) | family colour rgb(142,140,124) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot tree OK | pool yes
- `odile` | Odile Nett | Umbra | Polished | C | rank colour rgb(138,206,120) | family colour rgb(84,70,100) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot deep OK | pool no
- `fen` | Fen Marlowe | Radiant | Polished | C | rank colour rgb(138,206,120) | family colour rgb(196,168,108) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cave OK | pool yes
- `greta` | Greta Sorrel | Ember | Polished | C | rank colour rgb(138,206,120) | family colour rgb(168,84,58) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot plaza OK | pool yes
- `pip` | Pip Wexley | Tide | Polished | C | rank colour rgb(138,206,120) | family colour rgb(74,108,122) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `anwe` | Anwe Hatch | Verdant | Polished | C | rank colour rgb(138,206,120) | family colour rgb(96,124,78) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot plaza OK | pool yes
- `dora` | Dora Penry | Gale | Polished | C | rank colour rgb(138,206,120) | family colour rgb(142,140,124) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot tree OK | pool yes
- `tove` | Tove Sandry | Radiant | Polished | C | rank colour rgb(138,206,120) | family colour rgb(196,168,108) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cutting OK | pool yes
- `mica` | Mica Vale | Verdant | Rough | D | rank colour rgb(206,212,214) | family colour rgb(96,124,78) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cutting OK | pool yes
- `tavi` | Tavi Flint | Ember | Rough | D | rank colour rgb(206,212,214) | family colour rgb(168,84,58) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cutting OK | pool yes
- `hild` | Hild Fenwick | Ember | Rough | D | rank colour rgb(206,212,214) | family colour rgb(168,84,58) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `mara` | Mara Copp | Tide | Rough | D | rank colour rgb(206,212,214) | family colour rgb(74,108,122) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `nan` | Nan Sill | Verdant | Rough | D | rank colour rgb(206,212,214) | family colour rgb(96,124,78) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cave OK | pool yes
- `tobit` | Tobit Rye | Gale | Rough | D | rank colour rgb(206,212,214) | family colour rgb(142,140,124) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cave OK | pool yes
- `elska` | Elska Dimm | Umbra | Rough | D | rank colour rgb(206,212,214) | family colour rgb(84,70,100) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot deep OK | pool yes
- `wren` | Wren Stub | Radiant | Rough | D | rank colour rgb(206,212,214) | family colour rgb(196,168,108) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cave OK | pool yes
- `kit` | Kit Tolley | Ember | Rough | D | rank colour rgb(206,212,214) | family colour rgb(168,84,58) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `sook` | Sook Fern | Tide | Rough | D | rank colour rgb(206,212,214) | family colour rgb(74,108,122) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `bree` | Bree Odam | Verdant | Rough | D | rank colour rgb(206,212,214) | family colour rgb(96,124,78) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cave OK | pool yes
- `coby` | Coby Hobb | Gale | Rough | D | rank colour rgb(206,212,214) | family colour rgb(142,140,124) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot plaza OK | pool yes
- `lyn` | Lyn Sallow | Umbra | Rough | D | rank colour rgb(206,212,214) | family colour rgb(84,70,100) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot deep OK | pool yes
- `peg` | Peg Doss | Radiant | Rough | D | rank colour rgb(206,212,214) | family colour rgb(196,168,108) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot plaza OK | pool yes
- `letty` | Letty Brim | Ember | Rough | D | rank colour rgb(206,212,214) | family colour rgb(168,84,58) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `ria` | Ria Tull | Tide | Rough | D | rank colour rgb(206,212,214) | family colour rgb(74,108,122) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot street OK | pool yes
- `june` | June Moss | Verdant | Rough | D | rank colour rgb(206,212,214) | family colour rgb(96,124,78) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot cutting OK | pool yes
- `ede` | Ede Prowse | Gale | Rough | D | rank colour rgb(206,212,214) | family colour rgb(142,140,124) | art missing -> drawn fallback | page OK | card OK | edge OK | detail OK | find spot tree OK | pool yes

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

## Checks

- Fail-first on clean base `881f2fde3`: `Ran 20 tests FAILED (failures=20)` in `captures/card-audit-pass64/fail-first.log`.
- Focused after fix `Ran 20 tests OK` in `captures/card-audit-pass64/focused.log`; drift guard `Ran 5 tests OK` in `captures/card-audit-pass64/drift-guard.log`; card suite `Ran 1423 tests OK (skipped=34)` in `captures/card-audit-pass64/card-suite.log`.
- Real proof: `captures/card-audit-pass64/real-proof.log`.
- Fresh origin merge: `origin/main` advanced to `4fbf2c237` (pickaxe feel pass 101) and was merged keeping both sides in `609eccdfa`; merged tree focused `Ran 20 tests OK`, drift guard `Ran 5 tests OK`, card suite `Ran 1423 tests OK (skipped=34)` in `captures/card-audit-pass64/focused-merged.log` and `captures/card-audit-pass64/card-suite-merged.log`.
- Final count mirror `10254` Python tests (origin `10229` + 25 pass 64 tests); README and progress mirror updated; `test_count_mirror.py` passes.
- Byte-identical BETA/map `Roster.luau`, `CardArt.luau` and `GirlCardsClient.luau`; style rules unchanged; card art untouched; Gemkin data untouched.

## Outside-lane notes (reported only, still stand)

- `Save.hydrate` rejects non-table `cards`.
- `HG_TalkOpen` has no writer.
- HUD find toast 16 against server 14; recommendation keep server 14 and align HUD to 14.

## Owner notes

- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
- One real Android phone / TahaLaptop Studio Play check of pass 64 plus earlier pass items is still owed.
- Pass 59 first-find 25 Shards + 3 Glimmer once and repeat zero confirmation is still owed.
- No art files were added or edited. The 43 missing art files are reported above.
