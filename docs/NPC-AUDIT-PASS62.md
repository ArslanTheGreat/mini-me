# NPC audit pass 62 - TEST ONLY

Base after fresh origin fetch before start: origin main `8fa41f300` (card audit pass 72 and pickaxe feel pass 106 merges) merged keeping both sides in `ac609c02e`; fix/tests: `7c20958a5`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Scope (four targets)

1. **Holding E or touch at a talk prompt.** `TalkBox.luau` adds `talkInputDown`, `heldForRelease`, `isTalkHoldInput` and `restoreHeldForRelease`, with `InputEnded` beside the existing `InputBegan` memory hook. `PromptTriggered` on a talk prompt while E, touch or mouse is held disables that prompt and records it for release. `refreshTalkPrompts` keeps it off while the input stays down, and `resetTalkPromptState` clears the hold state. A held key opens the talk once, stays open with no open/close loop and no repeated prompt, and releasing the input lets the prompt return in range.
2. **Hint banner and talk box on screen together.** `HudLayout.luau` adds `HudLayout.hintBanner(vp)` matching GuidanceHud's banner (centred at y = 64, width `min(420, max(240, guideWidth - 24))`, height 30). `GuidanceHud.luau` keeps a forward `hintBannerRef`, sets the real banner position and size from the shared rect, and closes the old layout-before-banner reference gap. `TalkBox.luau` `fitTalkBox` checks the banner rect on entry, rejects an overlapping default band and includes under-banner and above-banner candidates. Closing either one never toggles or clears the other.
3. **Talk on a ride over a bump or jump.** `TalkBox.luau` adds `talkRideSnap` kept from talk open (the first `rideBeforeTalk` snapshot, never overwritten by a later line in the same open talk). Talk close restores the active snapshot after the existing pass 61 hide restore, so a mid-talk bump or jump write to `HG_Ride`, `HG_RideSpeed`, `HG_RideBlocked` or `HG_Gliding` is undone and the ride speed and state come back exactly, with no ride drop and no direct ride attribute write.
4. **NPC model replaced while a talk is open.** `NpcTalk.luau` `closeLostSpeakers` releases the vanished speaker's hold with `releaseHold(player, previous.who)` before clearing attributes, last line, guidance and the client box. `refreshTalkRanges` calls `closeLostSpeakers` each heartbeat so a replaced or detached speaker closes clean even without the removal event. `relinkWired`, `relinkLink`, `relinkQueued` and `queueRelink` watch `workspace.DescendantAdded` for a new Model that `isPerson` or `isCastNpc` accepts; deferred relink closes lost speakers and runs `NpcTalk.start()` so the new model is dressed and has a live talk prompt straight away.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | TalkBox hold input state and InputEnded connection | Added talkInputDown, heldForRelease, isTalkHoldInput and guarded InputEnded. | `captures/npc-audit-pass62/round-01/` TEST ONLY |
| 02 | PromptTriggered talk prompt waits for release | Held talk trigger records heldForRelease and disables prompt; refresh keeps it off. | `captures/npc-audit-pass62/round-02/` TEST ONLY |
| 03 | Release restore guards and reset | restoreHeldForRelease enables only in range and clear of gates; reset clears hold state. | `captures/npc-audit-pass62/round-03/` TEST ONLY |
| 04 | Held key opens once with no loop | Model proves 1 open and 0 closes across 120 held frames, then 1 clean release. | `captures/npc-audit-pass62/round-04/` TEST ONLY |
| 05 | Touch and key share the hold guard and old pins stay | IsTalkHoldInput covers E, Touch and MouseButton1; pass 59 InputBegan pins stay. | `captures/npc-audit-pass62/round-05/` TEST ONLY |
| 06 | Shared hint banner rect and GuidanceHud wiring | Added HudLayout.hintBanner and hintBannerRef layout writes in GuidanceHud. | `captures/npc-audit-pass62/round-06/` TEST ONLY |
| 07 | fitTalkBox avoids hint banner and keeps old pins | Entry banner check, banner candidate bands and clear test added beside pass 51 pins. | `captures/npc-audit-pass62/round-07/` TEST ONLY |
| 08 | Banner and talk box never overlap on phone sizes | Model checks banner rect and under/above candidates at 320, 360, 390 and 1280 px. | `captures/npc-audit-pass62/round-08/` TEST ONLY |
| 09 | Closing one leaves the other correct | Hint clear hides only banner; TalkBox has no banner or queue visibility writes. | `captures/npc-audit-pass62/round-09/` TEST ONLY |
| 10 | Target 2 markers and pair parity | TalkBox, GuidanceHud and HudLayout BETA/map copies match and all markers exist. | `captures/npc-audit-pass62/round-10/` TEST ONLY |
| 11 | Talk ride snapshot kept and restored on close | Added talkRideSnap store at open and restore after hide restore; pass 61 pins stay. | `captures/npc-audit-pass62/round-11/` TEST ONLY |
| 12 | Bump mid talk restores exact ride state | Model restores speed 34, unblocked and non-gliding exact after bump writes speed 0/blocked. | `captures/npc-audit-pass62/round-12/` TEST ONLY |
| 13 | Jump mid talk keeps ride and speed | Pass 56 ride walk guards stay plus active snapshot restore; model exact. | `captures/npc-audit-pass62/round-13/` TEST ONLY |
| 14 | Repeated say keeps the first open snapshot | talkRideSnap is set only when nil, so later lines cannot replace the pre-bump snapshot. | `captures/npc-audit-pass62/round-14/` TEST ONLY |
| 15 | Target 3 markers, no ride drop and parity | No direct HG_Ride/HG_RideSpeed writes in TalkBox; talkRideSnap restore present. | `captures/npc-audit-pass62/round-15/` TEST ONLY |
| 16 | Lost speaker and dead model release old hold | closeLostSpeakers calls releaseHold; refreshTalkRanges calls closeLostSpeakers. | `captures/npc-audit-pass62/round-16/` TEST ONLY |
| 17 | Replaced model relink watcher wired | Added relinkWired/link/queued, queueRelink and filtered DescendantAdded watcher. | `captures/npc-audit-pass62/round-17/` TEST ONLY |
| 18 | Relink closes old then starts talk on new | queueRelink defers closeLostSpeakers then NpcTalk.start; old removal close pins stay. | `captures/npc-audit-pass62/round-18/` TEST ONLY |
| 19 | Two-player old holds cleaned and new model talkable | Model clears old holds for three players, opens new model talk, source pins stay. | `captures/npc-audit-pass62/round-19/` TEST ONLY |
| 20 | All changed pairs identical and all four markers | Seven BETA/map pairs match byte-for-byte; pass 62 markers present. | `captures/npc-audit-pass62/round-20/` TEST ONLY |

