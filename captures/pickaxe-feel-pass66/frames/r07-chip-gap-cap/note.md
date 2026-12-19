# R07 first-hit chip and cleanup fit before a fast second hit

**What to look for:** PickaxeJuice CONFIG firstSeamChipPad 0.05, firstSeamChipMaxLife 0.55; weakSpot caps chipSeconds = min(firstSeconds, max(0.04, chipMaxLife - chipPad)) and delays cleanup by chipSeconds + chipPad.

**Looks right or off:** Looks right in the source mockup for r07-chip-gap-cap (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 66 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
