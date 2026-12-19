# NPC pass 52 round 16

## Fault
Shared, HudLayout and CloseButton waited with no timeout, and a missing module errored at boot.

## Fix
Waits are bounded at 10 s and 5 s and the script returns {} quietly when either module is missing.

TEST ONLY, 0 Studio Play frames.
