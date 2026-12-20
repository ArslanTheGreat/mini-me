# Card Audit Pass 79 — every word on the card page, audited at 320 px

Base: `e8859a485` (Card Audit Pass 78). Artifact commit `528b83223`. Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround, Roster, the shared CloseButton and HudLayout labels they call, plus lane tests and docs. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No layout, size, colour or font was changed. Boofy's 13 read-only HUD files, Pickaxe.luau, Tools.luau, PickaxeJuice.luau, card art and Gemkin data are untouched.

## Target 1 — collect every card lane string from real code

Added `scripts/test/card_text_audit.py`. It reads the real Luau source (not a doc) and collects **431 player-visible strings**:

- **43 girls** from `Roster.luau` ROWS: names, ability names, full ability sentences, families, rarities, roles, levels and rank letters; **43 heritage labels** from COLOURS.
- **5 rarity names** (`Roster.tiers`: Prism, Radiant, Lustrous, Polished, Rough) and rank letters S, A, B, C, D.
- **6 family names** (Ember, Tide, Verdant, Gale, Umbra, Radiant), **6 role words** (cutter, guard, hauler, healer, scout, light-bearer), **6 zone names** (Wellmouth street, Wellmouth plaza, Cutting House bench, Mine mouth, Bottom of the mine, Great Tree route).
- **Stat words and lines** from `CardArt.luau`: `LV n - BOND p%`, compact `LV n - p%` / `Ln p%`, locked `LV ? - BOND ?%` and `LOCKED`.
- **Button and fixed screen labels** from code: `YOUR CARDS`, `tap a card to flip`, `0 / 43 met`, `CARD`, `CARD - NOT MET`, `CLOSE` (`CloseButton.luau`), `Party` (`HudLayout.displayName("PARTY")`), `New card`, `New card: Name  -  tap`, `New card: ?  -  tap`, `her card is yours  -  tap to skip`, tier and family filter labels and headers, detail titles, facts lines, heritage lines and find prompt `Take Name - S Prism`.
- **Locked / not met states**: `NOT MET`, `LOCKED`, `HIDDEN`, `CARD - NOT MET`, `? ? ?`, `?`, `LV ? - BOND ?%`, zone hint and `Unknown girl`.
- **Fallback lines**: `No ability recorded.`, `Ability`, `Unknown girl`, `?`.
- **Error-ish lines** from `GirlCards.luau`: `No player.`, `A party needs at least one girl.`, `Only a card.`, `No such girl.`, `You have not met her yet.`, `Cards state failed.`, `Cards party failed.`, `Cards mode failed.`, `Cards already started.`.
- **43 look sentences**, computed from real Roster look data (name, role, rarity, hair, skin, cloth, family), not from a doc. All 43 are unique. The 43 look sentences are not drawn on the phone; they are artist contract lines. They are listed in `docs/CARD-TEXT-AUDIT.md`.
- Console print tags `[CardArt]`, `[Cards]`, `[Find]`, `[Ground]` are collected separately as developer console lines, not player screen strings.

## Target 2 — faults found and fixed in lane

The audit checks spelling, placeholder/debug words, Roster data match, mixed style and nil/empty screen states. Full tables are in `docs/CARD-TEXT-AUDIT.md`.

| Class | Result | Found and fixed |
|---|---|---|
| Spelling | PASS | 0 misspellings in 431 visible strings. Checker is case-safe and flags `recieve` and `teh`. |
| Placeholder / debug | PASS | 0 debug words, raw `%s`/`%d`/`%%`, `nil`, `NaN`, `inf`, `true`/`false` on screen. Deliberate locked marks `?`, `? ? ?`, `LOCKED`, `HIDDEN` stay for locked cards. |
| Roster data match | PASS | 0 mismatches. All 43 names, families, rarities, roles, ability names/sentences and look sentences agree with `Roster.luau`. |
| Mixed style plain labels | FIXED | Zone names `mine mouth` and `bottom of the mine` started lower case -> `Mine mouth` and `Bottom of the mine`. Five `Mixed, Black and white` heritage labels -> `Mixed, Black and White`. Status line `Cards already started` -> `Cards already started.` |
| Nil or empty | FIXED | A missing, blank or whitespace `ability` gave a **blank page ability pill** (`abilityParts` returned `""`; whitespace gave `?`), while the face helper had `Ability` and the sentence had `No ability recorded.`. Now card face and page pill show `Ability` and the sentence shows `No ability recorded.`. `FindTruth.luau` world label printed `f.rarity or ""`, which left a trailing space when rarity was nil; now falls back to `?` like rank. |
| 320 px fit | PASS | 922 fit rows at 320 px, 0 clipped. All single-line strings fit at the size they are drawn. 18 of 43 ability sentences wrap to 2 lines inside the 219.8 x 95.2 px page box; none clip. 43 look sentences are not drawn on the phone (N/A). |

Taste calls left for Arslan (no change made, one line recommendation each in `docs/CARD-TEXT-AUDIT.md`): rarity case on face vs page; role lower case in facts line; compact stat drops `BOND` on the face; lower-case hints vs upper-case buttons; single-dash find prompt vs two-space dash elsewhere; locked marks vs word fallbacks; heritage wording (`White, Irish pale`).

## Target 3 — 320 px fit

