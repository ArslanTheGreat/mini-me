# Card Audit Pass 78 — upload fill-in sheet, ids apply script, coverage check and status

Base: `448b3c380` (Card Audit Pass 77). Artifact commit `47b6f32ef`. Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround, Roster and their lane tests and docs. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. Boofy's 13 read-only HUD files, Pickaxe.luau, Tools.luau, PickaxeJuice.luau, card art and Gemkin data are untouched. No id was invented and no real art file was added.

## Target 1 — upload fill-in sheet `docs/CARD-ART-UPLOAD.md`

Added `docs/CARD-ART-UPLOAD.md`. One table row per girl (43 rows), sorted with the **21 missing girls first**, then the 22 girls that already have an id. Each row has:
- girl id;
- exact file name she needs (`<girl>.jpg`);
- current id in `CardArtIds.luau`, or `none`;
- a blank column for the id Arslan gets back from Roblox.

The top line gives the order: do the 21 girls with none first, one upload at a time; fill the blank column with the Roblox image id in digits only (no `rbxassetid://` prefix); do not invent an id. The blank column starts empty for all 43 rows. Existing ids match `CardArtIds.luau`; the BETA and map `CardArtIds.luau` copies match (22 ids each).

## Target 2 — ids apply script `scripts/test/card_art_ids_apply.py`

Added `scripts/test/card_art_ids_apply.py`. It takes the filled sheet:
- Dry run is the default and writes nothing. It prints `WOULD SET <girl> = "<id>"` for each changed id and `SAME <girl> = "<id>"` for each existing id, then `CARD ART IDS APPLY: DRY RUN OK - ...`.
- `--apply` writes the ids into `CardArtIds.luau` in both projects (`projects/hidden-gems-beta/src/shared/CardArtIds.luau` and `projects/hidden-gems/Shared/CardArtIds.luau`) and prints `SET` and `SAME` lines.
- It refuses a blank id for a missing girl (`BLANK`), a non-digit or zero id such as `rbxassetid://123456` (`INVALID`), a duplicate id used by two girls or matching an existing id (`DUPLICATE`), a stale current-id column (`STALE`) or a bad/missing row. Any refusal prints `CARD ART IDS APPLY: FAIL - ...; nothing written` and exits 1 before writing.
- After writing both copies it re-runs the coverage checker and prints `CARD ART IDS CHECK: OK - 43/43 ids present, 0 draw the fallback`. If writing or the final check fails, both files are rolled back to their original bytes and staging files are removed.
- The repo sheet is still blank for the 21 missing girls; no id is invented here. All apply tests use `/tmp` copies of `CardArtIds.luau` with scratch filled sheets.

Commands, check then apply then verify:
1. Check coverage: `python3 scripts/test/card_art_ids_check.py`
2. Dry run: `python3 scripts/test/card_art_ids_apply.py <sheet>`
3. Apply: `python3 scripts/test/card_art_ids_apply.py <sheet> --apply`
4. Verify: `python3 scripts/test/card_art_ids_check.py`

## Target 3 — coverage checker `scripts/test/card_art_ids_check.py`

Added `scripts/test/card_art_ids_check.py`. It lists every girl:
- `NO ID <girl>: <girl>.jpg has no id -> CardArt.hasPicture=false, artMode=drawn, the drawn card is shown with no error (error=None)` for each of the 21 girls with no id;
- `HAS ID <girl> = <id>` for each of the 22 girls with an id;
- summary `FALLBACK: 21 girls with no id draw the drawn card with no error.` and `CARD ART IDS CHECK: OK - 22/43 ids present, 21 draw the fallback`.
It fails (`CARD ART IDS CHECK: FAIL`) on duplicate ids, invalid ids or differing BETA/map copies. It reads files only and writes nothing.

Fallback proof on scratch copy `/tmp/card-art-pass78-scratch` (copies of real `CardArt.luau`, `CardArtIds.luau`, `Roster.luau` in both projects; no repo edit):
- Coverage checker on the scratch `CardArtIds.luau` prints `NO ID sable` and `FALLBACK ... no error`.
- Real `CardArt.luau` from the scratch copy ran under Luau 0.751 with a headless Roblox shim for `sable` (no id): `sable hasPicture=false`, `sable artMode=drawn`, `sable artImage=""`, `pcall ok=true error=nil`, `FALLBACK PROOF OK`. `mica` with an id stayed `hasPicture=true artMode=picture`. Capture: `captures/card-audit-pass78/fallback-proof.log`.

## Target 4 — lane status line with both numbers

Updated `scripts/test/card_lane_status.py`. `art_files_line` now reads both the art folders and `CardArtIds.luau` and prints:
- `ART FILES 0/43, IDS 22/43 - art files NOT present yet (BETA 0/43, map 0/43); ids 22/43 present, 21 draw the fallback` on the current repo;
- `ART FILES 43/43, IDS 22/43` when all 43 files are present in both folders and 22 ids exist;
- `IDS 43/43` when all 43 ids exist.
The count uses valid positive digit ids for the 43 roster girls.

## Checks

- 20 fail-first rounds failed first (`captures/card-audit-pass78/fail-first.log`: `Ran 20 tests FAILED (failures=11, errors=8)` because the sheet, scripts, coverage output, fallback capture, status line and docs did not exist yet).
- Focused pass 78 20 OK (`captures/card-audit-pass78/focused.log`); card suite passed with no failures (see `captures/card-audit-pass78/card-suite.log`).
- `proof_ledger --check` clean; `queue_check.py` `QUEUE OK`; count mirror updated with the 20 new tests (11138 before any fresh origin merge).
- Captures `captures/card-audit-pass78/`: `upload.log`, `apply-dry.log`, `apply.log`, `coverage.log`, `fallback-proof.log`, `status.log`, `fail-first.log`, `focused.log`, `proof-ledger.log`, `queue.log`, `merge-heading.log`, README.
- 20 TEST ONLY ledger rows, queue, handoff, where, current, count mirror and Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md` close the pass. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Outside-lane notes (reported only, not changed)

- Save.hydrate rejects non-table cards.
- HG_TalkOpen has no writer.
- HUD toast 16 against server 14; server 14 is right.

## Owner items

- Fill `docs/CARD-ART-UPLOAD.md` with real Roblox image ids for the 21 missing girls and run the commands above. Do not invent an id.
- TahaLaptop Studio Play checks are still owed: full card lane, Great Tree route/death/travel, card page overlay and older phone checks.

Fresh origin check before push: origin `792050200` merged keeping both sides in `9718963c4`; merged count mirror 11178 Python tests; focused pass 78 20 OK, card suite 1707 OK (skipped=34), proof ledger clean, QUEUE OK, status ART FILES 0/43, IDS 22/43.

Second fresh origin check before push: origin `5ce298add` (map audit pass 69) merged keeping both sides in `edeaa8a27`; final count mirror 11198 Python tests; focused pass 78 20 OK, proof ledger clean, QUEUE OK, status ART FILES 0/43, IDS 22/43.
