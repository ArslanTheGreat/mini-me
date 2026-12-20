# Pickaxe Feel Parse Audit - Pass 113

**TEST ONLY.** 0 Studio Play frames, no Studio writes, no save, no publish. Boofy's HUD files untouched, mine files untouched, and no player source, protected file, card art, Gemkin data or ladder changed. This is a read-only audit plus this doc and its tests.

A script that does not parse is a dead script in Studio. When the parser returns a syntax error, the file will not load, so every feature in that file is off. This audit walks every `.luau` file in the beta project (`projects/hidden-gems-beta`) and the map project (`projects/hidden-gems`), runs the real `luau-analyze` parser on each file, and saves the full per-file list to `captures/pickaxe-feel-pass113/luau-parse-audit.log`.

## How to run

```bash
python3 scripts/test/luau_parse_audit.py
```

- Tool: `scripts/test/luau_parse_audit.py` (stdlib Python, uses `.tools/luau-analyze` or `luau-analyze` / `luau-lsp` on PATH).
- Log: `captures/pickaxe-feel-pass113/luau-parse-audit.log` (default `--log` path).
- Exit code: 0 when all checked files parse, 1 when any file fails, 2 when no parser is installed.
- Result: **553 files** walked, **548 clean**, **5 failing**, **0 skipped** (`SUMMARY total=553 checked=553 clean=548 failing=5 skipped=0 parser=luau-analyze`).

This doc gives three lists: clean files with a count, faults fixed in this pass, and faults left for the owner. The capture log holds the full 553-line per-file list.

## Clean files (548)

**548 clean files in all**: **231 clean files in `projects/hidden-gems-beta`** and **317 clean files in `projects/hidden-gems`**. Each clean file has a `CLEAN <path>` line in the capture log.

| Project and folder | Clean files |
| --- | ---: |
| `projects/hidden-gems-beta/extracted/village` | 42 |
| `projects/hidden-gems-beta/scripts/rig` | 3 |
| `projects/hidden-gems-beta/src/client` | 46 |
| `projects/hidden-gems-beta/src/server` | 74 |
| `projects/hidden-gems-beta/src/shared` | 43 |
| `projects/hidden-gems-beta/src/starter` | 1 |
| `projects/hidden-gems-beta/tests` | 3 |
| `projects/hidden-gems-beta/tools/probe` | 19 |
| `projects/hidden-gems/Client` | 54 |
| `projects/hidden-gems/Server` | 87 |
| `projects/hidden-gems/Shared` | 43 |
| `projects/hidden-gems/assets` | 1 |
| `projects/hidden-gems/src` | 98 |
| `projects/hidden-gems/tests` | 34 |
| **Total** | **548** |

All 5 failing files are in the two client folders: 3 in `projects/hidden-gems-beta/src/client` and 2 in `projects/hidden-gems/Client`. Every other folder is fully clean.

## Faults fixed in this pass (0)

**No fault was fixed in this pass, so there is no before or after and no parse fix was made.** No parse fix was needed inside my authority: all 5 faults are in movement files, and movement is closed for this pass. Movement files stay not edited.

Do not change behaviour is the rule for any parse fix: a parse fix may only make the file load and keep the logic the same. No player source or behaviour changed in this pass.

## Faults left for the owner (5)

All 5 faults are in movement files. They stay **not edited** and **need a movement decision** from the owner before any movement file is touched. Each one stops the whole file from loading until fixed. The exact locations are line 226 in both `FootIK.luau` copies, line 50 in both `Locomotion.luau` copies, and line 611 in beta `PlayerMoves.luau`.

| File | Line | What is wrong | Owner action |
| --- | ---: | --- | --- |
| `projects/hidden-gems-beta/src/client/FootIK.luau` | 226 | `Expected <eof>, got 'end'` - one extra `end` at the end of a function block | Movement decision needed; parse fix only, do not change foot planting logic |
| `projects/hidden-gems-beta/src/client/Locomotion.luau` | 50 | `Expected 'then' when parsing if then else expression, got ')'` - `if ... and ... or ...` is used without `then ... else` | Movement decision needed; parse fix only, do not change state logic |
| `projects/hidden-gems-beta/src/client/PlayerMoves.luau` | 611 | `Expected <eof>, got 'end'` - one extra `end` at the end of a function block | Movement decision needed; parse fix only, do not change sprint, climb or vault logic |
| `projects/hidden-gems/Client/FootIK.luau` | 226 | Same `Expected <eof>, got 'end'` as the beta copy | Movement decision needed; keep map and beta copies in step |
| `projects/hidden-gems/Client/Locomotion.luau` | 50 | Same `if then else expression` error as the beta copy | Movement decision needed; keep map and beta copies in step |

`projects/hidden-gems/Client/PlayerMoves.luau` is clean; only the beta copy has the extra `end`.

## False alarms

There is no false alarm from a data table or a Studio-only script in this scan: no file that failed is in either class. The audit skipped 0 files (`skipped=0`), so every file in the two trees is either clean or a real parse fault.

If such a false alarm appears later, `scripts/test/luau_parse_audit.py` skips that class instead of counting it as a fault. The skip rule is explicit:

- A data table file has `--!data-table` in its first line or ends in `.data.luau`; it is reported as `SKIP:data-table` and not parsed.
- A Studio-only script has `--!studio-only` in its first line or ends in `.studio.luau`; it is reported as `SKIP:studio-only` and not parsed.
- The generated `AssetForgeData*.luau` modules are real Luau modules and parse clean, so they stay in the clean list. The Lune helper `projects/hidden-gems/assets/original/pickaxe-swing/rbxmx-to-rbxm.luau` also parses clean and stays in the clean list.

## Scope and guards

- No player source, protected file, card art, Gemkin data or ladder changed. No behaviour changed.
- Boofy's HUD files untouched. Read-only HUD hashes in `docs/HUD-READONLY-HASHES.json` match.
- Movement files `FootIK.luau`, `Locomotion.luau` and `PlayerMoves.luau` not edited; reported only.
- Mine files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish.

## Close-out

Pass 113 is TEST ONLY: audit script, tests, captures, doc and close-out only. `proof_ledger.py --check` passes. `queue_check` passes (`QUEUE OK`). Count mirror is 11258. 20 `pickaxe feel pass 113` TEST ONLY ledger rows.

- Fail-first: `Ran 20 tests in 0.004s FAILED (failures=20)` in `captures/pickaxe-feel-pass113/logs/fail-first.txt`.
- After audit, doc and links: `Ran 20 tests in 0.504s OK` in `captures/pickaxe-feel-pass113/logs/tests.txt`.
- Full audit log: `captures/pickaxe-feel-pass113/luau-parse-audit.log`: `SUMMARY total=553 checked=553 clean=548 failing=5 skipped=0 parser=luau-analyze`.
- Close-out commit `63f25d8c8`. Merged fresh origin main before push, keeping both sides; final count mirror is updated in the merge note below.
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source, protected file, card art, Gemkin data or ladder changed. Boofy's HUD files untouched. Movement files untouched.


## Merge note

Merged fresh origin main (card audit pass 77 and NPC audit pass 66) into pickaxe feel pass 113 keeping both sides: board headings, handoff, current state and where-we-are are the union, progress checks deduped, README refreshed by `maintain.py --write --tests 11158`. The 553 `.luau` files and audit results are unchanged: 548 clean, 5 movement faults, 0 skipped. Count mirror after merge is 11158.
