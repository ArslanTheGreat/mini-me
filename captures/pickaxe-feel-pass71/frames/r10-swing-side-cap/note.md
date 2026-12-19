# R10 total swing-start side offset is capped so the start slash stays in the swing lane

**What to look for:** PickaxeJuice CONFIG swingSlashSideCap 0.38; pickaxeHeadPoint caps swingSide with math.min after the stage side shift and before the RightVector offset.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 71 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
