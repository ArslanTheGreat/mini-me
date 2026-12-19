# Card audit pass 48 - 20 fresh fail-first roster-data rounds (TEST ONLY)

Pass 48 follows card audit pass 47 (`2afe2ff9c`, fix/tests `7ebb2786f`) and keeps earlier passes intact. Main was pulled first to `2afe2ff9c`; no pass 48 artifacts existed. Twenty fresh fail-first rounds check every one of the 43 girls against `Roster.luau`, field by field: display name, role, rarity label, family, stats (level and bond), face ability name, full detail ability text, collection order and `X / 43 met` count, text safety, detail tier/family labels, fallback plate and canonical art path. Fix/tests commit follows; close-out commit follows.

## Faults found and fixed

1. **Card rank letters disagreed with `Roster.luau` for all 43 girls.** `Roster.rank` is `Prism=S, Radiant=A, Lustrous=B, Polished=C, Rough=D`, but `CardArt.RANK` used `SS, S, A, B, C`. That made the card face rank badge, the `Rank` root attribute, the detail page rank letter and server-state comparison show a different rank than the roster. Fix: `CardArt.RANK` now uses the exact roster letters `Prism=S, Radiant=A, Lustrous=B, Polished=C, Rough=D`; colours, shape tokens and all style rules are unchanged.
2. **Floating companion cards lost roster colour and crest fields.** `GirlCompanions.refreshCardArt` called `CardArt.liveRow(girl)` with no roster fallback; server state rows carry name/role/rarity/family/ability/level/bond but not `crest`, `style` or the colour fields, so the floating card drew default ink/missing crest instead of the girl's roster row. Fix: call `CardArt.liveRow(girl, CardArt.byId[girl.id])` so all 43 roster rows supply the missing fields while live state still overrides dynamic values. Unknown ids stay safe because `liveRow` guards a nil fallback.
3. **Text helpers cut by bytes and could split accents or lose characters.** `faceNameText`, `faceAbilityLabel`, `faceRarityLabel` and `pageNameText` used `#` and `string.sub` on raw byte counts; `descriptionMetrics` counted bytes per line. Fix: new `cutFaceChars(value, limit)` uses `utf8.len` and `utf8.offset` to cut on UTF-8 character boundaries; all four label helpers use it, and `descriptionMetrics` uses `utf8.len(clean) or #clean`. Apostrophes, dashes, accents and internal double spaces are preserved by `faceSafeField`.

## Findings across all 43 roster rows

- All 43 rows checked against `Roster.luau` `ROWS`: display name, role, rarity, family, ability, level (`9/7/5/3/1`) and bond max (`400/300/200/100/50`) matched the card face and detail page. No missing fields.
- Face ability label shows each girl's short ability head (before `:`); detail page shows the full ability sentence. All current heads are length 10-12 and all names are length 9-13, so none are shortened.
- Collection order matches `Roster.tiers`: Prism 2, Radiant 4, Lustrous 7, Polished 12, Rough 18 = 43, in `ROWS` order. Default count reads `X / 43 met`; filters keep the pass 46 visible-count rule.
- All 43 `CardArt.ART` ids are 0, so the drawn fallback plate is used; `artAssetPathFor(row)` gives `assets/card-art/<id>.jpg` with the exact lowercase roster id for all 43 ids. Card art and style rules are untouched.
- Pass 45-47 pins checked: `test_card_pass45_round02.py` and `round09.py` hard-code `"Rook Halloway"`, which is still the live longest roster name (13 chars); `test_card_pass45_round03.py` `"LV 9 - BOND 100%"` uses the live maximum level 9; `test_card_pass46_round14.py` bad-case names (`Mica`, `SABLE`, path variants) are intentional invalid paths and do not disagree with the roster. No pass 45-47 pin disagreed with the roster.
- Stale pins refreshed for intentional changes: `test_card_pass47_round10.py` and `test_card_pass5_round12.py` (companion call now passes `CardArt.byId[girl.id]` fallback), `test_card_pass2_round05.py` and the skipped `test_card_plate.py` rank expectation (roster rank letters). Proof format mirrors pass 47 under `captures/card-audit-pass48/round-01..20/`.

