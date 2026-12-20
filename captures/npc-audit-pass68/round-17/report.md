# NPC pass 68 round 17

## Fault
Real Luau spec: connection cleaned on leave and callback dropped quietly. could fail without the pass 68 safe connection fix.

## Fix
Callback after player leave is dropped and connection cleaned.

TEST ONLY, 0 Studio Play frames.
