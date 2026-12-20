# NPC pass 62 round 03

## Fault
Held prompt restore needed release, range and gate checks.

## Fix
restoreHeldForRelease enables only in range and clear of gates; reset clears hold state.

TEST ONLY, 0 Studio Play frames.
