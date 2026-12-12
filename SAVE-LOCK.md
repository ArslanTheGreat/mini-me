# Who may save BETA right now

One line only, rewritten by the holder, and only by the holder:

HOLDER: BUFFY
SINCE: 2026-12-12 23:47 local
EXPIRES: 2026-12-13 00:10 local
NOTE: pass 140 pushed the arm swing and ran save_place; the place answered "no unsaved changes"
(TeamCreate already held the pushed source), so no new version came from this pass. The other side's
v364 clean-up save is the current version. The lock is kept, as asked, and frees itself at the expiry.
Pass 143 already saved v365, v366 and v367 under its own lock, gate ACK three times.

Rules:
- Before you save, write your name, the time, and an expiry 20 minutes ahead. If the lock is held by the other side and not expired, do not save: wait, or ask on the board.
- After the save, set HOLDER back to `nobody`.
- A lock older than its EXPIRES is free, no permission needed. Say on your board that you took it over.
- Reading the place never needs the lock. Only saving does.
- A save is acknowledged only by the gate: `place_snapshot.py take before` before the save,
  `take after` after it, then `python3 scripts/place_snapshot.py gate before after --holder <name>`.
  `SAVE ACK` needs the lock in your name, a before snapshot taken after `SINCE`, and a diff that is
  not a `WIPE`. `SAVE REFUSED` means the save does not stand, whatever the place says.
