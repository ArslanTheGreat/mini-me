# NPC audit - pass 49 on the v794 baseline (2026-12-19, BUCK)

**Status: CLOSED on the repo side - TEST ONLY, 0 Studio Play frames.** No save, no publish. No Studio writes.
`SAVE-LOCK.md` read only, never edited. Pass 49 keeps R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, no Boofy read-only file edit, protected `Pickaxe.luau` and `Tools.luau` untouched, movement and mine untouched. Pass 48 and earlier guards and play-fault fixes stay intact. Outfits were not changed.

Pass 48 closed on main at `d686ec117`. This pass started on `d686ec117`. Fix and test commit `6642cf495`. Origin/main `24e77736b` merged keeping both sides in `1e545fc15`; final count mirror 9269 on the merged tree (9249 from origin plus 20 pass 49 tests).

## Focus

Every NPC's dialogue list in `TownFolk`, `DeepWell` and `NpcTalk`, walked line 1 to the end, plus the opening Guidance steps and the phone talk prompt:

- Real data walk: TownFolk 9 people x 3 lines, DeepWell 2 girls x 3 lines, NpcTalk 9 role fallbacks x 3 lines and 3 default lines. No placeholders, no double spaces, no repeated line inside one list, all lines <= 46 characters, no `Person_` or `Girl_` speaker header.
- Dialogue paging: server and `People.build` kept only three lines so the More button could never reach a later page. Both now keep the full list up to a cap (NpcTalk `MAX_TOTAL = 24`, People 12), and `TalkBox` publishes the real `TalkPages` count on open and page turn and clears `TalkPage`/`TalkPages` on close.
- Guidance controls: four lines named an old or wrong control (`Swing` vs prompt `Mine`, `TAKE` vs `Take core`, `CUT` vs `Cut core`, `pull` vs `Summon`). All four now use the live prompt words, including the Lost Meridian override.
- Guidance sequence and save: an offered step no longer loses its NPC hint when the player talks before accepting; a late Save profile load retries and restores the saved step instead of looping to step 1; an empty saved guide table migrates through legacy evidence; reaching dark basalt is saved at once so a paused reward or rejoin keeps the descent.
- Several steps sharing an NPC: the hint now returns for an accepted step after the offered-step talk, and the pass 48 current-step reset stays intact for `cut_core`/`buy_pick` (Marlow), `first_seam`/`five_seams` (Bram), and `take_core`/`dark_tier`/`first_girl` (Sedge).
- Phone talk prompt: `ClickablePrompt = true` so a tap opens the talk, `box.Active = true` so a tap on the box does not fall through to the catcher, `catcher.AutoButtonColor = false` so a tap outside does not flash grey, and page one resets on each new talk.

## What pass 49 adds

20 fresh play-facing NPC fault rounds, not pcall guards.

| Round | File | Play-facing fault | Fix |
|---|---|---|---|
| 1 | Guidance.luau | first_seam says Swing while the rock prompt is Mine. | Line now says "Mine the glowing rock three times." |
| 2 | Guidance.luau | take_core says TAKE while the core prompt is Take core. | Line now says "Tap Take core on the floating core." |
| 3 | Guidance.luau | cut_core says CUT while the bench prompt is Cut core. | Line now says "Hold Cut core at the town bench." |
| 4 | Guidance.luau | first_girl says pull while the Deep Well prompt is Summon. | Base and Lost Meridian lines now say press Summon. |
| 5 | Guidance.luau | An offered step loses its NPC hint after a talk before accept. | talkDone returns false while the step is not accepted. |
| 6 | Guidance.luau | A late Save load caches blank step 1 and loses the saved guide. | record retries while unloaded and restores the saved guide; loaded clears on leave. |
| 7 | Guidance.luau | An empty saved guide table restarts at step 1 instead of migrating. | hasSavedGuide needs a numeric guide.step; otherwise legacyKind migrates. |
| 8 | Guidance.luau | Dark tier descent is lost if reward pauses or player rejoins. | tick stashes the guide state when dark basalt is reached. |
| 9 | NpcTalk.luau | Dialogue is capped at three lines so paging can never reach later lines. | Adds MAX_TOTAL = 24 for custom and role lines; MAX_LINES stays 3 for page one. |
| 10 | NpcTalk.luau | The Talk prompt cannot be tapped on a phone. | Sets prompt.ClickablePrompt = true. |
| 11 | NpcTalk.luau | Well keeper fallback implies Lumen alone opens the well. | Fallback says "Shards open the well. Lumen is its gift." |
| 12 | NpcTalk.luau | Shopkeeper fallback mentions ore and a core, not Shards and Glimmer. | Fallback now names good Shards and Glimmer. |
| 13 | TownFolk.luau | Sedge says "One pull" while the control is Summon. | Line now says "One Summon is all it takes to wake them." |
| 14 | People.luau | People.build stores only three lines, dropping later dialogue pages. | Stores up to twelve lines in PersonLine; stale three-line pins refreshed. |
| 15 | TalkBox.luau | Catcher flashes grey on a phone tap outside. | catcher.AutoButtonColor = false. |
| 16 | TalkBox.luau | A tap inside the box falls through to the catcher and closes it. | box.Active = true. |
| 17 | TalkBox.luau | TalkBox publishes no total page count for the More button. | say computes pages and sets TalkPages. |
| 18 | TalkBox.luau | Page turn updates TalkPage but not TalkPages. | Page turn sets TalkPages from the same total. |
| 19 | TalkBox.luau | Closing leaves stale TalkPage and TalkPages attributes. | hide clears both to 0 in a separate pcall. |
| 20 | DeepWell.luau | Girl cards show old roles MINER and FIGHTER while Roster says cutter and guard. | GIRLS roles now read CUTTER and GUARD, matching Roster. |

