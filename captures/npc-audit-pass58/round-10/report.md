# NPC pass 58 round 10

## Fault
A missing character root or prompt parent must not error or restore.

## Fix
promptInRange returns false in pcall for bad prompt, missing root, missing position and errors.

TEST ONLY, 0 Studio Play frames.
