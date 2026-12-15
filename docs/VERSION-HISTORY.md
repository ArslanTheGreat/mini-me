# VERSION HISTORY

1. **The rule.** Never use Studio's Version History window while the live BETA place is open in the same session. Clicking through that window can put an old copy into the open place, so the session shows old work and the next save writes it back.

2. **What to do instead.** To read an old version, open it in a second Studio session or read it from the export of the place. Copy script text only. Never press Restore. Never press save on that copy.

3. **The one mistake to check.** When something looks old, check whether the open window is the cloud place or a local copy. The title says `[BETA]` or the place name for the cloud place; a local copy says the file name, and `game.PlaceId` is 0. Close the copy without saving, then open the cloud place again.

4. **The save rule.** Never save a session you did not open from the cloud place this session.

5. **Where it is written.** This is rule 7 in `docs/SAVE-SAFETY.md`, row `version-history` in `docs/STANDING-RULES.md`, and it starts now on both boards.

6. **The guard.** `tools/deploy.py` and `tools/beta_push.py` read `game.PlaceId`, `game.GameId` and `game.Name` before the first write. They refuse unless `PlaceId = 102583151469622` and `GameId = 10783977372`. The only bypass is `--allow-non-beta`, which prints a loud line; it may not be used for BETA. The test fakes the ids by patching `deploy.place_identity`: live ids write, `PlaceId = 0` refuses, and a wrong non-zero place id refuses. It cannot read the window title, so a copy that keeps the cloud ids still passes; the title check stays manual.
