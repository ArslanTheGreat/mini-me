# NPC pass 59 round 04

## Fault
Non-head entries must fall back to cache or safe block, and the head must consume the budget.

## Fix
facingBlocked calls facingTurnAdmit before takeFacingRayBudget and facingTurnFinish after it.

TEST ONLY, 0 Studio Play frames.
