# NPC audit - pass 50 on the v794 baseline (2026-12-19, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish. No Studio writes.
`SAVE-LOCK.md` read only, never edited. Pass 50 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit, protected `Pickaxe.luau` and `Tools.luau` untouched, movement and mine untouched. Pass 49 and earlier guards and play-fault fixes stay intact. Outfits were not changed.

Pass 49 closed on main at `395e31a4a`. This pass started on `395e31a4a`. Fix and test commit `6a54bf462`. Origin/main `a721795b2` (map audit pass 50, card audit pass 51, pickaxe feel passes 85/86 and earlier merges) was merged keeping both sides in `00c1df51d`, then origin/main `7c084a8dd` (pickaxe feel pass 87) was merged keeping both sides in `a9c5a2199`; final count mirror 9429 on the merged tree (9409 from origin plus 20 pass 50 tests).

## Focus

The side effects of the pass 49 changes, walked as fail-first static code/test rounds:

- Paging caps: `MAX_TOTAL = 24` on the server and the matching 24-line client scan cap. Checked 1 to 24-line walks, page count `TalkPages` on open and page turn, no repeated last line, final More press closes, and three 20 px rows with the third row clear of More at 296 px box width (320 px screen).
- `TalkPage` and `TalkPages` attributes: published before the box shows and on each page turn, cleared to 0 on hide, no stale value after an NPC is removed or the player dies mid-talk; attributes stay on the local box only, so two clients do not share them.
- `ClickablePrompt` and `Active`: duplicate prompt/click touch event ignored, box, catcher, More and Close all Active, and More/Close/catcher do not flash grey.
- Guidance save-load retry: late profile that never arrives backs off; a profile arriving mid-step keeps progress; a profile arriving after the hint was drawn republishes at once; retry stops after success and clears on leave with no loop or timer.
- Guidance old labels: `PULL YOUR FIRST GIRL` renamed to `SUMMON YOUR FIRST GIRL`; smith fallback "Swing fast" replaced; Lost Meridian override text stays right.

## What pass 50 adds

20 fresh play-facing NPC fault rounds, not pcall guards.

| Round | File | Play-facing fault | Fix |
|---|---|---|---|
| 1 | Guidance.luau | first_girl title said PULL while the prompt is Summon. | Title now says SUMMON YOUR FIRST GIRL; Lost Meridian override text kept. |
| 2 | NpcTalk.luau | Smith fallback said Swing fast, an old control word. | Now says "Rush and you lose the edge." |
| 3 | Guidance.luau | A fresh Save profile answering mid-step replaced the live state with blank step 1. | Migrate into a fresh blank state and keep the existing step state unless a saved guide or legacy kind applies. |
| 4 | Guidance.luau | A Save profile that never answers retried every tick with no throttle. | retryAt cooldown with RETRY_SECONDS = 1.5; no spawn or timer. |
| 5 | Guidance.luau | hasSavedGuide accepted NaN or infinite step values. | Finite step required. |
| 6 | Guidance.luau | A late profile after the hint was drawn waited for the next tick to republish. | publishPlayer forward pointer refreshes the hint at once. |
| 7 | Guidance.luau | retryAt stayed set after successful load. | Cleared in every loaded branch. |
| 8 | NpcTalk.luau | Death or respawn mid-talk left client TalkPage/TalkPages stale. | resetPlayerTalk sends an empty talk close. |
| 9 | NpcTalk.luau | Corrupt MAX_TOTAL above 24 was not clamped. | MAX_TOTAL > 24 resets to 24. |
| 10 | NpcTalk.luau | One touch tap firing both prompt and click opened then closed the talk. | DOUBLE_EVENT = 0.35 dedupe in clickSpeak and prompt trigger. |
| 11 | NpcTalk.luau | A speaker moved out of workspace kept the talk open because Parent was still set. | closeLostSpeakers requires IsDescendantOf(workspace). |
| 12 | TalkBox.luau | More button flashed grey when pressed. | more.AutoButtonColor = false. |
| 13 | TalkBox.luau | Close button flashed grey when pressed. | close.AutoButtonColor = false locally; shared CloseButton untouched. |
| 14 | TalkBox.luau | More tap could fall through and double close. | more.Active = true. |
| 15 | TalkBox.luau | Close tap could fall through and double close. | close.Active = true. |
| 16 | TalkBox.luau | Outside tap catcher was not Active on phone/PC. | catcher.Active = true. |
| 17 | TalkBox.luau | Client scanned up to 60 lines, past the server 24-line cap. | MAX_TOTAL_LINES = 24 and scan capped to it. |
| 18 | TalkBox.luau | Page attributes were published after box.Visible = true. | TalkPage and TalkPages publish before the box shows. |
| 19 | NpcTalk.luau | Role fallback lines did not skip duplicates, so a last page could repeat a line. | linesFor tracks seen lines for the role fallback. |
| 20 | Guidance.luau | PlayerRemoving leaked the retryAt entry. | PlayerRemoving clears retryAt[player]. |

