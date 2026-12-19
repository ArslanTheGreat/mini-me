# Pickaxe Feel Pass 99 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Unequip the pickaxe in the middle of a swing: no arc hangs, no lean stays, no delayed sound plays after the tool is gone.
2. Use a bad or older save whose pickaxe Tier is missing or unknown: the pickaxe uses the wood look and sound with no error, and the carry reports wood once.
3. Rejoin while a swing was in flight: on load there is no leftover arc, no leftover lean and no delayed sound from the old session.
4. Check output: `[Carry] feel pass 99 ready:` and `[Juice] feel pass 99 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
5. Target 1 line 5521 was checked on base 362f7a349 and is not a syntax fault; no fix was needed there.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `d19f96a8b`.
