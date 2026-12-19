# NPC audit pass 54 - TEST ONLY

Base: main `828e28e70` (NPC audit pass 53 landed). Fix/tests: `fdab0c453`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Scope (four targets only)

1. **NpcTalk - two prompts at once.** Added `releaseStaleTalks(player, keepModel)` in byte-identical `NpcTalk.luau` copies. Before the new talk hold in both clickSpok and prompt Triggered paths, it releases any stale `HG_TalkHold` / `HG_TalkUserId` hold for the same player on another TownFolk model and clears its old line. The current model is skipped so the new talk stands alone.
2. **TalkBox - walk away mid-prompt.** Added `forceHide` so More paging's `suppressNextHide` cannot swallow the walk-away close. Changed the walk-away distance from 12 studs to `> 10` studs to match talk reach, set `forceHide = true` before `TalkBox.hide()` on move, reset it after, and clear `talkAnchor = nil` in `hide()` after `hideAt = 0`.
3. **Guidance / DeepWell - stale positions.** The three Sedge hints (`take_core`, `dark_tier`, `first_girl`) in both `Guidance.luau` copies now say `THE PLAZA WELL` (`THE DEEP WELL` was stale after the pass 53 seat move to `(4180,768)` near the plaza well). Checked `DeepWell.luau`: its stored coordinates (`PORTAL` at `(4240,0,800)`, `WELL_SPOT` at `(4240,6,800)`, girl offsets) are the Deep Well portal, not pre-pass-53 NPC stand spots, and no old Sedge/Ida/Nell seat coordinates are stored there. DeepWell needed no edit. Guidance keeps its intentional map-specific block; the Sedge hint change is the same in both copies.
4. **TownFolk - look targets.** All nine look targets now face the moved find rows where players stand:
   - `(4151, 0, 758)`: shopkeeper, queue_one, queue_two, well_keeper, smith
   - `(4136, 0, 758)`: walker_one
   - `(4156, 0, 758)`: sweeper
   - `(4044, 0, 798)`: walker_two
   - `(4069, 0, 798)`: sitter
   BETA and map `TownFolk.luau` are byte-identical; pass 53 seats and walker loops are unchanged.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | NpcTalk stale hold: a second NPC talk for the same player can leave the old speaker held. | Add releaseStaleTalks(player, keepModel) in NpcTalk and call it before the new talk hold. | `captures/npc-audit-pass54/round-01/` TEST ONLY |
