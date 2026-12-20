# NPC pass 68 round 14

## Fault
Real Luau spec: same key twice returns one connection, callback fires once. could fail without the pass 68 safe connection fix.

## Fix
Double connect same key is idempotent with one callback.

TEST ONLY, 0 Studio Play frames.
