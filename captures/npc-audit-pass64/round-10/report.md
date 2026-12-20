# NPC pass 64 round 10

## Fault
Restoring the guide while a hint is busy must republish the live rect.

## Fix
RenderStepped republishes on hidden to visible transition and clears on visible to hidden.

TEST ONLY, 0 Studio Play frames.
