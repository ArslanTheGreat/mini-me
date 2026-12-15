# ULTIMATES - the three unwired families

## 1. What exists

`shared/Ultimate.luau`: charge `cut = 12`, `fight = 8`, `cap = 100` (lines 19-23); `COOLDOWN = 45` (line 24); `CINEMATIC = 3.5` (line 25). The family table is lines 44-72. Wired: Ember (46), Tide (54), Umbra (62). Unwired: Verdant (69), Gale (70), Radiant (71). `WIRED_FAMILIES = 3`, `TOTAL_FAMILIES = 6` (142-143). The table has six families, not five.

Today an unwired family: `canFire` returns false, "not wired yet" (103-109); the bar shows the real charge percent (128-130); `GirlUltimate.apply` returns "not wired" (107-110); no effect, no cooldown, no charge spent.

## 2. The three to wire

**Verdant - Root Answer.** Green roots burst from the nearest seam and hold it open for 8 s. Mining: every seam you hit inside 18 studs takes 2 hits per swing, so a 3-hit seam breaks in 2 swings. Movement: none. Cost: reuse the v666 landing chunk pool, tinted green, 8 chunks at the seam; reuse foot dust and the green lamp colour; 0 new parts, 0 textures, 0 GUI.

**Gale - Long Wind.** The sprint wind stays on for 6 s and the player gets one extra air jump. Mining: none. Movement: no speed change; walk 18 and sprint 26 stay; the extra air jump uses the existing double-jump path. Cost: reuse the v666 wind emitters (32 streaks), no new parts; one extra jump flag.

**Radiant - Dawn Hold.** A warm ring of lamp light marks the ground for 8 s. Mining: the next core cut pays one grade higher. Movement: the next fall is caught once, with no damage. Cost: reuse the v666 landing ring, tinted warm; reuse lamp colours; 0 new parts, 0 textures, 0 GUI.

## 3. The rules they must not break

Walk 18, sprint 26, the 29/0.53 burst, the locked turn, the three-hit pickaxe, the cards' buffs, the economy, the HUD (that is Boofy's) and the mine.

## 4. The one HUD question for Boofy

No new HUD. Our wiring reads the existing `HG_UltCharge` value; Boofy's bar stays as it is.

## 5. The proof per family

- **Verdant:** print `charge 100 -> 0`, `duration 8.0 s`, `seams 3`, `hits per swing 2`; one frame of green chunks at a seam.
- **Gale:** print `charge 100 -> 0`, `duration 6.0 s`, `wind bursts 1`, `air jumps 1`; one frame of the wind and the air jump.
- **Radiant:** print `charge 100 -> 0`, `duration 8.0 s`, `cores upgraded 1`, `falls caught 1`; one frame of the warm ring.

## 6. The order

Verdant first, because it shows mining changing and mining is the game. Gale second, because movement feel is next. Radiant third, because it is the utility one. This sits after `plans/FIRST-30-SECONDS.md` and `plans/FIRST-REWARD.md`.
