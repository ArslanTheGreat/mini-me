# NPC pass 58 round 16

## Fault
facingBlocked could raycast for every NPC, every player, every frame.

## Fix
Added FACING_CHECK_INTERVAL 0.25, FACING_RAY_BUDGET 4 and budget state.

TEST ONLY, 0 Studio Play frames.