`card_text_audit.py` uses the documented conservative BuilderSans estimate already used by card fit tests (`card_pass45_pin.text_width`: narrow 3.1, wide 8.8, upper 7.0, space/dash 3.4, other 5.6 units at 12 px, x1.06 bold; same +0.5 px tolerance as `CardArt`). View is 320 px wide; detail page is 268 x 280 px; card face is 132 x 200 px; box widths come from `CardArt.luau` and `GirlCardsClient.luau`.

Worst real strings at 320 px:

| Check | Width px | Box px | Result |
|---|---:|---:|---|
| Card face name `Rook Halloway` (auto 13 px) | 81.9 | 84.0 | fits |
| Page facts `Radiant  -  light-bearer  -  Lustrous` | 205.2 | 219.8 | fits |
| Card face ability `Hearth Guard` | 83.5 | 108.0 | fits |
| Locked zone `Cutting House bench` | 118.6 | 132.0 | fits |
| Find prompt `Take Rook Halloway - B Lustrous` | 202.9 | 240.0 | fits |
| Reveal chip `New card: Rook Halloway  -  tap` | 194.2 | 220.0 | fits |
| Cinema name `ROOK HALLOWAY` at 23 px bold | 180.6 | 288.0 | fits |
| Detail title `CARD - Rook Halloway` | 115.4 | 166.0 | fits |
| Ability sentence max (2 wrapped lines) | 2 x 16.8 = 33.6 high | 95.2 high | wraps 2 lines, no clip |

The full per-string table (922 rows) and the wrap list (18 girls: sable, orla, ines, brannoc, ysolde, corin, wrenna, cass, nell, ode, rook, mira, lune, pip, tove, mica, tavi, wren) are in `docs/CARD-TEXT-AUDIT.md`. **clipped: 0.**

## Target 4 — `docs/CARD-TEXT-AUDIT.md`

Generated from real code with `python3 scripts/test/card_text_audit.py --write`. It has a table for each problem class (Spelling, Placeholder or debug word, Roster data match, Mixed style, Nil or empty, 320 px fit), a table of every measured string, the 43 look sentence table, the **Fixes done in lane** table, and **Taste calls for Arslan** with a one line recommendation each.

## Files changed in lane

- `projects/hidden-gems-beta/src/shared/CardArt.luau` and `projects/hidden-gems/Shared/CardArt.luau` (byte-identical): face ability `?` -> `Ability`; page ability pill blank/`?` -> `Ability`.
- `projects/hidden-gems-beta/src/shared/Roster.luau` and `projects/hidden-gems/Shared/Roster.luau` (byte-identical): zone labels `Mine mouth`, `Bottom of the mine`; five heritage labels `Mixed, Black and White`.
- `projects/hidden-gems-beta/src/server/FindTruth.luau` and `projects/hidden-gems/Server/FindTruth.luau` (byte-identical): world label rarity fallback `?`.
- `projects/hidden-gems-beta/src/server/GirlCards.luau` and `projects/hidden-gems/Server/GirlCards.luau` (byte-identical): `Cards already started.`.
- `scripts/test/card_text_audit.py`, `scripts/test/card_pass79_pin.py`, `scripts/test/test_card_pass79_round01..20.py`, `docs/CARD-TEXT-AUDIT.md`, `docs/CARD-AUDIT-PASS79.md`.
- Old tests aligned with the plain label fixes: `test_card_pass52_round02.py`, `test_card_pass53_round02.py` (zone names), `test_card_pass65_round10.py` (FindTruth rarity fallback). `docs/CARD-AUDIT-PASS69.md` gets the current lane string count 2844.

No layout, size, colour or font edit was made. No real art file was added.

## Checks and captures

- 20 fail-first rounds ran on clean base before any pass 79 artifact existed: `captures/card-audit-pass79/fail-first.log` `Ran 20 tests FAILED (failures=19, errors=1)` (round 14 hit the missing doc before its assertion).
- Focused pass 79 tests 20 OK: `captures/card-audit-pass79/focused.log`.
- Card suite passes after close-out: `captures/card-audit-pass79/card-suite.log`.
- Audit captures: `audit.log` (`431 visible strings, 43 girls, 922 fit rows, 18 wrapped ability sentences, 0 clipped, 0 faults`), `audit.json`, `audit-write.log`.
- `proof_ledger --check` clean; `queue_check.py` `QUEUE OK`; status `CARD LANE STATUS: OK`; count mirror updated with the 20 new tests (11218 before any fresh origin merge).
- 20 TEST ONLY ledger rows, queue, handoff, where, current, count mirror and Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md` close the pass.

## Outside-lane notes (reported only, not changed)

- `Save.hydrate` rejects non-table cards.
- `HG_TalkOpen` has no writer.
- HUD toast 16 against server 14; server 14 is right.

## Owner items

- Taste calls for Arslan are listed in `docs/CARD-TEXT-AUDIT.md` with a one line recommendation each; no taste change was made.
- The 21 missing girls still need real Roblox image ids in `docs/CARD-ART-UPLOAD.md`; do not invent an id.
- TahaLaptop Studio Play checks are still owed: full card lane, Great Tree route/death/travel, card page overlay and older phone checks.

## Fresh origin check before push

Origin `1eeb1d148` (NPC audit pass 67) merged keeping both sides in `301fad246`. Conflicting board, README, handoff, current, queue and progress checks kept both sides; merged count mirror `11238` Python tests (origin 11218 + 20 pass 79). Focused pass 79 20 OK; proof ledger clean; `QUEUE OK`; `CARD LANE STATUS: OK` 8/8 pairs SAME, count mirror OK. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
