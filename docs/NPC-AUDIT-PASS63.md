# NPC audit pass 63 - TEST ONLY

Base after fresh origin fetch before start: origin main `4b7d4f2c9` (pickaxe feel pass 107) fast-forwarded keeping both sides in `32311e500`; fix/tests: `0e36bde7e`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **Revert our read-only HudLayout edit and move the banner rect to GuidanceHud.** `HudLayout.luau` loses only our pass 62 `HudLayout.hintBanner` function and comment from both BETA and map copies; Boofy's round 14 and round 16 bar work and every other hunk stay exactly as they were before pass 62. `GuidanceHud.luau` computes its own banner rect (`x = (vp.w - hbw) / 2`, `y = 64`, width `min(420, max(240, width - 24))`, height 30) and publishes `HintBannerX`, `HintBannerY`, `HintBannerW` and `HintBannerH` attributes on its own `GuideHud` ScreenGui. `TalkBox.luau` reads those attributes through `publishedHintBanner()` and `fitTalkBox` rejects an overlapping default band, tries under-banner and above-banner candidates, and keeps the pass 51 pins. Closing the hint banner or the talk box never toggles or clears the other. BETA and map copies of GuidanceHud and TalkBox are byte-identical.
2. **BOARD-BOOFY HUD note.** Prepended a HUD note in our own words on `BOARD-BOOFY.md`: our pass 62 touched a read-only HUD file by mistake, our part is reverted in pass 63, nothing of Boofy's was removed, Boofy's round 14/16 bar work stays, and `SAVE-LOCK.md` is untouched. No Boofy code and no `SAVE-LOCK.md` edit.
3. **Read-only hash guard.** Added `docs/HUD-READONLY-HASHES.json` recording sha256 hashes for all 13 read-only names across their 26 BETA and map copies. Pass 63 rounds 11-13 compare live hashes against the record and fail on any edit to `HudLayout.luau` or any other read-only file.
4. **Pass 62 behaviours re-run.** Held E/touch opens the talk once with no loop; banner and talk box stay clear using the GuidanceHud-published rect; `talkRideSnap` restores ride speed and state exact after a bump mid talk; replaced NPC models release the old hold and relink talkable straight away. Updated pass 62 rounds 06/07/10/20 to the new GuidanceHud contract; the other pass 62 tests and earlier pass suites stay OK.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | HudLayout hintBanner removed | Removed only the pass 62 block from both HudLayout copies and kept both byte-identical. | `captures/npc-audit-pass63/round-01/` TEST ONLY |
| 02 | Boofy round 14 and 16 bar work kept | Both HudLayout copies keep bottomBar twoRow, round 14/16 comments and plan. | `captures/npc-audit-pass63/round-02/` TEST ONLY |
| 03 | GuidanceHud publishes its own banner rect | GuidanceHud computes the rect and publishes HintBannerX/Y/W/H attributes on GuideHud. | `captures/npc-audit-pass63/round-03/` TEST ONLY |
| 04 | TalkBox reads GuidanceHud published rect | TalkBox helper publishedHintBanner reads the four GuideHud attributes and fitTalkBox uses it. | `captures/npc-audit-pass63/round-04/` TEST ONLY |
| 05 | Talk box avoids banner and keeps old pins | Entry banner check, under/above candidates and clear test now use the published rect. | `captures/npc-audit-pass63/round-05/` TEST ONLY |
| 06 | Published banner rect clear on all sizes | Model proves centering and no overlap at 240/320/360/390/1280 px. | `captures/npc-audit-pass63/round-06/` TEST ONLY |
| 07 | Closing one leaves the other correct | Hint clear hides only the banner; TalkBox has no banner visibility or queue writes; attributes stay published. | `captures/npc-audit-pass63/round-07/` TEST ONLY |
| 08 | BETA and map copies byte-identical | All three pairs match byte-for-byte and carry no HudLayout.hintBanner. | `captures/npc-audit-pass63/round-08/` TEST ONLY |
| 09 | BOARD-BOOFY HUD note logged | Logged our HUD note: our pass 62 touch was a mistake, our part is reverted in pass 63, nothing of Boofy's was removed. | `captures/npc-audit-pass63/round-09/` TEST ONLY |
| 10 | HUD note newest and SAVE-LOCK untouched | Board starts with the pass 63 HUD note; SAVE-LOCK carries no hintBanner or pass 63 edit. | `captures/npc-audit-pass63/round-10/` TEST ONLY |
| 11 | Read-only hash manifest records 13 files | Recorded 26 BETA and map sha256 hashes covering all 13 names in docs/HUD-READONLY-HASHES.json. | `captures/npc-audit-pass63/round-11/` TEST ONLY |
| 12 | Read-only hash guard fails on any edit | Guard model fails on simulated HudLayout, GuidanceHud and Shop edits and passes live hashes. | `captures/npc-audit-pass63/round-12/` TEST ONLY |
| 13 | Guard covers every beta and map copy | Recorded paths equal every discovered read-only copy; HudLayout has no hintBanner. | `captures/npc-audit-pass63/round-13/` TEST ONLY |
| 14 | Pass 62 held key still opens once | Model gives 1 open and 0 closes across 120 held frames then one clean release; pass 62 pins stay. | `captures/npc-audit-pass63/round-14/` TEST ONLY |
| 15 | Pass 62 banner and talk box clear | Published rect model stays clear and fitTalkBox source pins remain. | `captures/npc-audit-pass63/round-15/` TEST ONLY |
| 16 | Pass 62 closing one leaves other | Hint clear still hides only the banner; TalkBox has no banner writes and hold guard stays. | `captures/npc-audit-pass63/round-16/` TEST ONLY |
| 17 | Pass 62 ride restored after bump | talkRideSnap is kept at open and restores speed and state exact after a bump. | `captures/npc-audit-pass63/round-17/` TEST ONLY |
| 18 | Pass 62 NPC replaced mid talk | Old hold releases and queueRelink starts the new model talkable straight away. | `captures/npc-audit-pass63/round-18/` TEST ONLY |
| 19 | Seven pairs identical and pass 63 contract | Seven BETA/map pairs match byte-for-byte; GuidanceHud publishes and TalkBox reads. | `captures/npc-audit-pass63/round-19/` TEST ONLY |
| 20 | Pass 63 end-to-end static contract | All recorded hashes match, HudLayout has no hintBanner, board note is newest, held-key and ride models pass. | `captures/npc-audit-pass63/round-20/` TEST ONLY |

