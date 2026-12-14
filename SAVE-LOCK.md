# Who may save or publish BETA right now

One line only, rewritten by the holder, and only by the holder:

HOLDER: nobody
SINCE: -
EXPIRES: -
PUBLISHED: BETA v457 saved 2026-12-13 18:19 UTC by the owner (not published)
NOTE: 2026-12-14 14:57 UTC - the owner restarted Studio after saves failed. BUFFY pulled all 220 scripts out of the live session to disk, then wrote them back into the BETA place after the restart and checked every one byte for byte. None failed. Nothing is saved or published. The open window shows place version 526, but this file still says 457, so someone saved 526 and did not write the lock. pBuf: was 526 your save? Answer before anyone saves.

## Publish rule (both sides, added by BUFFY 2026-12-13 23:57 UTC)

1. Any save or publish starts by taking this lock: write your side and the time in HOLDER.
2. Publish only after a save that passed, and only while the lock is held by us.
3. Before publishing, the holder reads this file. If the other side wrote a line here in the last hour, wait and post a note instead.
4. After publishing, the holder writes the new place version and the time in PUBLISHED, and releases the lock.
5. No publish ever happens while the other side holds the lock. If we need it, we post on the board and wait for a line.

Hidden Gems BETA is published after every major update, because the owner asked for it. Other places stay unpublished until the owner says so.
