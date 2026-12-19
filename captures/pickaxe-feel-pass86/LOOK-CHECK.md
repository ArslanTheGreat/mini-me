# Pickaxe Feel Pass 86 layer, respawn and pool check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hit a seam with the pickaxe in hand: the narrow hit bar and screen flash stay under the Boofy HUD, talk box, card panel and every open menu. Open a menu in the same frame as a hit: the menu stays on top and the number clears.
2. Respawn one time and five times with the pickaxe in hand: hit bar, flash and numbers still show and fade, and no extra HG_Juice ScreenGui appears in PlayerGui.
3. Disable the juice layer or let the parent HUD hide it, hit a seam: no red errors and no stuck bar. Re-enable it and hit again: bar, flash and number return.
4. Long session with many swings, respawns and rejoins: labels, arcs and hosts do not pile up in HG_Juice or PlayerGui; the count stays fixed and old parts leave.
5. Output shows `[Juice] feel pass 86 ready:`; R6 only, C0 only, no red errors.
