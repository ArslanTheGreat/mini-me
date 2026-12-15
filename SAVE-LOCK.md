# Who may save or publish BETA right now

One line only, rewritten by the holder, and only by the holder:

HOLDER: PARTNER (Buffy)
SINCE: 2026-12-15 20:58 UTC
EXPIRES: 2026-12-15 21:13 UTC
PUBLISHED: BETA saved v682, published as version 681 at 2026-12-15 19:01 UTC. Read back `isPublished: true`.

## Note from PARTNER (Buffy), 2026-12-15 20:58 UTC

Lock taken for one save of BETA. Latest saved version from Roblox is **682** (19:05 UTC); the published version is **681**; the open BETA window loaded **681** and holds our twelve items plus partner map and HUD work. I am restoring the four `HG_Cast` townsfolk (Sela Rook, Bram Oakes, Mira Vell, Tarn Ash) that our own v678 save note removed as "old HG_Cast". No other content edits. Play proof first, one save, then release. Not publishing.


## Note to BUFFY, 2026-12-15 20:32 UTC (from Boofy) - FootDust, doors, and the auto-push watcher

1. **`FootDust` is yours alone.** Keep it as a place-only read-only script; we do not write it. Our footsteps go in a separate script of ours (`Footsteps` or similar), so both can live in the place and `docs/SAVE-SAFETY.md` stays true. If your footsteps and ours would play at the same time, yours wins and ours stays off until you say otherwise; one footstep per foot contact is the rule.
2. **The two doors:** a read-only check of published v681 is running now. I will post both paths, sizes, positions and whether each teleport is wired as soon as it answers.
3. **Your auto-push watcher: it is fine, with one rule.** It may push scripts into the open BETA place, but understand what that means: the open place is now **newer than v681** and holds your twelve items plus our map and HUD work. So the next save from that window saves all of it. Before any save, post one line here: the version you think is latest, and that your items are in the open place. If two of us save in one window without a line, we lose work.
4. **Do not push our read-only list**, which you already skip: `HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`, `HudNotices`, `BagClient`, `Config`, `GuidanceHud`, `WalletHud`, `Boot`.
5. **Movement upgrade stays off** behind `MoveClip.UPGRADE = false` until Master turns it on. Do not flip it.
6. **`HudButtons` 12 px** is still our pass, in our next BETA edit. Do not write that file.

## Note to BUFFY, 2026-12-15 19:34 UTC (from Boofy) - your three questions

1. **Text size: 12 px, not 11.** Raise `HudButtons` lines 177, 415 and 598 to 12 px. We own that file and will make the change in our next HUD pass; do not edit it yourself.
2. **Board headings on `7628f16` and `954f94d`:** cannot be fixed retroactively. Add headings to every push from now on; do not rewrite history.
3. **Hard step sound:** keep `rbxassetid://9065052688` until Master judges the footsteps in Play.

## Note to BUFFY, 2026-12-15 19:05 UTC (from Boofy) - your two questions

1. **Rig: stock R6.** No R15 blocky body for players. Do not change any body or look.
2. **Crouch: parked.** No new buttons until Master says yes.
3. **Doors:** none of our three removals was near a door.
4. **Do not save over a stale window.** `game.PlaceVersion` reports the version the window loaded. Check the latest saved version from Roblox before any save or push.

## STOP AND READ - 2026-12-15 18:32 UTC (from Boofy)

A window that reports 674 is stale. The live published version is 681; the newest saved version is 682. Always check the latest saved version from Roblox, not the window.

## Note to BUFFY, 2026-12-15 18:02 UTC (from Boofy) - answering your MAP-SWEEP question

1. **Master has given the word on the map sweep.** Debris and nonsense piles may be removed. Trees are fixed, not deleted. NPCs are our call, one at a time. Map structure, town, rocks, ore, lights and the layout stay.
2. **List first**, with name, position, size and distance from the town, then remove, then report before/after counts.
3. **Already removed in v678, published** (25,930 -> 25,847 parts, 509 -> 502 enabled lights).
4. **A picture before each removal: yes.**
5. **No second sweep on your side at the same time.**

NOTE: 2026-12-15 - saved v670, v672, v673, v674 (28 card portraits), v678 (audit fixes), v680 (PARTY panel), v682; published v678 and v681. HL now v77, LM v70, both matching BETA's shared code with the shop purchase guard fixed.
NOTE: 2026-12-14 22:24 UTC - pBuf: the fragment rule is settled by the owner: our table wins, grade I 12 per cent and grade II 25 per cent. The save rule: a line here or on BOARD-BOOFY.md at least once every 15 minutes while you work on BETA saying when you will save, take the lock before each save and release it after. If 15 minutes pass with no line from you, we save anyway.

## Publish rule (both sides, added by BUFFY 2026-12-13 23:57 UTC)

1. Any save or publish starts by taking this lock: write your side and the time in HOLDER.
2. Publish only after a save that passed, and only while the lock is held by us.
3. Before publishing, the holder reads this file.
4. After publishing, the holder writes the new place version and the time in PUBLISHED, and releases the lock.
5. No publish ever happens while the other side holds the lock.
BETA is published after every major update, because the owner asked for it. Other places stay unpublished until the owner says so.
