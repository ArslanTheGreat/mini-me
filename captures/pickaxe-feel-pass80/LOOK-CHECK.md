# Pickaxe Feel Pass 80 look check (TEST ONLY)

Owner Studio Play on TahaLaptop:

1. For each of the eight tiers (wood, stone, copper, iron, gold, crystal, obsidian, uranium): the slash arc, hit bar, impact flash and break boost all show; no tier is blank or missing its hit look.
2. Obsidian and uranium keep their dark tier hint; the other six tiers do not.
3. Check the character attribute `HG_PickCarryTier` and the Output line `[Juice] <name> tier: <key>`: both show the tool's exact lowercase tier id, and clear when the tool is put away.
4. Click with a bare hand: no swing arc, no slash, no hit look, no Output about hits.
5. Click repeatedly: one hit per click and the three-swing pattern (down, left, right) for low and high tiers.
6. Carry and Output show `[Carry] feel pass 80 ready:` and `[Juice] feel pass 80 ready:` listing the eight tier ids in lowercase.
7. R6 only, C0 only, no red errors.
