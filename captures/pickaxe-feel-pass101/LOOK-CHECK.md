# Pickaxe Feel Pass 101 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Die in the middle of a swing, then respawn: no ghost carry, no leftover lean, and the first swing after respawn starts from down.
2. Teleport or change zone while the pickaxe is stowed: the stow pose and tier key stay, with no snap to the hand.
3. Swap tier while the pickaxe is stowed: the stowed look uses the new tier, with no pull forward and no swing.
4. Die and respawn: no old sound, arc or delayed callback from before death fires, and the next swing uses the held tier.
5. Check output: `[Carry] feel pass 101 ready:` and `[Juice] feel pass 101 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `78b632d6d`.
