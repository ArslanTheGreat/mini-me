# NPC pass 68 round 13

## Fault
Real Luau spec: missing signal connects once after Heartbeat retry. could fail without the pass 68 safe connection fix.

## Fix
Late-joining object connects once on Heartbeat retry.

TEST ONLY, 0 Studio Play frames.
