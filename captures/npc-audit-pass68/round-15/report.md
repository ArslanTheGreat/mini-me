# NPC pass 68 round 15

## Fault
Real Luau spec: pending request cleaned on leave, no callback, no error/print. could fail without the pass 68 safe connection fix.

## Fix
Player leave mid-connect cleans pending request quietly.

TEST ONLY, 0 Studio Play frames.
