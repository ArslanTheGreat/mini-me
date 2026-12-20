# NPC pass 58 round 19

## Fault
No raycast is allowed when the shared budget is spent.

## Fix
When takeFacingRayBudget fails, facingBlocked returns cached boolean or true before the raycast line.

TEST ONLY, 0 Studio Play frames.