| 02 | NpcTalk click talk can stack a second prompt. | Call releaseStaleTalks(player, model) in clickSpeak before writing last[player]. | `captures/npc-audit-pass54/round-02/` TEST ONLY |
| 03 | NpcTalk prompt talk can stack a second prompt. | Call releaseStaleTalks(player, model) in prompt Triggered before writing last[player]. | `captures/npc-audit-pass54/round-03/` TEST ONLY |
| 04 | NpcTalk stale sweep clears hold state. | Clear HG_TalkHold, HG_TalkUserId and said.Value in releaseStaleTalks. | `captures/npc-audit-pass54/round-04/` TEST ONLY |
| 05 | NpcTalk stale sweep leaves the new speaker alone. | Guard model ~= keepModel and compare HG_TalkUserId with player.UserId. | `captures/npc-audit-pass54/round-05/` TEST ONLY |
| 06 | NpcTalk BETA and map copies match. | Keep both NpcTalk copies identical and call releaseStaleTalks in both click and prompt paths. | `captures/npc-audit-pass54/round-06/` TEST ONLY |
| 07 | TalkBox walk-away close swallowed by More paging. | Add forceHide so hide ignores suppressNextHide when the walk-away forces a close. | `captures/npc-audit-pass54/round-07/` TEST ONLY |
| 08 | TalkBox walk-away threshold longer than talk reach. | Change the walk-away check to Magnitude > 10. | `captures/npc-audit-pass54/round-08/` TEST ONLY |
| 09 | TalkBox walk-away must force hide before close. | Set forceHide = true before TalkBox.hide() in the moved branch. | `captures/npc-audit-pass54/round-09/` TEST ONLY |
| 10 | TalkBox walk-away must clear the forced flag. | Set forceHide = false after TalkBox.hide() in the moved branch. | `captures/npc-audit-pass54/round-10/` TEST ONLY |
| 11 | TalkBox hide keeps the old talk anchor. | Clear talkAnchor = nil after hideAt = 0 in TalkBox.hide(). | `captures/npc-audit-pass54/round-11/` TEST ONLY |
| 12 | TalkBox close message and copies stay valid. | Keep if not quietClose then, one forceHide declaration/use/reset, and both copies identical. | `captures/npc-audit-pass54/round-12/` TEST ONLY |
| 13 | Guidance take_core Sedge hint stale. | Change take_core Sedge where to THE PLAZA WELL. | `captures/npc-audit-pass54/round-13/` TEST ONLY |
| 14 | Guidance dark_tier Sedge hint stale. | Change dark_tier Sedge where to THE PLAZA WELL. | `captures/npc-audit-pass54/round-14/` TEST ONLY |
| 15 | Guidance first_girl Sedge hint stale. | Change first_girl Sedge where to THE PLAZA WELL. | `captures/npc-audit-pass54/round-15/` TEST ONLY |
| 16 | Guidance and DeepWell stale position check. | Keep three THE PLAZA WELL rows; keep DeepWell PORTAL at (4240,0,800) and no old 4188,776 or 4200,790. | `captures/npc-audit-pass54/round-16/` TEST ONLY |
| 17 | TownFolk look targets point at old plaza centre. | Point east NPCs at the cutting row and west NPCs at the plaza row. | `captures/npc-audit-pass54/round-17/` TEST ONLY |
| 18 | Sedge, Ida and Nell face away from the cutting find row. | Set well_keeper, queue_one and queue_two look targets to (4151,758). | `captures/npc-audit-pass54/round-18/` TEST ONLY |
| 19 | TownFolk look targets need exact moved row points. | Set shopkeeper/smith to (4151,758), walker_one to (4136,758), sweeper to (4156,758), walker_two to (4044,798), sitter to (4069,798). | `captures/npc-audit-pass54/round-19/` TEST ONLY |
| 20 | TownFolk copies and pass 53 seats stay intact. | Keep BETA/map TownFolk identical, seats at pass 53 values, and look targets off the seat. | `captures/npc-audit-pass54/round-20/` TEST ONLY |

## Checks

- Fail-first against pre-fix HEAD `828e28e70` in detached worktree: `Ran 20 tests in 0.016s FAILED (failures=20)`.
- Focused pass 54 on edited tree: `Ran 20 tests in 0.014s OK`.
- All NPC suite: `Ran 1092 tests in 13.829s OK (skipped=172)`.
- Refreshed stale pins (`test_npc_pass46_round04`, `test_npc_pass46_round05`, `test_npc_pass48_round01`): `Ran 3 tests OK`.
- `cmp`: `NpcTalk.luau`, `TalkBox.luau`, `TownFolk.luau` BETA/map byte-identical; `Guidance.luau` keeps its intentional map block with the same Sedge change in both.
- 20 `npc pass 54` TEST ONLY rows in `docs/PROOF-LEDGER.md`; `python3 scripts/proof_ledger.py --check` clean; `python3 scripts/queue_check.py` -> `QUEUE OK`.
- No Luau binary on this VM, so runtime Luau pins skip. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Owed on TahaLaptop Studio Play

1. Talk to two NPCs in quick succession with both prompt and click paths: only one talk prompt/panel stands and the old speaker closes.
2. Open a talk, page with More, then walk past 10 studs: panel and prompt close immediately and the walker/NPC resumes.
3. Check the Sedge Guidance hints say `THE PLAZA WELL` near the plaza well.
4. Check each TownFolk NPC faces a player standing on the moved find rows (cutting row z=758 east; plaza row z=798 west).
5. Confirm no red Output from NpcTalk, TalkBox, Guidance, DeepWell or TownFolk on fresh boot, leave and rejoin.
6. Earlier pass 45-53 Studio Play checklists remain owed.
