# Card Audit Pass 75 — artist art contract and dropped-art checker

Base: `8a3c46632` (Card Audit Pass 74). Fresh origin `dc9a9d3d7` (NPC pass 64) merged keeping both sides in `731d8ba9a` before push. Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their lane tests and docs. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source behaviour changed. Boofy's 13 read-only HUD files, Pickaxe.luau, Tools.luau, PickaxeJuice.luau, card art, Gemkin data, movement and mine are untouched. Nothing was added under `assets/card-art` in the repo.

## Target 1 — art contract written for the artist

Added `docs/CARD-ART-CONTRACT.md`. It is one short plain-word doc with one table row for each of the 43 girls. Each row gives:
- the exact file name (`<girl id>.jpg`);
- the folder path (`projects/hidden-gems-beta/assets/card-art/`);
- the accepted format: JPEG only (`.jpg`);
- the ideal size and aspect: 132 x 200 pixels, portrait, 33:50 (0.66), the same shape as the 132 x 200 card;
- the largest file accepted: 512 KB;
- one plain sentence about her look, built from her roster hair, skin, cloth, family, role and rarity.

Check: `python3 -m unittest scripts/test/test_card_pass75_round01.py` through `round05.py` check all 43 rows against the roster and the source art paths.

## Target 2 — dropped-art checker

Added `scripts/test/card_art_check.py`. Point it at a folder of dropped art:

`python3 scripts/test/card_art_check.py <folder>`

It reads the folder only and writes nothing. It reports:
- `MISSING <girl>.jpg` for every missing girl id;
- `WRONG NAME <file>` for any file that is not one of the 43 exact `<girl>.jpg` names;
- `WRONG ASPECT <file>` when the JPEG is not 33:50 (0.66);
- `WRONG SIZE <file>` when the JPEG is not exactly 132 x 200;
- `TOO LARGE <file>` when the file is over 512 KB;
- `NOT IMAGE <file>` when the file is not a structurally valid real JPEG (for example text renamed `.jpg` or a truncated JPEG);
- `OK <file>: 132 x 200` for each perfect file.

It ends with one summary line: `CARD ART CHECK: OK - 43/43 files ready` or `CARD ART CHECK: FAIL - ...`. Exit code 0 is OK, 1 is FAIL.

## Target 3 — scratch folder proof in /tmp

Proof ran only on scratch folders under `/tmp`, never on `assets/card-art` in the repo. The repo folder still holds only its original `README.txt`.

Mixed scratch folder `/tmp/card-art-pass75-scratch` held perfect 132 x 200 JPEGs, a wrong file name, a wrong aspect, a wrong size, a corrupt text file, a truncated JPEG and the remaining missing ids. Real output (`captures/card-audit-pass75/scratch.log`):

```
WRONG NAME orla_art.jpg: expected one of the 43 girl file names like sable.jpg
OK sable.jpg: 132 x 200
MISSING orla.jpg: no file for girl id orla
WRONG ASPECT ines.jpg: 200 x 200, need 33:50 (0.66)
WRONG SIZE ines.jpg: 200 x 200, need 132 x 200
MISSING brannoc.jpg: no file for girl id brannoc
WRONG SIZE ysolde.jpg: 264 x 400, need 132 x 200
MISSING corin.jpg: no file for girl id corin
MISSING wrenna.jpg: no file for girl id wrenna
MISSING cass.jpg: no file for girl id cass
MISSING nell.jpg: no file for girl id nell
MISSING ode.jpg: no file for girl id ode
MISSING tamsin.jpg: no file for girl id tamsin
MISSING rook.jpg: no file for girl id rook
MISSING mira.jpg: no file for girl id mira
MISSING pippa.jpg: no file for girl id pippa
MISSING bess.jpg: no file for girl id bess
MISSING ivo.jpg: no file for girl id ivo
MISSING lune.jpg: no file for girl id lune
MISSING sera.jpg: no file for girl id sera
MISSING odile.jpg: no file for girl id odile
MISSING fen.jpg: no file for girl id fen
MISSING greta.jpg: no file for girl id greta
MISSING pip.jpg: no file for girl id pip
OK anwe.jpg: 132 x 200
MISSING dora.jpg: no file for girl id dora
MISSING tove.jpg: no file for girl id tove
OK mica.jpg: 132 x 200
MISSING tavi.jpg: no file for girl id tavi
MISSING hild.jpg: no file for girl id hild
MISSING mara.jpg: no file for girl id mara
MISSING nan.jpg: no file for girl id nan
MISSING tobit.jpg: no file for girl id tobit
MISSING elska.jpg: no file for girl id elska
MISSING wren.jpg: no file for girl id wren
NOT IMAGE kit.jpg: not a JPEG file
MISSING sook.jpg: no file for girl id sook
NOT IMAGE bree.jpg: bad JPEG segment length
MISSING coby.jpg: no file for girl id coby
MISSING lyn.jpg: no file for girl id lyn
MISSING peg.jpg: no file for girl id peg
MISSING letty.jpg: no file for girl id letty
MISSING ria.jpg: no file for girl id ria
MISSING june.jpg: no file for girl id june
MISSING ede.jpg: no file for girl id ede
CARD ART CHECK: FAIL - 40 of 43 not ready: 36 missing, 1 wrong name, 1 wrong aspect, 2 wrong size, 2 not image
```

Each case was reported as expected: perfect files as `OK`; wrong name `orla_art.jpg` as `WRONG NAME`; wrong aspect `ines.jpg` (200 x 200) as `WRONG ASPECT` and `WRONG SIZE`; wrong size `ysolde.jpg` (264 x 400, right aspect) as `WRONG SIZE` only; corrupt `kit.jpg` and truncated `bree.jpg` as `NOT IMAGE`; and the missing girl ids as `MISSING`. Summary: `CARD ART CHECK: FAIL`.

A full folder of 43 perfect 132 x 200 JPEGs under `/tmp/card-art-pass75-perfect` passed (`captures/card-audit-pass75/perfect.log`):

```
OK ria.jpg: 132 x 200
OK june.jpg: 132 x 200
OK ede.jpg: 132 x 200
CARD ART CHECK: OK - 43/43 files ready
```

## Target 4 — command and contract in handoff, current docs and lane status

The exact command `python3 scripts/test/card_art_check.py <folder>` and the contract path `docs/CARD-ART-CONTRACT.md` are written into `docs/BUCK-HANDOFF.md` and `docs/CURRENT-STATE.md`.

The card lane status command `python3 scripts/test/card_lane_status.py` now prints the art contract path and checker command next to its status lines:

```
ART CONTRACT: docs/CARD-ART-CONTRACT.md - check dropped art with: python3 scripts/test/card_art_check.py <folder>
```

So pBuf and Arslan find the lane status, the contract and the checker in one place.

## Outside-lane notes reported only

- `Save.hydrate` non-table cards: reported only, no edit outside lane.
- `HG_TalkOpen` has no writer: reported only, no source edit outside lane.
- HUD toast count is 16 against server 14, where server 14 is right: reported only, no edit outside lane.

## Proof and close-out

- 20 fail-first rounds ran on clean base `8a3c46632` and all failed before pass 75 artifacts existed (`captures/card-audit-pass75/fail-first.log`, `failures=20`).
- Focused pass 75 tests: 20 OK. Full card suite: see captures. Count mirror 10958 after the fresh origin merge.
- Scratch proof logs and checker output: `captures/card-audit-pass75/scratch.log`, `captures/card-audit-pass75/perfect.log`.
- 20 TEST ONLY ledger rows, proof ledger check, queue check, board heading and count mirror handled in the close-out. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
