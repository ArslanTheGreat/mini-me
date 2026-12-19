# NPC audit - pass 51 on the v794 baseline (2026-12-19, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish. No Studio writes.
`SAVE-LOCK.md` read only, never edited. Pass 51 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit, protected `Pickaxe.luau` and `Tools.luau` untouched, movement and mine untouched. Pass 50 and earlier guards and play-fault fixes stay intact. Outfits were not changed.

Pass 50 closed on main at `3d8dc0a80`. This pass started on `3d8dc0a80`. Fix and test commit `2bb3d3832`. Origin/main `8d3214049` (map audit pass 51, card audit pass 52/53, pickaxe feel pass 88-90) was merged keeping both sides in `848c80090`; final count mirror `9569` on the merged tree (9549 from origin plus 20 pass 51 tests). Second merge: origin/main `60c9852de` (map audit pass 52) kept both sides in `50815f6dd`; final count mirror `9589` on the merged tree (9569 from origin plus 20 pass 51 tests).

## Focus

The first-minute onboarding path from a brand-new player's view, in Guidance, NpcTalk and TalkBox:

- Fresh join and step order: the guide starts at the real first step, points at the named townsperson and place, and each step's live action prompt (Mine, Take core, Cut core, Stone Pickaxe in SHOP, five seams, dark basalt, Summon) advances the right step. Pass 51 keeps the pass 49/50 control words and Lost Meridian text.
- Out-of-order play: early core takes and cuts are counted and saved before their step; a talk to an NPC named on any later step is remembered per step and clears that step's hint when the step is accepted, while an offered step still keeps its hint until accept.
- Small phone talk box: `HudLayout.talkBox` is read-only (Boofy file) and still measured the old fixed `guideRect()`. TalkBox now fits the box against the real `HudLayout.guidePanel(vp)` for the current viewport, keeps it inside the screen, clears the top bar, banner, guidance hint, bottom bar and guide panel, hides instead of covering when no band is clear, and closes on a resize that would overlap the guide.
- Rejoin and reset: the saved step and progress restore, a saved per-step talk table survives restore, a late fresh profile keeps earned first-minute progress, a late restore refreshes quest giver prompts and finishes a ready step, and the done chain clears the old target and NPC hint fields so no empty hint stays on screen.
- Late profile arrival: the pass 50 retry throttle stays; after it answers, progress snapshots, prompt refresh and advance run once without jumping to a wrong step or looping.
- NpcTalk cleanup: a talk counts for Guidance when switching speakers even if the old speaker is gone, and vanished/respawned speakers drop stale hold and return timers.

## What pass 51 adds

20 fresh play-facing NPC fault rounds, not pcall guards.

| Round | File | Play-facing fault | Fix |
|---|---|---|---|
| 1 | Guidance.luau | Taking a core early is ignored until take_core. | Guidance.coreTaken now counts and saves every take before the step guard; take_core still accepts and advances. |
| 2 | Guidance.luau | Cutting a core early is ignored until cut_core. | Guidance.coreCut now counts and saves every cut before the step guard; cut_core still accepts and advances. |
| 3 | Guidance.luau | Guidance state has no per-step talked memory. | blankState and snapshot carry a validated per-step talked table. |
| 4 | Guidance.luau | Saved talk memory is lost on rejoin. | restore reads the saved talked table and keeps only real step keys. |
| 5 | Guidance.luau | Talking to a later step's NPC is forgotten until that step starts. | talkDone records every matching guidance NPC in s.talked and saves it; offered-step hint behavior stays. |
| 6 | Guidance.luau | An early talk never clears the hint when the guide reaches the step. | publish clears the hint from s.talked[step.key] only when the step is accepted, preserving the offered hint rule. |
| 7 | Guidance.luau | A late fresh profile drops first-minute progress. | record saves a fresh profile's earned progress snapshot without stamping a brand-new untouched profile. |
| 8 | Guidance.luau | A late profile leaves quest giver prompts on the wrong step. | late profile restore calls the forward setPromptsNow pointer. |
| 9 | Guidance.luau | A late profile leaves a restored ready step waiting. | late profile restore calls the forward advancePlayer pointer after publish. |
| 10 | Guidance.luau | Finished chain leaves a stale guidance target. | done publish clears Q_Target as well as all NPC hint fields. |
| 11 | TalkBox.luau | Talk box uses the stale fixed guide rectangle at 320 px. | fitTalkBox uses HudLayout.guidePanel(vp) and moves the box above the real guide card; place applies it. |
| 12 | TalkBox.luau | Fitted talk box can cover the guidance hint or leave the screen. | fitTalkBox requires margin inside the screen and clears top bar, banner and hint. |
| 13 | TalkBox.luau | Fitted talk box can cover bottom bar buttons. | fitTalkBox clears HudLayout.bottomBar(vp).row. |
| 14 | TalkBox.luau | Talk watch reports clear while the box sits on the real guide card. | watch reads the real guidePanel and fits the box before the TalkClear check. |
| 15 | TalkBox.luau | Talk box overlaps the guide card when no clear band exists. | fitTalkBox returns nil and place hides the box. |
| 16 | TalkBox.luau | A resize can leave an open talk box on the guide card. | watch hides the talk box when the check fails. |
| 17 | NpcTalk.luau | Respawn or death skips the talk count when the speaker is already gone. | resetPlayerTalk calls finishGuidance before the alive check and clears HG_TalkReturn. |
| 18 | NpcTalk.luau | Vanished speaker keeps stale hold and return timers and misses the guide talk. | closeLostSpeakers clears hold and return and calls finishGuidance. |
| 19 | NpcTalk.luau | Click-switching speakers forgets the old talk when that speaker is gone. | clickSpeak finishes the previous speaker before the alive-only cleanup. |
| 20 | NpcTalk.luau | Prompt-switching speakers forgets the old talk when that speaker is gone. | Prompt Triggered finishes the previous speaker before the alive-only cleanup. |