## Real dialogue walk

- `TownFolk.luau`: 9 FOLK entries, each with 3 lines; names Marlow, Ida, Nell, Sedge, Bram, Toby, Rowe, Pip, Ottilie match `FOLK_NAMES` and `NpcTalk.NAMES`. No double spaces, placeholders or over-46 lines. Sedge's Summon line is the only dialogue text changed.
- `DeepWell.luau`: 2 GIRLS entries (Mica Vale, Pippa Posy), each with 3 lines; roles changed to CUTTER and GUARD to match `Roster.luau`. No double spaces, placeholders or over-46 lines.
- `NpcTalk.luau`: 9 role fallback lists of 3 lines plus 3 default lines. Shopkeeper and well keeper fallbacks now name live currencies. All role and fallback lines are unique within a list and <= 46 characters.
- Every current conversation has 3 lines, so each is one page today and the More button still closes on the final page. With the server and People caps raised, a future 4-12 line conversation now pages through every line instead of silently losing the rest.
- Conversations were walked line 1 to end from the source lists. No empty page, no repeated last line (TalkBox dedupes on show and keeps unique extras), and close on the final page goes through `TalkBox.hide` as before.

## Checks

- Failing first: `Ran 20 tests in 0.014s FAILED (failures=20)` (`captures/npc-audit-pass49/failing-first.log`)
- Focused pass 49: `Ran 20 tests in 0.015s OK` (`captures/npc-audit-pass49/focused-pass49.log`)
- All NPC suite: `Ran 992 tests in 0.977s OK (skipped=172)` (`captures/npc-audit-pass49/all-npc.log`)
- Stale pins refreshed: `test_first_minute_guide.py` (new guidance lines), `test_npc_pass8_round03.py` and `test_npc_pass39_round13.py` (12-line People cap).
- Count mirror 9269 after the origin merge; proof ledger `--check` clean; `queue_check.py` `QUEUE OK`; heading tests 11 OK; logs in `captures/npc-audit-pass49/`.
- BETA and map copies: `NpcTalk`, `TalkBox`, `TownFolk`, `DeepWell` and `People` are byte-identical with `cmp`; `Guidance` carries the same pass 49 changes in both copies and preserves its map-specific place block and Lost Meridian line override.

## Owner-only wording decisions (reported, not changed)

1. Guidance title `PULL YOUR FIRST GIRL` still says PULL while the prompt is now `Summon`; the line and Sedge's line say Summon. Rename the title only if you want one word everywhere.
2. Marlow's lines mention "Tools, lanterns and a fair price in Shards" and "A lantern kept dry outlasts the dark", but the live SHOP list is pickaxes and core work. Flavour or edit, your call.
3. Bram's lines say "Cut your cores at the bench. I take the rest." and "Bring a core. I will tell you its worth." while the Cutting House pays the player; kept as flavour.
4. `GuidanceHud.luau` is one of Boofy's 13 read-only files. Its `GUIDE_LINES` still say "A revealed core: E cuts it for Shards, Q takes it whole." and "The swing at a seam three times..." which differ from the live prompts and the server guidance. Not edited here.
5. Deep Well girl card roles are displayed uppercase CUTTER/GUARD to match the existing uppercase label style while Roster stores lowercase cutter/guard; `DeepWellClient` default label still reads MINER until the first result arrives.

## Owed on TahaLaptop Studio Play

1. Walk every TownFolk conversation with Talk (E and phone tap) from line 1 to the end; confirm no empty page, no repeated last line, and the final "…" closes and gives walk back. Same for Mica Vale and Pippa Posy at the Deep Well.
2. On a phone, tap the Talk prompt and confirm the talk opens on page one; tap inside the box and confirm it stays open; tap outside and confirm it closes without a grey flash; reopen and confirm page one again.
3. Run the guidance chain: check the lines say Mine, Take core, Cut core and Summon; before accepting an offered step talk to its NPC and confirm the hint stays; accept and confirm the step acts; force a rejoin / late save load and confirm the guide returns to the saved step, not step 1.
4. Walk the shared-NPC steps: cut_core then buy_pick with Marlow, five_seams with Bram, and dark_tier/first_girl with Sedge; confirm the hint names the current step's NPC and place and clears at the right talk. Drop to dark basalt, rejoin before reward retry finishes, and confirm the step keeps the descent.
5. Cause a 4-12 line conversation if you want to see paging live (current cast lists are 3 lines); confirm `TalkPages` matches real pages and the last page closes.
6. Check the two cards at the Deep Well show CUTTER and GUARD, matching the Roster card view, and the default label before the first Summon no longer says MINER.

TEST ONLY, 0 Studio Play frames, no Studio write, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched.
