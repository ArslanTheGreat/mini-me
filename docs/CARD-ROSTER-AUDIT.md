# Card Roster Audit - Card Audit Pass 83 (TEST ONLY)
Base: `9a85d2e63` (Card Audit Pass 82). Artifact: `c1b90b756`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Pass 83 checks the data behind the cards, not the look. No art, palette, fonts or art contract changed. Boofy's 13 read-only HUD files (26 hashes), `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine are untouched. The 21 cards without painted art stay on their drawn fallback.
## Target 1 - the 43-girl roster against the design Arslan set
Source: `projects/hidden-gems-beta/src/shared/Roster.luau` ROWS (43 girls, byte-identical to `projects/hidden-gems/Shared/Roster.luau`). `MEET_RADIUS = 14` from `GirlCards.luau` (BETA and map byte-identical). Rank letters from `Roster.rankLetters`.
| Design rule | Expected | Source value | Result |
| --- | --- | --- | --- |
| Total girls | 43 | 43 | PASS |
| Rank counts | 2 / 4 / 7 / 12 / 18 | 2 / 4 / 7 / 12 / 18 | PASS |
| Prism | 2 | 2 | PASS |
| Radiant | 4 | 4 | PASS |
| Lustrous | 7 | 7 | PASS |
| Polished | 12 | 12 | PASS |
| Rough | 18 | 18 | PASS |
| Family counts | Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7 | Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7 (8 / 8 / 8 / 7 / 5 / 7) | PASS |
| Starter | mica | mica | PASS |
| MEET_RADIUS | 14 | 14 | PASS |
| Rank letters | S Prism, A Radiant, B Lustrous, C Polished, D Rough | S Prism, A Radiant, B Lustrous, C Polished, D Rough | PASS |

No girl count, rank, family, starter, MEET_RADIUS or rank-letter value mismatches the design: 0 mismatches.

## Target 2 - ability reachability, price, name and family colour
The card row has one ability sentence, not a separate id field. Pass 83 uses the ability name before the colon as the ability id and resolves it against real code in `projects/hidden-gems-beta/src/shared/GemkinMining.luau` (50 profiles, 2 named abilities each). All 43 resolve: 39 directly to the first GemkinMining ability name and 4 through the recorded design decisions below, where the live GemkinMining name is real code and the card name is kept on purpose.

**Price:** there is no per-girl price field in `Roster.luau` rows. The only price that draws a girl is the Deep Well pull price in `Config.luau` `Config.economy`: `wellPull = 50`, `wellPullBulk = 450`, `duplicateRefund = 25`. All are positive whole numbers; every girl is checked against the 50-Shard pull price and there are 43 of 43 PASS.

**Names:** all 43 names are 1 to 18 characters and unique after case folding (0 failures). **Family colour:** all six families have an entry in the palette `Roster.familyColour` (Ember, Tide, Verdant, Gale, Umbra, Radiant); all 43 girls pass.

### The 4 girls whose first ability name differs from the live mining table (field, card value, live value)
| Girl | Field | Card value (Roster.luau) | Live value (GemkinMining.luau) | Category | Decision |
| --- | --- | --- | --- | --- | --- |
| `pippa` | first ability name | `Brave Stand` | `Spark Chorus` | design change, not typo | `ROSTER-1` |
| `anwe` | first ability name | `Bark Skin` | `Bark Wrap` | design change, not typo | `ROSTER-2` |
| `lyn` | first ability name | `Low Guard` | `Low Cradle` | design change, not typo | `ROSTER-3` |
| `letty` | first ability name | `Hearth Guard` | `Hearth Bloom` | design change, not typo | `ROSTER-4` |

These 4 are real design differences between the card table and the live mining table, not stale tests and not typos. The card values are not changed: each is on `docs/OWNER-DECISIONS.md` as rows 34 to 37 (`ROSTER-1` to `ROSTER-4`) with one recommendation (keep both lane names).

## Target 3 - plain mismatches and design changes
No plain mismatch found in the card lane data. The 4 ability-name differences look like real design changes, so they were not changed; they are recorded with ROSTER-1, ROSTER-2, ROSTER-3 and ROSTER-4 on `docs/OWNER-DECISIONS.md`, one recommendation each (keep both names; option C). No Roster value changed and no assertion was softened.

## Target 4 - checker and the 43-girl table
`scripts/test/card_roster_check.py` checks counts, ability id resolution, positive whole price, name length 1 to 18 and case-folded uniqueness, family colour in palette, starter, MEET_RADIUS and rank letters. It prints one line when all 43 pass:

`ROSTER CHECK: OK 43/43 girls - ranks 2/4/7/12/18, families 8/8/8/7/5/7, starter mica, MEET_RADIUS 14, rank letters S/A/B/C/D, 43 abilities reachable, 43 prices 50 positive whole, 43 names 1-18 unique, 43 family colours in palette, 4 design decisions ROSTER-1..4`

