# R01 lead follow is capped so the forward join cannot crowd the arc

**What to look for:** PickaxeJuice CONFIG slashFollowMax 0.04; slash caps leadFollow with math.min after CONFIG.slashLeadFollow (0.03) and before the lead follow CFrame move.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 69 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
