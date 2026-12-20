# Card Audit Pass 80 - seven card text taste calls in Arslan's one decisions page

Base: `42362e9e3` (Card Audit Pass 79). Artifact commit `5e1d12243`. Docs only: no player source, no layout, size, colour or font change, no art. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, card art and Gemkin data are untouched.

## Target 1 - seven card text calls appended to `docs/OWNER-DECISIONS.md`

Appended rows 17 to 23 after row 16 SHAPE. Existing rows 1 to 16 keep their numbers and text.

| Row | Label | Class | What it asks |
|---:|---|---|---|
| 17 | TEXT-CASE | Taste, can wait | Rarity is upper case on the card face (`PRISM`, `LUSTROUS`) and title case on the page (`Prism`, `Lustrous`). |
| 18 | TEXT-ROLE | Plain fault fix, no decision needed, fixed | Page facts line `Umbra  -  light-bearer  -  Prism`: role is lower case beside title-case family and rarity. |
| 19 | TEXT-BOND | Taste, can wait | Card face can show `LV 3 - 50%` without the word BOND; the page shows `LV 3 - BOND 50%`. |
| 20 | TEXT-HINT | Taste, can wait | Hints stay sentence case (`tap a card to flip`) while buttons and titles are upper case (`YOUR CARDS`, `CLOSE`). |
| 21 | TEXT-DASH | Plain fault fix, no decision needed, fixed | Find prompt `Take Name - S Prism` has a single-space dash; the rest of the lane uses the two-space dash `  -  `. |
| 22 | TEXT-PLACE | Plain fault fix, no decision needed, fixed | Locked cards use marks (`? ? ?`, `?`, `LOCKED`, `HIDDEN`) and missing data uses words (`Unknown girl`, `No ability recorded.`, `Ability`). |
| 23 | TEXT-HERIT | Taste, can wait | Heritage labels include `White, Irish pale`, `White, pale` and `Mixed, Black and White`. |

Each row has the same fields as rows 1 to 16: **Question**, **Options**, **Real numbers** with the real code strings, **If we do nothing**, and **Recommendation** with one answer.

## Target 2 - one-screen summary updated

- Total decisions: **23** (16 old + 7 card text; 20 need an answer, 3 marked no decision needed, fixed).
- Plain fault fixes: **15** (12 old open + 3 card text fixed).
- Taste choices: **8** (4 old + 4 new card text).
- Open decisions needing an answer: **20**.
- Block work now (12): unchanged old labels.
- Can wait (8): ART, SPACING, AWARD, SHAPE, TEXT-CASE, TEXT-BOND, TEXT-HINT, TEXT-HERIT.
- No decision needed, fixed (3): TEXT-ROLE, TEXT-DASH, TEXT-PLACE.
- Fast path is still one line and covers all 23 labels: `CURVE B, GRIP fix, PRINTS quiet, BUILD once, MINE-HIT one, MINE-DRAG fix, MINE-RESET listener, SYNC yes, ART yes, SPACING wait, TOAST 14, GEMKIN clean, SAVE fix, TALK writer, AWARD keep, SHAPE A, TEXT-CASE A, TEXT-BOND A, TEXT-HINT A, TEXT-HERIT A, TEXT-ROLE fixed, TEXT-DASH fixed, TEXT-PLACE fixed`.

## Target 3 - phone-readable contents line

Added one short **Contents:** line at the top that links every label (rows 1 to 23) to its row. Added a matching `<a id="LABEL"></a>` anchor before each of the 23 headings. Existing rows 1 to 16 were not renumbered.

## Target 4 - plain consistency faults settled without guessing taste

Three rows are plain consistency faults, not taste. Each is marked **No decision needed, fixed** and says what was fixed in this decisions page. Because Pass 80 is docs only, no Luau string is edited here; the fixed rule is recorded for the next card lane code pass where code is still different.

- **TEXT-ROLE:** role words settle to title case (`Cutter`, `Guard`, `Hauler`, `Healer`, `Scout`, `Light-bearer`) to match family and rarity in the same facts line.
- **TEXT-DASH:** every card lane line settles to one two-space dash `  -  `; the find prompt is the only single-space outlier.
- **TEXT-PLACE:** rule settled: marks for locked cards (`? ? ?`, `?`, `LOCKED`, `HIDDEN`), words for missing data (`Unknown girl`, `No ability recorded.`, `Ability`). Pass 79 already fixed the blank or nil ability face and page pill to `Ability` and the missing rarity to `?`.

Four card text taste calls stay open for Arslan, each can wait: TEXT-CASE (recommend A keep face upper and page title), TEXT-BOND (recommend A keep BOND on face for levels 1 to 99), TEXT-HINT (recommend A keep sentence-case hints), TEXT-HERIT (recommend A keep current Roster-matched wording).

## Files changed

- `docs/OWNER-DECISIONS.md` (seven rows, contents line, anchors, summary, source note, close-out note).
- `docs/CARD-AUDIT-PASS80.md`, `scripts/test/card_pass80_pin.py`, `scripts/test/test_card_pass80_round01..20.py`.
- Old pass 111 summary tests aligned with the new counts and labels: `test_pickaxe_feel_pass111_round01.py`, `round02.py`, `round03.py`, `round05.py`.
- Close-out docs: `docs/PROOF-LEDGER.md`, `plans/QUEUE-REPO.md`, `docs/BUCK-HANDOFF.md`, `docs/CURRENT-STATE.md`, `docs/WHERE-WE-ARE.md`, `BOARD-BUFFY.md`, `captures/card-audit-pass80/`, count mirror.

## Checks and captures

- 20 fail-first rounds before the decisions page edit: `captures/card-audit-pass80/fail-first.log` `Ran 20 tests FAILED (failures=15, errors=4)`.
- Focused pass 80 after the page edit and close-out: `captures/card-audit-pass80/focused.log` 20 OK.
- Pass 111 decision pack 20 tests re-run: `captures/card-audit-pass80/pass111.log` 20 OK.
- Card suite: `captures/card-audit-pass80/card-suite.log` Ran 1747 tests OK (skipped=34).
- Report, captures, 20 TEST ONLY ledger rows, queue, handoff, where, current, count mirror 11258 at close-out (11298 after the fresh origin merge) and Central-time FROM: BUCK heading close the pass.
- `proof_ledger --check` clean; `queue_check.py` `QUEUE OK`; status count mirror OK.

## Fresh origin check before push

Origin `cdd981a7f` (pickaxe feel pass 114 and NPC audit pass 68) merged keeping both sides in `6e79e6d70`. Conflicting board, README, handoff, current, queue and progress checks kept both sides; merged count mirror `11298` Python tests (origin 11278 + 20 pass 80). Focused pass 80 20 OK; pass 111 pack 20 OK; proof ledger clean; `QUEUE OK`; `CARD LANE STATUS: OK` 8/8 pairs SAME, count mirror OK; mirror and heading tests 7 OK. TEST ONLY, 0 Studio Play frames, docs only.
