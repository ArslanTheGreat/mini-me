# R06 dark tier chip hint is capped so it stays a hint

**What to look for:** PickaxeJuice CONFIG firstSeamChipDarkCap 0.06; weakSpot caps darkHint with math.min after CONFIG.firstSeamChipDarkHint clamp 0.2 on dark tiers only.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 68 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
