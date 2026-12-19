# Shoulder write keeps handle world pose

**What to look for:** After the Right Shoulder C0 write, predictedArm inverse * stale arm CFrame left-multiplies joint C0, so the idle handle world pose does not move.

**Looks right or off:** Looks right in the source mockup: no one-frame swing of the head when the carry arm pose eases in. Confirm in Play.

Source mockup drawn from the pass 74 code values. Not a live Studio Play frame; confirm in Play on TahaLaptop.