## Checks

- Failing first on clean HEAD `2afe2ff9c`: `Ran 20 tests in 0.013s FAILED (failures=20)` (`captures/card-audit-pass48/fail-first.log`).
- Focused pass 48: `Ran 20 tests in 0.011s OK` (`focused.log`).
- Full card suite: `Ran 1098 tests OK (skipped=34)` (`card-suite.log`).
- Both edited BETA/map pairs byte-identical with `cmp`: `CardArt.luau` and `GirlCompanions.luau`.
- Card style rules kept: no tween/gold/purple/rainbow/glow/halo, BuilderSans, stone 186,176,158, ink 23,19,16, one `TextScaled=true`, companion hides with B, card art untouched.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. Boofy's 13 read-only files, `SAVE-LOCK.md`, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched.

## Owner Studio Play checks on TahaLaptop

1. Open the collection and tap one girl of each tier: card face rank badge and detail page rank letter should read `S` (Prism), `A` (Radiant), `B` (Lustrous), `C` (Polished), `D` (Rough), matching her roster row.
2. With a party active, look at each floating companion card: her crest shape and family/cloth colours should match her roster row, not a dark default card.
3. Tap several girls across tiers and families: detail page should show the same name, family and role line, rarity, level/bond stats and full ability sentence as the roster; the fallback drawn plate should show for every girl (no uploaded art yet).
4. At default filters, the collection count should read `X / 43 met`; tier sections should run Prism, Radiant, Lustrous, Polished, Rough with 2, 4, 7, 12 and 18 cards.
5. Check that names and ability text with apostrophes, dashes or accents (if any are added to the roster later) show whole in the face label and detail text without broken characters.

## Rounds
- R01: Pass 48 round 01: the card RANK letters match Roster.rank for all five tiers.
- R02: Pass 48 round 02: every one of the 43 girls shows her Roster.rank on the card.
- R03: Pass 48 round 03: the card face Rank attribute matches the girl's roster rank.
- R04: Pass 48 round 04: the detail page rank letter matches the girl's roster rank.
- R05: Pass 48 round 05: server state rank and card rank agree with Roster.luau for all 43 girls.
- R06: Pass 48 round 06: the floating companion card merges the full roster row into its live draw.
- R07: Pass 48 round 07: the companion live row fills missing roster fields for all 43 girls.
- R08: Pass 48 round 08: the companion fallback stays safe when a girl id has no roster row.
- R09: Pass 48 round 09: the companion signature still watches live fields and its draw uses the roster fallback.
- R10: Pass 48 round 10: the companion draw gets its fallback from CardArt.byId, the roster key table.
- R11: Pass 48 round 11: face name label cuts by UTF-8 character, not bytes, and keeps apostrophes, dashes, accents and double spaces.
- R12: Pass 48 round 12: face ability label cuts by UTF-8 character and keeps the full short ability name.
- R13: Pass 48 round 13: face rarity label uppercases safely and cuts by UTF-8 character.
- R14: Pass 48 round 14: detail page name cuts by UTF-8 character and all 43 names stay whole.
- R15: Pass 48 round 15: description layout counts UTF-8 characters and keeps punctuation and double spaces.
- R16: Pass 48 round 16: field by field, all 43 girls' card values match Roster.luau.
- R17: Pass 48 round 17: collection order follows Roster.tiers and the count reads X / 43 met.
- R18: Pass 48 round 18: detail page labels, fallback plate and canonical art path match all 43 roster ids.
- R19: Pass 48 round 19: every roster string decorated with apostrophes, dashes, accents and double spaces stays whole in card helpers.
- R20: Pass 48 round 20: pass 45-47 hard-coded pins agree with Roster.luau, and card rank matches the roster.
