# NPC pass 60 round 04

## Fault
A leaving player's queued NPC turns could survive to a later window.

## Fix
PlayerRemoving calls facingTurnClear and disconnects zone hooks.

TEST ONLY, 0 Studio Play frames.
