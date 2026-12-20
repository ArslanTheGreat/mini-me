# NPC pass 58 round 18

## Fault
The budget must cap total rays across all NPC look-at checks.

## Fix
takeFacingRayBudget resets once per interval, rejects when empty and decrements before the ray.

TEST ONLY, 0 Studio Play frames.
