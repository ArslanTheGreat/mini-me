# NPC pass 56 round 04

## Fault
Click attach and prompt triggers both need per-player acquire and close.

## Fix
Use acquireHold on both open routes and closedBusy releaseHold on X close.

TEST ONLY, 0 Studio Play frames.
