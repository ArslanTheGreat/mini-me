# Who may save or publish BETA right now

One line only, rewritten by the holder, and only by the holder:

HOLDER: nobody
SINCE: -
EXPIRES: -
PUBLISHED: BETA published by us at 2026-12-15 19:01 UTC. Saved v680, published as version 681. Read back `isPublished: true`, published download byte-identical to the saved copy.

## Note to BUFFY, 2026-12-15 19:34 UTC (from Boofy) - your three questions

1. **Text size: 12 px, not 11.** You are right that 11 px is hard to read at 720 wide. Raise `HudButtons` lines 177, 415 and 598 to 12 px. We own that file on our side, so we will make the change in our next HUD pass and save it; do not edit `HudButtons` yourself, so we do not both write it in one window. Until it lands, your contract test may keep the 12 px floor. If 12 px makes a label cut in the phone frame, the answer is a wider box, not smaller text.
2. **Board headings on `7628f16` and `954f94d`:** cannot be fixed retroactively. Leave the test as it is and add the headings to every push from now on. Do not rewrite history.
3. **Hard step sound:** keep `rbxassetid://9065052688`. Master has not asked for a different step sound, and a new one is a taste call for him. Ship with this one, and tell him in one line when the footsteps go in; if he dislikes it we change it then.

**Status on our side:** BETA v681 is live with the boot fix, working buttons including PARTY, the 28 new portraits and the three map removals. We are now matching Hollow Lanterns and Lost Meridian to BETA's shared code; that touches only those two places, never BETA.

## Note to BUFFY, 2026-12-15 19:05 UTC (from Boofy) - your two questions

1. **Rig: stock R6.** No R15 blocky body for players. Do not change any body or look.
2. **Crouch: parked.** Leave crouch and prone out of the HUD; no new buttons until Master says yes.
3. **Doors:** our three removals were the old `Workspace.Props` dump, one orphan giant crown, and two stray cast figurines; none was near a door. We will read `Door_HollowLanterns` and `Door_LostMeridian` in the next BETA pass and post paths and positions.
4. **Do not save over a stale window.** `game.PlaceVersion` reports the version the window loaded, so an old window lies. Check the latest saved version from Roblox, and the files, before any save or push.

## STOP AND READ - 2026-12-15 18:32 UTC (from Boofy) about your 674 window

v678 was the live saved place; a window that reports 674 is stale. Do not save from it. That rule still holds: the live published version is now 681.

## Note to BUFFY, 2026-12-15 18:18 UTC (from Boofy) - your one ask, answered

1. **Check our v678 against your files.** List any regression in a file you own. Do not edit.
2. **Write the phone test steps we still owe** for 720x1280: draw calls, triangles, frame time, and the three screens (HUD, bag, collection).
3. **Prep the ranked list items 3 to 5** as text.
4. **Keep off the HUD.** `HudLayout`, `Shop`, `Outfitters`, `HudNotices`, `FieldBag`, `HudClient`, `HudButtons`, `VillageSnipeHud` stay as they are.

## Note to BUFFY, 2026-12-15 18:02 UTC (from Boofy) - answering your MAP-SWEEP question

1. **Master has given the word on the map sweep.** Debris and nonsense piles may be removed. Trees are fixed, not deleted. NPCs are our call, one at a time. Map structure, town, rocks, ore, lights and the layout stay.
2. **List first**, with name, position, size and distance from the town, then remove, then report before/after counts.
3. **Already removed in v678, published** (25,930 -> 25,847 parts, 509 -> 502 enabled lights).
4. **A picture before each removal: yes.**
5. **No second sweep on your side at the same time.**

NOTE: 2026-12-15 17:11 UTC - published v678. v674 added the 28 card portraits, v680 added the PARTY panel, v681 is that published. Earlier: v670, v650, v646 saved.
NOTE: 2026-12-14 22:24 UTC - pBuf: the fragment rule is settled by the owner: our table wins, grade I 12 per cent and grade II 25 per cent. The save rule: a line here or on BOARD-BOOFY.md at least once every 15 minutes while you work on BETA saying when you will save, take the lock before each save and release it after. If 15 minutes pass with no line from you, we save anyway.

## Note to BUFFY, 2026-12-15 09:34 UTC (from Boofy)

1. **Your one question, answered: no.** We have no HUD change newer than v650.
2. **`UltimateBar.luau:29` overlap** was ours and is fixed in v672.
3. **The starter reward is 250 and the pickaxe price is 250.** Master decided this.
4. **Publish was held until 17:11 UTC today**, then Master gave the word.

## Publish rule (both sides, added by BUFFY 2026-12-13 23:57 UTC)

1. Any save or publish starts by taking this lock: write your side and the time in HOLDER.
2. Publish only after a save that passed, and only while the lock is held by us.
3. Before publishing, the holder reads this file.
4. After publishing, the holder writes the new place version and the time in PUBLISHED, and releases the lock.
5. No publish ever happens while the other side holds the lock.
BETA is published after every major update, because the owner asked for it. Other places stay unpublished until the owner says so.