## Checks

- Fresh origin fetch before start: origin main `8fa41f300` (card 72, pickaxe 106 merges) merged keeping both sides in `ac609c02e`; no conflicts. Pre-fix worktree reset to that base.
- Fail-first against clean pre-fix worktree at `ac609c02e`: all 20 rounds failed first (`FAIL_FIRST_FAILURES=20`).
- Focused pass 62 on edited tree: `Ran 20 tests OK`.
- All NPC suite: `Ran 1252 tests OK (skipped=172)`.
- BETA/map byte-identical: `People.luau`, `TalkBox.luau`, `Guidance.luau`, `GuidanceHud.luau`, `NpcTalk.luau`, `TownFolk.luau`, and `HudLayout.luau`. Map-only `Ride.luau` is untouched and outside this pass.
- Old passes 51/57/58/59/60/61 focused checks stay OK: 80 + 40 tests OK.
- 20 `npc pass 62` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `proof_ledger.py --check` clean; `queue_check.py` -> `QUEUE OK`.
- No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Owed on TahaLaptop Studio Play

1. Hold E and the touch button for several seconds at a talk prompt: the talk opens once and stays open, with no open/close loop and no repeated prompts, and releasing the input lets the prompt return.
2. Trigger a Guidance hint banner while a talk box is open at phone and desktop sizes: the two never overlap, and closing either one leaves the other correct.
3. Talk on a bike, skates or board over a bump and a jump: the ride speed and state come back exact after the bump mid talk, with no dropped ride.
4. Replace or respawn an NPC walker while a talk is open: the talk closes clean, the old hold is released, and the new model is talkable straight away.
5. Confirm no red Output from TalkBox, GuidanceHud, HudLayout or NpcTalk. Earlier pass checklists remain owed.
