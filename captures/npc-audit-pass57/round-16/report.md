# NPC pass 57 round 16

## Fault
Look-at ray must test world blocks, not the walker or player body.

## Fix
facingBlocked uses RaycastParams Exclude with walker model, root and all player characters.

TEST ONLY, 0 Studio Play frames.
