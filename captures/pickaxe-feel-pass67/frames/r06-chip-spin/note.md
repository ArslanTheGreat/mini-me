# R06 chip twists 45 degrees as it fades

**What to look for:** PickaxeJuice CONFIG firstSeamChipSpin 45; weakSpot chip tween adds CFrame = part.CFrame * CFrame.Angles(0, 0, rad(45)) so the flake twists while fading.

**Looks right or off:** Looks right in the source mockup for r06-chip-spin (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 67 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
