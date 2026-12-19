# Pickaxe Feel Pass 102 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hold the mouse button on a rock and drag: no swing arc or hit juice starts on the drag; click once gives one clean swing look. Gameplay repeated swings on a held mouse press are a protected MineLifeClient owner item reported in the doc.
2. Put two pickaxes in the Backpack and swap them quickly one after the other: only the equipped one carries, no second attach is left behind and no ghost pickaxe sits in hand.
3. Make a swing land exactly when the server changes the tool under the player: carry ends clean with no orphan pose and no swing arc, sound or delayed effect left running.
4. Check all eight tiers (wood, stone, copper, iron, gold, crystal, obsidian, uranium) in hand and stowed: the head sits on the shaft the same way, with no tier where the head floats or sinks into the grip.
5. Check output: `[Carry] feel pass 102 ready:` and `[Juice] feel pass 102 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `61a425065`.
