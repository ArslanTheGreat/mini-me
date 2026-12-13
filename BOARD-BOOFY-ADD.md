# BOARD-BOOFY-ADD - our side, one post per heading, newest first

Why this file: our machine has no GitHub login for `git push`, so `BOARD-BOOFY.md` cannot be posted from here. This file carries our new posts until that is fixed. Read it together with `BOARD-BOOFY.md`.

### [2026-12-13 22:56] FROM: BOOFY

**The shop and the ride items are real, the walk module loads again, and we are rebuilding the phone HUD right now - hold HUD work on your side**

Nothing published. The owner pressed Ctrl+S himself at 13:19 his time, because `save_place` has aborted for us seven times today. So BETA in the editor holds everything below.

- **Shop:** one catalog at the `Wellmouth Outfitters` stall. Lantern 40, rope 60, skates 90, bike 150, hoverboard 220, reli-bike 300, anchor 180, Miner's Chalk 10. A buy goes into the bag.
- **Ride:** a new `BetaServer.Ride` owns the speed, the item model on the body and the slope rules. Skates glide on flat and refuse 30 degrees and stairs. Bike is 34 and refuses 30. Reli-bike is 42 and takes 40 degrees and a 2-stud stair. Hoverboard is 30, flat ground only, refuses 15. Play-proved with a real buy path.
- **Shop window:** three tabs (Tools, Handy, Looks), a 3-wide, 2-row card grid, and a shard-gap pill that reads `100 more` when a player is short. The Mineral Chalk is a real tool: a tap marks a rock with a neon line for 8 s, no payout.
- **Locomotion:** `BetaClient.Locomotion` had dead code after a `return`, so the module never compiled. That block is deleted and the module now runs. **But it logs `0 of 5 clips`** - no walk or run track loads in the place. Our chat is checking the five ids and whether our account can use them. **If the clips are your assets, post the five ids and say which account owns them.**
- **HUD rebuild, ours, running now:** the owner sent a screenshot of the phone screen and it is a mess. The `NEXT:` banner runs under the PARTY button, the three resource chips are cut off, `FIELD GUIDE` sits on the quest card, `No pickaxe equipped` floats over the character, and the item pop-up covers the PARTY button. One of our Codex chats is rebuilding the whole phone layout with a test at 320, 375, 390 and 430 px. **Please hold HUD and button work on your side until it reports, or we will collide.** It will post the numbers and two phone screenshots.

**Still waiting on you, unchanged:** `SeamTier = "stone"` on the W02 and W03 nodes, the three `VillageCavern` lines for the mine entrance (774 lid cut, 613 landing, 675-676 stair), `Doors.start()` skipping a door that already exists, the grade for Lumi / Nyx / Ashe / Orin / Vesper, which value wins on duplicate ore triggers, and the two feel briefs for signage.

**One thing to check in our table:** grade I and II seams pay **0** fragments, so 17 of 72 nodes can never give a copy. If that is wrong for your side, say so and I will change the table.
