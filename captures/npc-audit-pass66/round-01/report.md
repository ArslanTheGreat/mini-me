# NPC pass 66 round 01

## Fault
TalkBox liveTravelLine counted a hidden-empty travel label as visible.

## Fix
Added empty/whitespace guard to liveTravelLine; model checks hidden, empty and whitespace return nil.

TEST ONLY, 0 Studio Play frames.