`scripts/test/test_card_roster_check.py` guards it in the card suite: it fails on a count break, an unknown ability name, a missing decision row, a zero/negative/fraction price, a 19-character or duplicate name and a family with no palette colour, and passes 3 tests on the real data. Pass result: **43/43 girls PASS, 0 unresolved**, 37 decisions total (33 earlier + 4 ROSTER rows).

### One table of all 43 girls
Columns: count check (rank/family/starter/MEET_RADIUS/rank letters all PASS), ability, price, name (1-18 and unique casefold), family colour, overall. A star marks the 4 design differences with a ROSTER decision row.

| # | id | name | family | rarity | rank | ability | ability reachable | price | name 1-18 unique | family colour | overall |
| ---: | --- | --- | --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| 1 | `sable` | Sable Vane | Umbra | Prism | S | Nightglass | PASS | 50 | PASS | PASS (rgb(84, 70, 100)) | PASS |
| 2 | `orla` | Orla Quill | Radiant | Prism | S | Dawn Quill | PASS | 50 | PASS | PASS (rgb(196, 168, 108)) | PASS |
| 3 | `ines` | Ines Marrow | Ember | Radiant | A | Hot Chisel | PASS | 50 | PASS | PASS (rgb(168, 84, 58)) | PASS |
| 4 | `brannoc` | Brannoc Wisp | Gale | Radiant | A | Long Sight | PASS | 50 | PASS | PASS (rgb(142, 140, 124)) | PASS |
| 5 | `ysolde` | Ysolde Fen | Verdant | Radiant | A | Root Tonic | PASS | 50 | PASS | PASS (rgb(96, 124, 78)) | PASS |
| 6 | `corin` | Corin Slate | Tide | Radiant | A | Tide Wall | PASS | 50 | PASS | PASS (rgb(74, 108, 122)) | PASS |
| 7 | `wrenna` | Wrenna Pike | Tide | Lustrous | B | Quick Ear | PASS | 50 | PASS | PASS (rgb(74, 108, 122)) | PASS |
| 8 | `cass` | Cass Loom | Ember | Lustrous | B | Full Sack | PASS | 50 | PASS | PASS (rgb(168, 84, 58)) | PASS |
| 9 | `nell` | Nell Farrow | Verdant | Lustrous | B | Green Hand | PASS | 50 | PASS | PASS (rgb(96, 124, 78)) | PASS |
| 10 | `ode` | Ode Ashby | Gale | Lustrous | B | Light Step | PASS | 50 | PASS | PASS (rgb(142, 140, 124)) | PASS |
| 11 | `tamsin` | Tamsin Vell | Umbra | Lustrous | B | Shade Guard | PASS | 50 | PASS | PASS (rgb(84, 70, 100)) | PASS |
| 12 | `rook` | Rook Halloway | Radiant | Lustrous | B | Lamp Hand | PASS | 50 | PASS | PASS (rgb(196, 168, 108)) | PASS |
| 13 | `mira` | Mira Sedge | Tide | Lustrous | B | Salt Cloth | PASS | 50 | PASS | PASS (rgb(74, 108, 122)) | PASS |
| 14 | `pippa` | Pippa Posy | Radiant | Polished | C | Brave Stand | PASS (ROSTER-1) | 50 | PASS | PASS (rgb(196, 168, 108)) | PASS |
| 15 | `bess` | Bess Crag | Ember | Polished | C | Sure Blow | PASS | 50 | PASS | PASS (rgb(168, 84, 58)) | PASS |
| 16 | `ivo` | Ivo Penn | Tide | Polished | C | Brace | PASS | 50 | PASS | PASS (rgb(74, 108, 122)) | PASS |
| 17 | `lune` | Lune Mock | Verdant | Polished | C | Soft Fall | PASS | 50 | PASS | PASS (rgb(96, 124, 78)) | PASS |
| 18 | `sera` | Sera Thistle | Gale | Polished | C | Wind Read | PASS | 50 | PASS | PASS (rgb(142, 140, 124)) | PASS |
| 19 | `odile` | Odile Nett | Umbra | Polished | C | Quiet Cut | PASS | 50 | PASS | PASS (rgb(84, 70, 100)) | PASS |
| 20 | `fen` | Fen Marlowe | Radiant | Polished | C | Warm Cup | PASS | 50 | PASS | PASS (rgb(196, 168, 108)) | PASS |
| 21 | `greta` | Greta Sorrel | Ember | Polished | C | Iron Back | PASS | 50 | PASS | PASS (rgb(168, 84, 58)) | PASS |
| 22 | `pip` | Pip Wexley | Tide | Polished | C | Low Tide | PASS | 50 | PASS | PASS (rgb(74, 108, 122)) | PASS |
| 23 | `anwe` | Anwe Hatch | Verdant | Polished | C | Bark Skin | PASS (ROSTER-2) | 50 | PASS | PASS (rgb(96, 124, 78)) | PASS |
| 24 | `dora` | Dora Penry | Gale | Polished | C | Tall Stack | PASS | 50 | PASS | PASS (rgb(142, 140, 124)) | PASS |
| 25 | `tove` | Tove Sandry | Radiant | Polished | C | Clean Break | PASS | 50 | PASS | PASS (rgb(196, 168, 108)) | PASS |
| 26 | `mica` | Mica Vale | Verdant | Rough | D | Steady Hand | PASS | 50 | PASS | PASS (rgb(96, 124, 78)) | PASS |
| 27 | `tavi` | Tavi Flint | Ember | Rough | D | Flint Spark | PASS | 50 | PASS | PASS (rgb(168, 84, 58)) | PASS |
| 28 | `hild` | Hild Fenwick | Ember | Rough | D | Sure Grip | PASS | 50 | PASS | PASS (rgb(168, 84, 58)) | PASS |
| 29 | `mara` | Mara Copp | Tide | Rough | D | Wet Stone | PASS | 50 | PASS | PASS (rgb(74, 108, 122)) | PASS |
| 30 | `nan` | Nan Sill | Verdant | Rough | D | Moss Pack | PASS | 50 | PASS | PASS (rgb(96, 124, 78)) | PASS |
| 31 | `tobit` | Tobit Rye | Gale | Rough | D | Watch | PASS | 50 | PASS | PASS (rgb(142, 140, 124)) | PASS |
| 32 | `elska` | Elska Dimm | Umbra | Rough | D | Dark Eyes | PASS | 50 | PASS | PASS (rgb(84, 70, 100)) | PASS |
| 33 | `wren` | Wren Stub | Radiant | Rough | D | Small Light | PASS | 50 | PASS | PASS (rgb(196, 168, 108)) | PASS |
| 34 | `kit` | Kit Tolley | Ember | Rough | D | Cinder Trail | PASS | 50 | PASS | PASS (rgb(168, 84, 58)) | PASS |
| 35 | `sook` | Sook Fern | Tide | Rough | D | Cool Cloth | PASS | 50 | PASS | PASS (rgb(74, 108, 122)) | PASS |
| 36 | `bree` | Bree Odam | Verdant | Rough | D | Hedge Path | PASS | 50 | PASS | PASS (rgb(96, 124, 78)) | PASS |
| 37 | `coby` | Coby Hobb | Gale | Rough | D | Even Load | PASS | 50 | PASS | PASS (rgb(142, 140, 124)) | PASS |
| 38 | `lyn` | Lyn Sallow | Umbra | Rough | D | Low Guard | PASS (ROSTER-3) | 50 | PASS | PASS (rgb(84, 70, 100)) | PASS |
| 39 | `peg` | Peg Doss | Radiant | Rough | D | Bright Load | PASS | 50 | PASS | PASS (rgb(196, 168, 108)) | PASS |
| 40 | `letty` | Letty Brim | Ember | Rough | D | Hearth Guard | PASS (ROSTER-4) | 50 | PASS | PASS (rgb(168, 84, 58)) | PASS |
| 41 | `ria` | Ria Tull | Tide | Rough | D | Wave Step | PASS | 50 | PASS | PASS (rgb(74, 108, 122)) | PASS |
| 42 | `june` | June Moss | Verdant | Rough | D | Root Cut | PASS | 50 | PASS | PASS (rgb(96, 124, 78)) | PASS |
| 43 | `ede` | Ede Prowse | Gale | Rough | D | Thin Edge | PASS | 50 | PASS | PASS (rgb(142, 140, 124)) | PASS |

## Checks, captures and close-out
- **Before:** `captures/card-audit-pass83/before.log` records the real base 9a85d2e63 data: 43 girls, counts all match, 39 direct ability matches, 4 design differences, 0 plain mismatches. No per-girl price field; pull price 50 is positive whole.
- **Fail-first:** `captures/card-audit-pass83/fail-first.log`: `Ran 20 tests ... FAILED (failures=20)` on the real pre-fix head before the checker, report, decision rows and captures existed.
- **After:** `captures/card-audit-pass83/checker.log` has the one-line `ROSTER CHECK: OK 43/43 girls ...`; `focused.log` has `Ran 20 tests ... OK`; `card-suite.log` has the full card suite; `proof-ledger.log` and `queue.log` are clean.
- **Gates:** `proof_ledger --check` clean; `queue_check` `QUEUE OK`; `card_lane_status.py` `CARD LANE STATUS: OK`; 20 `card audit pass 83` TEST ONLY ledger rows; count mirror updated; fresh origin merged keeping both sides and pushed as `HEAD:main` (merge note in `captures/card-audit-pass83/merge-heading.log`).
