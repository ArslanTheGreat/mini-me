# R03 chip grow is capped so the flake stays small and clears before hit two

**What to look for:** PickaxeJuice CONFIG firstSeamChipGrowCap 1.7; weakSpot caps chipGrow with math.min after CONFIG.firstSeamChipGrow (1.55, clamp 2.2) and before the chip tween.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 69 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
