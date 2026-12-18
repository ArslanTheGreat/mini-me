# R01 chip pitches off plane so the twist reads struck, not square

**What to look for:** PickaxeJuice CONFIG firstSeamChipPitch 12; weakSpot adds CFrame.Angles(rad(chipPitch), 0, 0) after the 20 deg tilt and before chipColour.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 68 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
