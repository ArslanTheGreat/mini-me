# Carry basis built in torso space

**What to look for:** carryBasis rotates REST_HEAD_UP and the grip by torso rotation; handle matrix uses passGripWorld + passHeadWorld * C1.

**Looks right or off:** Looks right in the source mockup: when the character turns, the sling turns with the torso and the head stays along world up. Confirm in Play.

Source mockup drawn from the pass 74 code values. Not a live Studio Play frame; confirm in Play on TahaLaptop.
