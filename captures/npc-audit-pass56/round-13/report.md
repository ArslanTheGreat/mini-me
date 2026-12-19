# NPC pass 56 round 13

## Fault
Closing the hint while riding could overwrite the ride speed.

## Fix
giveWalkBack skips saved speed restore while riding and clears saved state.

TEST ONLY, 0 Studio Play frames.
