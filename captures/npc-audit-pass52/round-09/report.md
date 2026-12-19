# NPC pass 52 round 09

## Fault
PlayerAdded called load directly, so a bad profile load threw into server dispatch.

## Fix
PlayerAdded calls pcall(load, player) before sending the open state.

TEST ONLY, 0 Studio Play frames.
