# NPC pass 56 round 12

## Fault
Opening a hint while riding zeroed WalkSpeed and blocked the ride.

## Fix
stopWalk returns before saving or zeroing when ridingNow is true.

TEST ONLY, 0 Studio Play frames.
