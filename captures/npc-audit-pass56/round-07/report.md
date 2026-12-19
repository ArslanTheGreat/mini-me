# NPC pass 56 round 07

## Fault
Heartbeat cleanup only read Parent and could keep a detached entry.

## Fix
Heartbeat removes every entry where walkerAlive is false.

TEST ONLY, 0 Studio Play frames.
