## Arslan summary: passes 75 to 109 in one look

This is a lane close-out with no new behaviour, 0 Studio Play frames, R6 only, C0 only.

### What changed for a player
- The pickaxe rests on the shoulder and carry motion blends cleanly with idle, walk, run, jump and land. It stows cleanly on teleport, seat and ride, and never keeps a stuck pose after a swap, drop, death, respawn or rejoin.
- One click makes one swing and one arc, with the three-swing rhythm down, left, right. The rhythm resets clean on pause, respawn, tier swap, drop, pickup and rejoin.
- All eight tiers look, sound and feel distinct. Better tiers swing sooner, from 0.900 seconds at wood to 0.703 seconds at uranium, and a tier swap clears the old arc and sound and uses the new tier at once.
- Phone layout now scales hit numbers, arcs, bars and flashes. Mouse and touch share the same drag guard, focus loss clears cleanly, two fingers keep drag lock, and opening a panel clears hit numbers.
- Hit look is stronger and clearer: hit numbers, cracks, rings, dust, rare core banner, pooled hit sounds and a heavier top-tier tone and bigger visual arc. Hit reach stays 13 studs, so 13.2 studs never lands.
- Juice per-hit diagnostic lines are silent; ready lines print once per session; genuine faults still print every time, even after the ready line and twice in one second. A non-pickaxe tool or lantern carries nothing, shows no arc, plays no pickaxe sound and moves no pickaxe head. Rapid equip swaps, thirty tier swaps, and leaving mid-swing all clean up with no leaks, and the next rejoin swings once on the first click.
- Normal player words such as Ready? and Get ready still show in full; only pass markers and ready marker text are hidden from HUD, cards and prompts.

### Open decisions on Arslan's side
- Curve option A, B or C for tier prices and swing gaps. No ladder value was changed; all three options stay on the table.
- Protected faults that stay report only: per-swing fight lines in Output, the missing-mesh build line, and owner calls in protected files.
- Pass 98 Part A sync: map copies of PickaxeLadder, PickaxeSwing and PickaxeTiers differ from BETA. Owner and Boofy decide.
- MineLifeClient calls: mouse press repeat, touch-only drag cancel in finishPress, and no reset listener. Protected file, report only.
- Grip: the in-hand grip on the Y-long mesh uses size.X in protected Pickaxe.luau for all eight tiers. Owner decision.

### Studio checks owed
- On TahaLaptop and the owner's phone, R6 only, C0 only: carry and swing on all eight tiers, phone layout, swap, drop, pickup, teleport, death, respawn and rejoin.
- Two players at the same seam at the same moment: one break and one core between them.
- Lantern in hand: no arc, no pickaxe sound, no pickaxe head movement, lantern still works.
- 30 tier swaps in 10 seconds, leave mid-swing then rejoin first click.
- Ready? and Get ready lines show; repeated fault prints after ready; no marker or ready text in any HUD, card or prompt.
