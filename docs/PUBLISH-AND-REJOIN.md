# PUBLISH AND REJOIN - the gate, the publish, and the proof

Short runbook. This desk never publishes. Only Master does, on his own machine, after he says
publish in his own words. `plans/SAVE-REJOIN.md` holds the full save reading.

## 1. The publish gate

1. **Master** says "publish" in his own words. No plan, board line or agent message opens this gate.
2. **Build chat** confirms the pass is whole: no half-built feature, no unfinished edit, no parked work (movement locked at v635; mine, chibis, card art and phone HUD stay parked).
3. **This desk** runs `python3 -m unittest discover -s scripts/test`. Every failure must be named
   with an owner and a verdict; no unexplained red.
4. **Build chat** saves the place in Studio and reports the exact version. **This desk** records it in `docs/SAVE-ACKS.md` with date, place, version, `-` if no repo hash exists, and what changed.
5. **This desk** writes the version-history note from that row: the version name and notes for Studio, and one line in the day page. Commit and push it before publish.
6. **This desk** checks `python3 scripts/day_page.py --write` and `python3 scripts/day_page.py --check`
   pass, so the newest SAVE ACK version is the one Master is about to publish.

## 2. How to publish (Master's Studio session)

**This desk and the build chat never publish. Do not press Publish for us.**

1. On Master's machine, open the BETA place in Studio and stop any Play test.
2. Choose **File > Publish** (older Studio labels it **Publish to Roblox**).
3. Select **Publish**, enter the version name and notes from the SAVE-ACKS row, then select **Publish**.
4. When it finishes, Master says one line: **`Published BETA v<version>.`** Studio's version history must show that version. This desk records the line and does not claim a publish before it.

## 3. The rejoin proof

Run by **Master or a tester** on one device, one player; **this desk** reads the copied output.

1. Join. Read `ReplicatedStorage.BetaClient.SaveMode` = **`datastore`** and `SaveState` = **`ready`**.
   Any other value stops the test.
2. Read the before numbers: player attribute `BETA_Shards` = **N**, and the full `Save.summary`
   line: `cores=<A> shards=<N> glimmer=<B> lumen=<C> pick=<D>` (plus `girls=<E>` if shown).
3. Earn a known amount: mine **3 nodes**, or take and cut **1 core**. Read `BETA_Shards` = **N'**
   and the new `Save.summary`.
4. Wait for the save: the server output must show
   `[Save] wrote profile for <name> cores=<A'> shards=<N'> glimmer=<B'> lumen=<C'> pick=<D'>`.
   `retry` or `conflict` here means the test fails early; copy the warning and stop.
5. Leave fully to the Roblox home screen (not a respawn). Wait **30 s**.
6. Join again. Check `SaveMode` = **`datastore`**, `BETA_Shards` = **N'**, and full `Save.summary`
   equals the saved line: `cores=<A'> shards=<N'> glimmer=<B'> lumen=<C'> pick=<D'>`.
7. One line proves it: **the `Save.summary` numbers before leaving equal the numbers after rejoin,
   and the `shards=` value equals `BETA_Shards`**. Copy that line and the `[Save] wrote profile` line.
8. Repeat on a second server (join A, earn, leave, join B) for the lock case. Join, earn nothing,
   leave and rejoin for the no-action case; until `Save.leave` is wired, that case fails by design.

## 4. If the data is gone

1. **Stop.** Do not join again, earn, press Save, or press Publish.
2. **Do not overwrite the key.** No `SetAsync`, no manual DataStore edit, no reset, no hand retry.
   Leave the key and its metadata exactly as they are.
3. **Print the version and the revision it expected:** `game.PlaceVersion` and the `expected` value
   from `Save.luau`'s session (the `saveRevision` the write compared against). Copy the full `[Save]`
   warning and any `conflict` state.
4. **Tell Master before touching anything else.** Wait for his word; a `conflict` session is
   already unwritable and must not be "fixed" by hand.

## 5. What tells us it worked

- **Publish:** Studio version history shows the version; Master's line says
  `Published BETA v<version>.`; `docs/SAVE-ACKS.md` newest row names that version.
- **Rejoin:** `SaveMode = datastore`, `SaveState = ready`, `BETA_Shards` before = **N'** and after = **N'**, and the full `Save.summary` line matches: `cores=A' shards=N' glimmer=B' lumen=C' pick=D'`.
- **Save log:** `[Save] wrote profile for <name> cores=A' shards=N' glimmer=B' lumen=C' pick=D'`;
  no `retry`, no `conflict`, and at least 30 s between leaving and rejoining.
- **Tests:** full suite count with no new red; check the numbers, not the feeling.
