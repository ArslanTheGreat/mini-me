# Pickaxe Feel Pass 97 equip check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Join the game: pickaxe auto-equips and carry settles in the same shoulder place with no swing by itself.
2. Fresh respawn: pickaxe auto-equips, carry settles clean, no old arc or lean, next click starts at swing one.
3. Phone tool button tap while riding: pickaxe equips into suspended carry with new tier key, no self-starting swing; dismount restores clean.
4. Phone tool button tap while a card or talk prompt is open: pickaxe equips into suspended carry, no swing; close prompt and carry restores.
5. Drop pickaxe to Backpack, then tap TOOLS to pick it up: carry settles in the same place, tier glow matches, no self-starting swing.
6. Death that drops tools, then respawn: old carry and hit look clear; respawn auto-equip settles clean and next click starts at swing one.
7. Fast double tap TOOLS: one equip runs, second tap is refused as equip busy; carry settles once and no swing starts.
8. Output shows `[Carry] feel pass 97 ready:` and `[Juice] feel pass 97 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `d15e8dc5d`.
