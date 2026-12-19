# Card Audit Pass 65 - find spots, nearest prompt, label sync and rejoin

TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. Card audit pass 65 stays in CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their tests. Boofy HUD files, Pickaxe.luau, Tools.luau, PickaxeJuice.luau, card art, Gemkin data, movement and mine work are untouched. BETA and map copies are byte-identical.

Base: `28086325e` (card pass 64). All numbers in Target 1 are the 29 non-mine finds only; mine spots are out of scope and were not read.

## Target 1 - reachability and spacing of the 29 non-mine find spots

29 non-mine find spots checked with `card_pass54_pin` helpers (23 ground, 6 tree). Geometry result: 0 inside geometry, 0 under the map, 0 above head height; all 29 are on floor / tree route and clear. Spacing result: none may sit within 14 studs of each other, since the meet radius is 14; 59 pairs break this. Exact coordinates are listed below.

### Non-mine find spots (29)
- `orla` | `(4124.0, 23.0, 786.0)` | tree | on floor OK | clear OK
- `brannoc` | `(4132.5, 23.0, 786.0)` | tree | on floor OK | clear OK
- `wrenna` | `(3868.0, 0.0, 900.0)` | street | on floor OK | clear OK
- `cass` | `(3873.0, 0.0, 900.0)` | street | on floor OK | clear OK
- `nell` | `(3878.0, 0.0, 900.0)` | street | on floor OK | clear OK
- `ode` | `(4140.5, 23.0, 786.0)` | tree | on floor OK | clear OK
- `mira` | `(3883.0, 0.0, 900.0)` | street | on floor OK | clear OK
- `pippa` | `(4136.0, 0.0, 758.0)` | cutting | on floor OK | clear OK
- `bess` | `(4044.0, 0.0, 798.0)` | plaza | on floor OK | clear OK
- `ivo` | `(4049.0, 0.0, 798.0)` | plaza | on floor OK | clear OK
- `lune` | `(4054.0, 0.0, 798.0)` | plaza | on floor OK | clear OK
- `sera` | `(4160.0, 33.8, 786.0)` | tree | on floor OK | clear OK
- `greta` | `(4059.0, 0.0, 798.0)` | plaza | on floor OK | clear OK
- `pip` | `(3888.0, 0.0, 900.0)` | street | on floor OK | clear OK
- `anwe` | `(4064.0, 0.0, 798.0)` | plaza | on floor OK | clear OK
- `dora` | `(4160.0, 33.6, 779.0)` | tree | on floor OK | clear OK
- `tove` | `(4141.0, 0.0, 758.0)` | cutting | on floor OK | clear OK
- `mica` | `(4146.0, 0.0, 758.0)` | cutting | on floor OK | clear OK
- `tavi` | `(4151.0, 0.0, 758.0)` | cutting | on floor OK | clear OK
- `hild` | `(3893.0, 0.0, 900.0)` | street | on floor OK | clear OK
- `mara` | `(3868.0, 0.0, 905.0)` | street | on floor OK | clear OK
- `kit` | `(3873.0, 0.0, 905.0)` | street | on floor OK | clear OK
- `sook` | `(3878.0, 0.0, 905.0)` | street | on floor OK | clear OK
- `coby` | `(4069.0, 0.0, 798.0)` | plaza | on floor OK | clear OK
- `peg` | `(4044.0, 0.0, 803.0)` | plaza | on floor OK | clear OK
- `letty` | `(3883.0, 0.0, 905.0)` | street | on floor OK | clear OK
- `ria` | `(3888.0, 0.0, 905.0)` | street | on floor OK | clear OK
- `june` | `(4156.0, 0.0, 758.0)` | cutting | on floor OK | clear OK
- `ede` | `(4160.0, 40.4, 762.0)` | tree | on floor OK | clear OK

