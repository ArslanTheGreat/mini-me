# BUCK-HANDOFF - repo-side state for the next model

Updated 2026-12-16 18:25 Chicago (2026-12-17 00:25 UTC). Written by buck (Buffy) so another model can pick up at a save point.

Read first: `BOARD-BUFFY.md` top, `SAVE-LOCK.md` header, `docs/CURRENT-STATE.md`, `docs/PROOF-LEDGER.md`.
BETA place 102583151469622 is saved at **v757** (round 6 close). Published stays **v681**.

## Rules (do not change)

- origin/main is truth.
- Every push posts a FROM: BUCK heading via `scripts/post_heading.py` with topic starting `claim holds;`.
- One Studio owner at a time. Never publish.
- Never overwrite or delete what you did not create.
- Parked chibis and mine stay untouched.
- Tests alone are TEST ONLY. A real match needs Studio Play frames.

## Landed today, 16 Dec 2026 (newest first)

1. Pickaxe Chop Pose Fix Part 2 - `fbddf08a`, `8d25e0e8` (pass 332, TEST ONLY). Wrist and torso twist added. Shoulder pitch +60/-30/-30 and roll -40 unchanged. Elbow -45 and wrist +10 ride in the R6 sample and proof attributes only, because stock R6 has no elbow/wrist joint.
2. LSP Safe Cleanup Batch 3 - `922c7708`.
3. Pickaxe Chop Audit Pass 2 - `cdf8bb39`, `d089e95a` (pass 331, TEST ONLY). R6 rows 7 and 10 still OPEN.
4. Girls Live Audit To Repo - `a2f80096` (new `docs/GIRLS-LIVE-AUDIT.md` only).
5. Feet Planting And Stride Fix - `1418adeb`.
6. Pickaxe Chop Pose Fix - `db177a50` (count sync `735e4c32`).
7. Movement Play proof - `321abb99`.
8. Movement Audit Pass 1 - `ff18a18d`.
9. Sprint Lean report - `258b0fa7` (`docs/SPRINT-LEAN-CONFLICT.md`).
10. Shop Duplicate Fix - `3b0288ff`.
11. R6 blocky body fix - `d27cc07a` (merge `1126387b`).
12. LSP batch 2 - `00394525`.
13. Ore node reconcile - `0c32c275`.
14. Map round 6 saved BETA v757 proof - `3f9c59c1`.
15. LSP batch 1 - `079584d2`.

## Running right now

- Cloud: Movement Audit Pass 2, Map Audit Pass 7 (repo side, TEST ONLY), LSP TypeError Triage Batch 4.
- Laptop Studio (Local Part): real Play re-capture for pickaxe clip 8860 and movement rounds 16 to 20. That Play run started before the Pickaxe Chop Pose Fix Part 2 wrist/twist change landed, so another Play pass may be needed after it.

## Open items needing the owner

- **Sprint lean conflict.** Repo Play says 30-35, handoff says 18-20, Play measured about 15. See `docs/SPRINT-LEAN-CONFLICT.md`. Needs owner call.
- **Live BETA mining wiring bug.** Live Roster has no `.mining` field, so GemkinMine sees zero girls. See `docs/GIRLS-LIVE-AUDIT.md`. Needs owner call on fixing it.
- **Boofy ability authorship unconfirmed.** Only a comment mention in live PlayerMoves line 709.
- **Raw laptop file `girls-live-read.md` not yet in repo.**

## Other open items

- Map round 7 lock is still held by another process (`SAVE-LOCK.md`: PARTNER (Buffy), since 2026-12-17 00:14 UTC). Do not take it.
- Map rounds 8 to 20 to do.
- R6 rows 7 and 10 wait on the Play re-capture.
- These owe real Play/Studio work: Landing Play proof, R6 blocky body Play proof, pickaxe tier meshes Studio placement, ore grade Studio read.

## How to continue

- Check chat status (Freebuff), `BOARD-BUFFY.md` top and `SAVE-LOCK.md`, then take the next item that is not waiting on the owner or another process.
- Save point rule: update this file at each good save point or before limits.
