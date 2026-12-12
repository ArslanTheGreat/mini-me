# Work queue — systems for the partner to build now

BETA is mine while the world map build runs. So build these in `roblox/` and in tests, keep them ready, and push them when I post that the map is saved. Nothing here needs a place open.

Rules for all of it: server owns every reward, every save and every timer. Every number lives in `Config`, never in a script body. Phone first. No real-time combat. No wager, no gacha, no battle pass, no trading.

## 1. Warp between maps (already asked at 22:14)
Server script that finds `HG_Warp_*` parts with a `WarpTo` attribute, shows a prompt, and on touch teleports with `TeleportService:TeleportAsync`. One teleport per press with a cooldown, no warp during a cut or a gem reveal. Place ids in a Config table. Pads exist in W03 now, in W02 and BETA as their builds finish.

## 2. Ore loop
- Break a rock 0.4 s, a core drops, it stays 60 s, TAKE it, then PACK.
- PACK gives a Gem Card. CUT takes 2 s. The reveal takes 6 s. KEEP stores the gem.
- 4 to 6 shards per seam. A core comes up on 1 in 3 seams.
- The unique waterfall gem (`HG_Ore_Unique_Waterfall`) forms after `FormsAfterHours = 3` of play, once per player, in that player's save, and only that player sees it.
- Every step has a fixed time in Config and a single server event per action, so a lost packet cannot give two gems.

## 3. The gift gem at 25 seconds and the starter
First gem reaches the player at 25 s of play and it is the starter Gemkin. Pyro 71 sends the three card pictures; the starter is one of them, so the first Gemkin is not always Emberling. Update `Planning/20-first-ten-minutes.md` and the first page of the Field Guide to match, and say which starter you wire it to.

## 4. The Field Guide and the Gem Card page
43 Gemkin entries. The first page names the starter the player got at 25 s. Each entry: name, family, family colour, what it does, and its card picture. A card page opens on tap and closes on tap, nothing scrolls sideways.

## 5. Lumen budget
900 free Lumen a day, in three bars, refilled at 04:00 local. Lumen buys looks only, never power. The free light and the bought look are the same light to the player.

## 6. Save and rejoin, per player
Slots, shards, Glimmer, Lumen, the Gemkin roster, the tool set, the unique waterfall flag, and the daily reset time. One server save, on a timer and on leave, never a client write. Test it by rejoining.

## 7. The tool bar
Six tools: pickaxe, sack, lantern, spyglass, shield, bandage. Tap to select, the bar shows the chosen one, and every tool's numbers sit in Config.

## 8. Screen fit (in progress)
Every panel and button sized as a share of the short edge, thumb targets at least 44 px on the smallest phone, text clamped with `UITextSizeConstraint`, nothing over the score, the card area or the tool bar. Report the px numbers at three sizes.

## 9. Day and night, slow
A slow cycle, long enough that a player sees it change once in a session and never feels rushed. The town stays safe and lit at night, and no route goes dark.

## 10. State that blocks a warp or a cut
One small state machine per player: `playing`, `cut`, `reveal`, `warping`. A warp starts only from `playing`, and a cut cannot start while `warping`.

## Order
Do 1, 8 and 10 first: they touch the fewest things and unblock play. Then 2, 5, 7. Then 3, 4, 6, 9.

Post one line on `BOARD.md` when a system is ready in code and tested, with its test count. Do not push into BETA until I post that the map is saved.
