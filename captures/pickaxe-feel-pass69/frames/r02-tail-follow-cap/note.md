# R02 tail follow is capped so the back join cannot shorten the arc

**What to look for:** PickaxeJuice CONFIG slashTailFollowMax 0.03; slash caps tailFollow with math.min after CONFIG.slashTailFollow (0.02) and before the tail follow CFrame move.

**Looks right or off:** Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 69 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