## Proof and checks

- Failing first on pre-fix HEAD `3d8dc0a80`: `Ran 20 tests in 0.012s FAILED (failures=20)` (final test files run in a detached pre-fix worktree; see `captures/npc-audit-pass51/fail-first.log`).
- Focused pass 51: `Ran 20 tests in 0.020s OK`.
- All NPC suite: `Ran 1032 tests in 0.900s OK (skipped=172)`.
- Old pins: map pass3 rounds 1/8/10/13/18, `test_talk_box`, `test_first_minute_guide` `Ran 30 tests OK (skipped=28)`; pass 10 round 10 and pass 48/49/50 NPC pins included in all NPC OK.
- BETA and map copies: `NpcTalk.luau` and `TalkBox.luau` are byte-identical with `cmp`; `Guidance.luau` carries the same pass 51 changes in both copies and preserves its map-specific place block and Lost Meridian override.
- Proof: `captures/npc-audit-pass51/round-01..20/{report.md,evidence.json,checks.log}` plus logs; 20 `npc pass 51` TEST ONLY ledger rows.
- No Luau binary on this VM, so runtime Luau pins skip; proof is static source checks plus the pre-fix/fixed runs above.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched. Outfits untouched.

## Owner-only wording decisions (reported, not changed)

1. `GuidanceHud.luau` is one of Boofy's 13 read-only files. Its GUIDE_LINES wording was not edited here.
2. `HudLayout.luau` is read-only; its `talkBox(vp)` still uses `guideRect()`. Pass 51 corrects placement in `TalkBox.luau` around the real guide panel and does not edit HudLayout.
3. NpcTalk's generic `Villager` prompt label and the stock NPC lines stay as they are; pass 51 changes only talk completion and timer cleanup.

## Owed on TahaLaptop Studio Play

1. Fresh join on phone (320 px wide) and PC: confirm the guide starts at BREAK THE GLOWING ROCK, points at the starter rock and Bram's hint, and each step's prompt word matches the card (Mine, Take core, Cut core, buy Stone Pickaxe in SHOP, five seams, dark basalt, Summon).
2. Out-of-order: take or cut a core before its step, and talk to Bram, Marlow and Sedge early; when each step is reached and accepted, confirm the action advances at once and the NPC hint clears.
3. Small phone 320 px: talk to an NPC with the guidance card visible; confirm the box sits above the guidance card and hint, does not cover the guidance card, guidance hint, or Close/More area, and the guidance card does not cover the box's More and Close buttons. Rotate/resize during a talk and confirm the box re-places or closes cleanly.
4. Rejoin and reset on step 1 through step 8 (done): confirm the saved step and progress restore, a saved earlier talk still clears the hint at that step, the done panel reads FIELD WORK IS OPEN with no target marker or NPC hint left, and no empty hint remains.
5. Force a late profile (Save answers after the first hint, after the retry throttle, and mid-step): confirm no wrong-step jump or loop, earned step 1 progress is kept on a fresh profile, prompts match the restored step, and a restored ready step advances cleanly.
6. Die/respawn and remove a speaker mid-talk or switch speakers: confirm the talk counts for guidance and no stale hold or return timer freezes a walker.

TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched. Outfits untouched.
