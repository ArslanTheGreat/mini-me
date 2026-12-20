# NPC pass 65 round 18

## Fault
A held prompt was dropped out of range and stuck disabled on return.

## Fix
restoreHeldForRelease keeps out-of-range entry until NPC returns in range; model gives talkable on return and no ghost.

TEST ONLY, 0 Studio Play frames.