### Close pairs within 14 studs (59)
- `anwe` plaza (4064.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 5.00 studs apart
- `bess` plaza (4044.0, 0.0, 798.0) and `ivo` plaza (4049.0, 0.0, 798.0) are 5.00 studs apart
- `bess` plaza (4044.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 5.00 studs apart
- `cass` street (3873.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 5.00 studs apart
- `cass` street (3873.0, 0.0, 900.0) and `nell` street (3878.0, 0.0, 900.0) are 5.00 studs apart
- `greta` plaza (4059.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 5.00 studs apart
- `ivo` plaza (4049.0, 0.0, 798.0) and `lune` plaza (4054.0, 0.0, 798.0) are 5.00 studs apart
- `kit` street (3873.0, 0.0, 905.0) and `sook` street (3878.0, 0.0, 905.0) are 5.00 studs apart
- `letty` street (3883.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 5.00 studs apart
- `lune` plaza (4054.0, 0.0, 798.0) and `greta` plaza (4059.0, 0.0, 798.0) are 5.00 studs apart
- `mara` street (3868.0, 0.0, 905.0) and `kit` street (3873.0, 0.0, 905.0) are 5.00 studs apart
- `mica` cutting (4146.0, 0.0, 758.0) and `tavi` cutting (4151.0, 0.0, 758.0) are 5.00 studs apart
- `mira` street (3883.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 5.00 studs apart
- `mira` street (3883.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 5.00 studs apart
- `nell` street (3878.0, 0.0, 900.0) and `mira` street (3883.0, 0.0, 900.0) are 5.00 studs apart
- `nell` street (3878.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 5.00 studs apart
- `pip` street (3888.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 5.00 studs apart
- `pip` street (3888.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 5.00 studs apart
- `pippa` cutting (4136.0, 0.0, 758.0) and `tove` cutting (4141.0, 0.0, 758.0) are 5.00 studs apart
- `sook` street (3878.0, 0.0, 905.0) and `letty` street (3883.0, 0.0, 905.0) are 5.00 studs apart
- `tavi` cutting (4151.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 5.00 studs apart
- `tove` cutting (4141.0, 0.0, 758.0) and `mica` cutting (4146.0, 0.0, 758.0) are 5.00 studs apart
- `wrenna` street (3868.0, 0.0, 900.0) and `cass` street (3873.0, 0.0, 900.0) are 5.00 studs apart
- `wrenna` street (3868.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 5.00 studs apart
- `sera` tree (4160.0, 33.8, 786.0) and `dora` tree (4160.0, 33.6, 779.0) are 7.00 studs apart
- `cass` street (3873.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 7.07 studs apart
- `cass` street (3873.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 7.07 studs apart
- `hild` street (3893.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 7.07 studs apart
- `ivo` plaza (4049.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 7.07 studs apart
- `mira` street (3883.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 7.07 studs apart
- `mira` street (3883.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 7.07 studs apart
- `nell` street (3878.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 7.07 studs apart
- `nell` street (3878.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 7.07 studs apart
- `pip` street (3888.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 7.07 studs apart
- `wrenna` street (3868.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 7.07 studs apart
- `brannoc` tree (4132.5, 23.0, 786.0) and `ode` tree (4140.5, 23.0, 786.0) are 8.00 studs apart
- `orla` tree (4124.0, 23.0, 786.0) and `brannoc` tree (4132.5, 23.0, 786.0) are 8.50 studs apart
- `bess` plaza (4044.0, 0.0, 798.0) and `lune` plaza (4054.0, 0.0, 798.0) are 10.00 studs apart
- `cass` street (3873.0, 0.0, 900.0) and `mira` street (3883.0, 0.0, 900.0) are 10.00 studs apart
- `greta` plaza (4059.0, 0.0, 798.0) and `coby` plaza (4069.0, 0.0, 798.0) are 10.00 studs apart
- `ivo` plaza (4049.0, 0.0, 798.0) and `greta` plaza (4059.0, 0.0, 798.0) are 10.00 studs apart
- `kit` street (3873.0, 0.0, 905.0) and `letty` street (3883.0, 0.0, 905.0) are 10.00 studs apart
- `lune` plaza (4054.0, 0.0, 798.0) and `anwe` plaza (4064.0, 0.0, 798.0) are 10.00 studs apart
- `mara` street (3868.0, 0.0, 905.0) and `sook` street (3878.0, 0.0, 905.0) are 10.00 studs apart
- `mica` cutting (4146.0, 0.0, 758.0) and `june` cutting (4156.0, 0.0, 758.0) are 10.00 studs apart
- `mira` street (3883.0, 0.0, 900.0) and `hild` street (3893.0, 0.0, 900.0) are 10.00 studs apart
- `nell` street (3878.0, 0.0, 900.0) and `pip` street (3888.0, 0.0, 900.0) are 10.00 studs apart
- `pippa` cutting (4136.0, 0.0, 758.0) and `mica` cutting (4146.0, 0.0, 758.0) are 10.00 studs apart
- `sook` street (3878.0, 0.0, 905.0) and `ria` street (3888.0, 0.0, 905.0) are 10.00 studs apart
- `tove` cutting (4141.0, 0.0, 758.0) and `tavi` cutting (4151.0, 0.0, 758.0) are 10.00 studs apart
- `wrenna` street (3868.0, 0.0, 900.0) and `nell` street (3878.0, 0.0, 900.0) are 10.00 studs apart
- `cass` street (3873.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 11.18 studs apart
- `hild` street (3893.0, 0.0, 900.0) and `letty` street (3883.0, 0.0, 905.0) are 11.18 studs apart
- `lune` plaza (4054.0, 0.0, 798.0) and `peg` plaza (4044.0, 0.0, 803.0) are 11.18 studs apart
- `mira` street (3883.0, 0.0, 900.0) and `kit` street (3873.0, 0.0, 905.0) are 11.18 studs apart
- `nell` street (3878.0, 0.0, 900.0) and `mara` street (3868.0, 0.0, 905.0) are 11.18 studs apart
- `nell` street (3878.0, 0.0, 900.0) and `ria` street (3888.0, 0.0, 905.0) are 11.18 studs apart
- `pip` street (3888.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 11.18 studs apart
- `wrenna` street (3868.0, 0.0, 900.0) and `sook` street (3878.0, 0.0, 905.0) are 11.18 studs apart

## Target 2 - two find spots close together

Changed `GirlCards.luau` and `GirlCardsClient.luau`: the watcher no longer meets any girl. It selects one nearest un-met girl in radius and sets one find prompt only, `HG_FindPrompt` on the player. The client shows one prompt naming that nearest girl with one tap. `Cards.takeFind` checks the prompted id, un-met state and radius, clears that prompt, then meets that one girl. Move to the other only when the first is done: the prompt moves to the other only when the first is done, so there is no prompt for two girls on one tap. Tie behavior: the first spot in list order wins because only a strictly smaller distance replaces the current best.

Example close pair: `anwe` and `coby` are 5.00 studs apart in plaza. The nearest girl is named one at a time; the other waits until the first is done.

## Target 3 - world find label against the card (all 43 girls)

One source for the letter: `Roster.rankLetters` + `Roster.rankForRarity`. `g.rank = Roster.rankForRarity(g.rarity)` replaces the inline rank table. `CardArt.rankFor` and the RANK sync use the same source. `GirlCards.makeFind` uses `g.name .. "  -  " .. g.rank .. " " .. g.rarity`, and `FindTruth` rebuilds the same name/rank/rarity text from `Cards.finds()` where `rank = f.girl.rank`. The card face and page use the same `g.name` and rank letter.

### Per-girl world label vs card and page (43)
- `sable` | Sable Vane | rank S | world label OK | card OK | page OK
- `orla` | Orla Quill | rank S | world label OK | card OK | page OK
- `ines` | Ines Marrow | rank A | world label OK | card OK | page OK
- `brannoc` | Brannoc Wisp | rank A | world label OK | card OK | page OK
- `ysolde` | Ysolde Fen | rank A | world label OK | card OK | page OK
- `corin` | Corin Slate | rank A | world label OK | card OK | page OK
- `wrenna` | Wrenna Pike | rank B | world label OK | card OK | page OK
- `cass` | Cass Loom | rank B | world label OK | card OK | page OK
- `nell` | Nell Farrow | rank B | world label OK | card OK | page OK
- `ode` | Ode Ashby | rank B | world label OK | card OK | page OK
- `tamsin` | Tamsin Vell | rank B | world label OK | card OK | page OK
- `rook` | Rook Halloway | rank B | world label OK | card OK | page OK
- `mira` | Mira Sedge | rank B | world label OK | card OK | page OK
- `pippa` | Pippa Posy | rank C | world label OK | card OK | page OK
- `bess` | Bess Crag | rank C | world label OK | card OK | page OK
- `ivo` | Ivo Penn | rank C | world label OK | card OK | page OK
- `lune` | Lune Mock | rank C | world label OK | card OK | page OK
- `sera` | Sera Thistle | rank C | world label OK | card OK | page OK
- `odile` | Odile Nett | rank C | world label OK | card OK | page OK
- `fen` | Fen Marlowe | rank C | world label OK | card OK | page OK
- `greta` | Greta Sorrel | rank C | world label OK | card OK | page OK
- `pip` | Pip Wexley | rank C | world label OK | card OK | page OK
- `anwe` | Anwe Hatch | rank C | world label OK | card OK | page OK
- `dora` | Dora Penry | rank C | world label OK | card OK | page OK
- `tove` | Tove Sandry | rank C | world label OK | card OK | page OK
- `mica` | Mica Vale | rank D | world label OK | card OK | page OK
- `tavi` | Tavi Flint | rank D | world label OK | card OK | page OK
- `hild` | Hild Fenwick | rank D | world label OK | card OK | page OK
- `mara` | Mara Copp | rank D | world label OK | card OK | page OK
- `nan` | Nan Sill | rank D | world label OK | card OK | page OK
- `tobit` | Tobit Rye | rank D | world label OK | card OK | page OK
- `elska` | Elska Dimm | rank D | world label OK | card OK | page OK
- `wren` | Wren Stub | rank D | world label OK | card OK | page OK
- `kit` | Kit Tolley | rank D | world label OK | card OK | page OK
- `sook` | Sook Fern | rank D | world label OK | card OK | page OK
- `bree` | Bree Odam | rank D | world label OK | card OK | page OK
- `coby` | Coby Hobb | rank D | world label OK | card OK | page OK
- `lyn` | Lyn Sallow | rank D | world label OK | card OK | page OK
- `peg` | Peg Doss | rank D | world label OK | card OK | page OK
- `letty` | Letty Brim | rank D | world label OK | card OK | page OK
- `ria` | Ria Tull | rank D | world label OK | card OK | page OK
- `june` | June Moss | rank D | world label OK | card OK | page OK
- `ede` | Ede Prowse | rank D | world label OK | card OK | page OK

## Target 4 - rejoin next to a find spot

Nothing may auto-collect on load: the join handler creates state and prompts only. The player must take the find by hand through the one-tap prompt; `watchFinds` sets `HG_FindPrompt` and never calls `Cards.meet`. The label must already be correct: `buildFinds` runs `makeFind` with the shared name/rank/rarity label before the watcher starts, and `FindTruth` rebuilds the same label without calling `Cards.meet` or `takeFind`.

## Outside-lane notes (reported only)

- `Save.hydrate` still does not accept non-table cards; left untouched.
- `HG_TalkOpen` has no writer; left untouched.
- HUD find toast still says 16 against server 14; recommendation remains keep server 14 and align HUD to 14. Left untouched.

## Checks and captures

- 20 fail-first rounds in `captures/card-audit-pass65/fail-first.log` (all 20 failed before the fix).
- One real proof in `captures/card-audit-pass65/real-proof.log`.
- Focused pass 65 rounds: `Ran 20 tests OK`; full card suite: `Ran 1443 tests OK (skipped=34)`; count mirror 10274 (origin 10254 + 20 pass 65 tests).
- Base `28086325e`; fix/tests `9f2e93e0c`; fresh origin/main `28086325e` fetched before start and before push, no newer origin commit at fetch. 0 Studio Play frames, no Studio writes, no save, no publish.
- BETA/map mirrors: GirlCards, GirlCardsClient, FindTruth, FindGround, Roster, CardArt and GirlCompanions are byte-identical.
