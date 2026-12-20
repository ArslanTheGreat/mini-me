# Card Audit Pass 76 — hardening the art drop-in for Windows

Base: `ecb67e624` (Card Audit Pass 75). Fresh origin `8070a91c3` (pickaxe feel pass 110) merged keeping both sides in `36a87cef2` before push. Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their lane tests and docs. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. Boofy's 13 read-only HUD files, Pickaxe.luau, Tools.luau, PickaxeJuice.luau, card art, Gemkin data, movement and mine are untouched. Nothing was added under `assets/card-art` in the repo.

## Target 1 — case and duplicate names on Windows

Updated `scripts/test/card_art_check.py`. On Windows two names that differ only by case are the same file, so the checker now compares file names without case:
- A wrong-case name gives `WRONG CASE <name>: must be exactly <lowercase name> (lower case)` and fails the check.
- Two names that differ only by case give `DUPLICATE CASE <first> and <second>: same girl id on Windows; keep only <lowercase name>` and fail the check.
- Only the exact lowercase `<girl>.jpg` name is counted as a girl file and gives `OK`. An uppercase duplicate is never counted twice.
- Wrong-case extension (for example `mica.JPG`) is also caught and told the exact lowercase name.

Scratch proof on `/tmp/card-art-pass76-scratch` with both `mica.jpg` and `Mica.jpg` present (`captures/card-audit-pass76/scratch.log`):

```
DUPLICATE CASE Mica.jpg and mica.jpg: same girl id on Windows; keep only mica.jpg
WRONG CASE Mica.jpg: must be exactly mica.jpg (lower case)
OK sable.jpg: 132 x 200
OK orla.jpg: 132 x 200
OK ines.jpg: 132 x 200
OK mica.jpg: 132 x 200
CARD ART CHECK: FAIL - 39 of 43 not ready: 39 missing, 1 wrong case, 1 duplicate case
```

The mixed folder also held `thumbs.db`, `.DS_Store`, `notes.txt` and `mica.png`; none of them was reported. Summary: `CARD ART CHECK: FAIL` because of the wrong-case duplicate and the missing girls.

## Target 2 — extra files in the folder

The checker now ignores every file that is not a `.jpg` name (case does not matter for the extension check). A `thumbs.db`, `.DS_Store`, `.png` next to a `.jpg`, or a stray `notes.txt` does not fail the check and is not counted as a girl file. Only the 43 exact named jpg files count.

Proof on `/tmp/card-art-pass76-extras-ok` held all 43 perfect files plus `thumbs.db`, `.DS_Store`, `notes.txt` and `mica.png` (47 files in the folder). Result (`captures/card-audit-pass76/extras-ok.log`): `CARD ART CHECK: OK - 43/43 files ready`, with no `WRONG NAME` line. A missing `mica.jpg` stays `MISSING` even when `mica.png` and `notes.txt` are there.

## Target 3 — contract numbers against the real CardArt constants

Added `CardArt.ART_MAX_BYTES = 512 * 1024` to both `projects/hidden-gems-beta/src/shared/CardArt.luau` and `projects/hidden-gems/Shared/CardArt.luau`; the two copies are byte-identical. The real constants are now `CardArt.W = 132`, `CardArt.H = 200` and `CardArt.ART_MAX_BYTES = 524288` (512 KB).

The checker reads these three values from `CardArt.luau` through `load_limits()`, so it uses the lane source and not a second copy of the numbers. The contract's 132 x 200 size, 33:50 (0.66) aspect and 512 KB limit match the constants, and all 43 contract rows use the same values (`captures/card-audit-pass76/constants.log`):

```
CardArt.W = 132
CardArt.H = 200
CardArt.ART_MAX_BYTES = 524288 = 512 KB
Aspect = 33:50 (0.66)
Contract rows = 43 sizes ['132 x 200 px'] aspects ['33:50 (0.66)'] max ['512 KB']
Match = True
```

## Target 4 — look sentences

Target 4 already correct. Check run: compared all 43 contract look lines with the real roster look data (name, role, rarity, hair colour and style, skin, cloth and family) and counted unique sentences (`captures/card-audit-pass76/look.log`):

```
look rows = 43
look rows matching roster look data = 43 of 43
unique look sentences = 43 of 43
```

Every one of the 43 look sentences matches the roster look data, and no two girls share the same sentence. No contract look edit was needed.

## Outside-lane notes reported only

- `Save.hydrate` non-table cards: reported only, no edit outside lane.
- `HG_TalkOpen` has no writer: reported only, no source edit outside lane.
- HUD toast count is 16 against server 14, where server 14 is right: reported only, no edit outside lane.

## Proof and close-out

- 20 fail-first rounds ran on clean base `ecb67e624` and all failed before pass 76 artifacts existed (`captures/card-audit-pass76/fail-first.log`, `failures=20`).
- Focused pass 76 tests: 20 OK. Card suite: see `captures/card-audit-pass76/card-suite.log`. Count mirror 10998 after the fresh origin merge.
- Captures: `scratch.log`, `extras-ok.log`, `constants.log`, `look.log` in `captures/card-audit-pass76/`.
- 20 TEST ONLY ledger rows, proof ledger check, queue check, board heading and count mirror handled in the close-out. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
