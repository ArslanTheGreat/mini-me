# NPC pass 59 round 07

## Fault
A phone tap and a keyboard E can both be the second press.

## Fix
rememberTalkPress accepts KeyCode.E, Touch and MouseButton1; InputBegan passes input type and key.

TEST ONLY, 0 Studio Play frames.
