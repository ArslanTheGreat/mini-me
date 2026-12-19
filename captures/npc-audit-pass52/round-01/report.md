# NPC pass 52 round 01

## Fault
A second walkLoop on the same model added a duplicate tracked entry, so two movement updates and table growth ran for one NPC.

## Fix
People.walkLoop calls untrack(model) before inserting its entry.

TEST ONLY, 0 Studio Play frames.