## Proof and checks

- Failing first on pre-fix HEAD: `Ran 20 tests in 0.031s FAILED (failures=20)` (final test files run in a detached pre-fix worktree; see `captures/npc-audit-pass50/fail-first.log`).
- Focused pass 50: `Ran 20 tests in 0.016s OK`.
- All NPC suite: `Ran 1012 tests in 0.927s OK (skipped=172)`.
- Stale pin refreshed: `scripts/test/test_map_pass5_round18.py` now expects `SUMMON YOUR FIRST GIRL`.
- BETA and map copies: `NpcTalk.luau` and `TalkBox.luau` are byte-identical with `cmp`; `Guidance.luau` carries the same pass 50 changes in both copies and preserves its map-specific place block and Lost Meridian override.
- Proof: `captures/npc-audit-pass50/round-01..20/{report.md,evidence.json,checks.log}` plus logs; 20 `npc pass 50` TEST ONLY ledger rows.
- Count mirror 9429 after the second origin merge (9289 before merge, 9409 after the first); after merge focused pass 50 20 OK, all NPC OK (skipped=172); `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests 11 OK.
- Map suite pre-existing outside-lane failures: `test_map_pass*` still has 10 failures and 1 error in wallet/pulse/party/DeepWell tests that are not in this pass's files; no pass 50 or edited-module failure. No Luau binary on this VM, so runtime Luau pins skip.

## Owner-only wording decisions (reported, not changed)

1. Marlow's lines, Bram's lines and the `GuidanceHud` GUIDE_LINES noted in pass 49 stay as they were; `GuidanceHud.luau` is one of Boofy's 13 read-only files.
2. `CloseButton.luau` stays untouched; pass 50 only sets AutoButtonColor and Active on the local talk Close button.
3. A 24-line conversation only appears from a custom `PersonLine` or role list with more than 3 lines; stock cast lists are 3 lines. Paging code and caps are ready for it.

## Owed on TahaLaptop Studio Play

1. Phone and PC: tap an NPC prompt once and confirm the talk opens and stays open (no prompt+click double open that closes it); tap inside the box, tap outside, and tap Close. Confirm no grey flash and no double close.
2. Walk a long conversation (4 to 24 lines via a test `PersonLine` if needed): confirm `TalkPages` equals the real page count on open and each turn, the last page's last line is not repeated, and More on the last page closes and gives walk back. Confirm a 24-line talk does not overflow the box at 320 px width.
3. Talk to an NPC and confirm `TalkPage`/`TalkPages` on `HG_TalkBox` are integers and match; close and confirm both are 0; die or respawn mid-talk and confirm the box closes and both clear; move or remove the speaker mid-talk and confirm the same. With two clients talking to two NPCs, confirm neither sees the other's `TalkPages`.
4. Guidance: confirm the first girl title reads SUMMON YOUR FIRST GIRL and the Lost Meridian override still reads the Sunken Shrine, Tide Vault and press Summon text. Force a late Save profile (never arrives, arrives after the hint shows, arrives mid-step): confirm the hint refreshes at once, mid-step progress is kept, retry throttles and stops after success, and leaving leaves no retry entry.
5. Check the smith fallback says "Rush and you lose the edge." and no old control word (pull, Swing, dig, blast) remains in Guidance or NPC lines.

TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched. Outfits untouched.