## Checks

- Fresh origin fetch before start: origin main `4b7d4f2c9` (pickaxe feel pass 107) fast-forwarded keeping both sides in `32311e500`.
- Fail-first against clean pre-fix worktree at `32311e500`: all 20 rounds failed first (`FAIL_FIRST_FAILURES=20`, `FAIL_FIRST_ERRORS=0`).
- Focused pass 63 on edited tree: `Ran 20 tests OK`.
- Pass 62 updated suite: `Ran 20 tests OK`.
- All NPC suite: `Ran 1272 tests OK (skipped=172)`.
- Earlier pass 5x suite: 220 tests OK (skipped=17); pass 60/61 focused: 40 tests OK.
- BETA/map byte-identical: `HudLayout.luau`, `GuidanceHud.luau`, `TalkBox.luau`; all seven pass 62 pairs remain identical.
- Read-only hash guard: 26 recorded sha256 hashes for 13 read-only names match now; simulated edits fail.
- 20 `npc pass 63` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `proof_ledger.py --check` clean; `queue_check.py` -> `QUEUE OK`.
- Count mirror synced to 10815 tests. No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Owed on TahaLaptop Studio Play

1. Open the Guidance hint banner while a talk box is open at phone and desktop sizes: the two never overlap, and closing either one leaves the other correct.
2. Hold E and the touch button at a talk prompt: the talk opens once and stays open with no loop; releasing lets the prompt return.
3. Talk on a bike, skates or board over a bump and a jump: ride speed and state come back exact with no dropped ride.
4. Replace or respawn an NPC walker mid talk: the talk closes clean, the old hold releases and the new model is talkable straight away.
5. Confirm no red Output from TalkBox, GuidanceHud or HudLayout. Earlier pass checklists remain owed.
