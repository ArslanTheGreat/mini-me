# LIVE-MINING-WIRING-PLAN - how to fix the live mining wiring when the owner says go

Added 2026-12-17 by Buffy (repo-side plan for the next model). This is a planning file only.
No Studio work, no live place edit, no save and no publish were done. The owner has NOT yet
said go on the fix.

## Repo-side fix landed (2026-12-17, TEST ONLY)

The owner said go. The repo side took **Option A**: `projects/hidden-gems-beta/src/shared/Roster.luau`
now carries the live 50-girl mining table (43 Roster ids plus the 7 `notyet` girls `roselle`,
`isolde`, `nellmoon`, `sakura`, `oren`, `vireo`, `halo`) and attaches `girl.mining` to every row
(`tier`, `rarity`, `mineral`, `role`, `Power`, `Speed`, `Luck`, `Endurance`, `total`,
`personality`, 2 `abilities` with name/type/quality/bonusPercent/effect/offline). `Roster.all`
now holds 50 girls with `.mining` and 100 abilities; `Roster.placed()` still holds the 43 world
girls and `Roster.unplaced()` holds the 7 notyet girls. `pippa`, `anwe`, `lyn` and `letty` keep
both first-ability names (repo Roster sentence plus live mining-table name); the canonical call
stays open. `scripts/test/test_live_mining_wiring.py` fails on the old Roster (0 girls with
mining) and passes on the fix. The live-only scripts were not copied into the repo and the live
place was not edited: live Studio read-back and one Play check are still needed.

## Sources

- `docs/GIRLS-LIVE-AUDIT.md`: audit summary for BETA place `102583151469622`, place version 755.
- `docs/GIRLS-LIVE-READ-RAW.md`: raw read-only Studio scan of the same place and version.
- The v689 dump note in `docs/GIRLS-LIVE-AUDIT.md` (owner file `GEMKIN-ROSTER-DUMP-2026-12-16.txt`).
- Repo side: `projects/hidden-gems-beta/src/shared/Roster.luau` (43 girls, no `.mining` field).
- Facts below are from those files. The live place was NOT re-read from this repo and may be
  newer than v755 (SAVE-LOCK.md shows later saves). Re-read live source before any edit.

## What the bug is

- Live `ReplicatedStorage.Shared.Roster` has 43 girls and no `.mining` field and no
  `ABILITY_PLAN` field.
- Live `ReplicatedStorage.Shared.GemkinMining` has a 50-girl table (the 43 Roster ids plus 7
  extra ids) with 100 abilities (2 per girl).
- Live `ServerScriptService.GemkinMine` reads girls through `Roster.byId[id].mining` and
  `girl.mining`. With no `.mining` field, the runner sees zero girls.
- Live source results recorded by the audit: `GemkinMine.abilities` is empty, `stats` returns
  nil, `swing` returns progress 0 / luck 0 / endurance 1, `swingCycle` returns
  `Config.hitInterval` 0.4, `cutsText` returns nil.
- The same missing field hits other live readers: `ServerScriptService.BetaServer.Party`
  falls back to Roster rarity/tier because it reads `row.mining`;
  `StarterPlayer...BetaClient.HudButtons` returns early from `crystalCard` because it reads
  `girl.mining`.
- Live `GemkinPools` requires live `Roster`; the v689 dump header says its 12 rows resolve to
  0 girls at runtime for the same reason. The audit says live `GemkinPools` reads
  `GemkinMining` directly for tier/rarity.
- No live script assigns `.mining`: all 239 scripts were scanned for `GemkinMining`, `.mining`
  and `mining =`. The 50-girl table exists only as data in live `GemkinMining` (also seen at
  `ServerStorage.HG_TempCheck.Roster` in the v689 dump).

## Live scripts involved (as far as the audit shows)

At the time of the audit, all 10 named scripts were live-only and were NOT in repo `projects/hidden-gems-beta/src`. Since then `GemkinPools`, `GemkinGuidebook`, `GemkinPanel` and `GuidePanel` are in repo (`45d6f17a`, `b47da5f1`); `GemkinMining`, `GemkinMine`, `GemGrowth`, `OreRevamp`, `Guide` and `Party` are still live-only. "Unknown" means the audit does not say.

| live script (live path) | audit says it does | unknown |
| --- | --- | --- |
| `GemkinMining` (`ReplicatedStorage.Shared.GemkinMining`, ModuleScript, 14,637 chars) | 50-girl mining table: 43 Roster ids + 7 extra; tier 1..5, rarity Common..Diamond, mineral, role, level 1, Power/Speed/Luck/Endurance, total, personality, 2 abilities per girl (name, type passive/triggered/conditional, quality 1..20, bonusPercent, effect, offline flag). Comment: "Round 1 audit: full 50-girl mining table, moved from a retired ServerStorage probe." | authoring source; exact exported field/function names beyond the table rows |
| `GemkinMine` (`ServerScriptService.GemkinMine`, ModuleScript) | The one ability runner and stat-to-result module: stats, level multiplier, swing damage, swing cycle, ability bonus, rare chance, idle work, cuts text. Reads `Roster.byId[id].mining`, `girl.mining`, and `Roster.ABILITY_PLAN` for channel/condition overrides. Live `Roster` has no `ABILITY_PLAN`. Its own key numbers are in the audit (progressFactor 0.05887, cycleSeconds 0.58, speedWeight 0.5, tierReference, luckK, qualityMax 20, endurance numbers, hitInterval 0.4). | exact source lines that read `.mining`; how it expects the `.mining` shape to look |
| `GemkinPools` (`ReplicatedStorage.Shared.GemkinPools`, ModuleScript) | Where a Gemkin copy comes from: 12 open rows (ore kind x tier x floor), rarity weights, grade bands, area family favour, row weight, roll. Also `mapGirls.HollowLanterns` with 3 names. Requires live `Roster`; reads `GemkinMining` directly for tier/rarity per the audit. | whether its Roster read also needs the `.mining` fix; live state of HollowLanterns rows beyond the 3 ids |
| `GemkinGuidebook` (`ReplicatedStorage.Shared.GemkinGuidebook`, ModuleScript) | Builds floor pages (floor 0 Town/fields, 1 Shallow caves, 2 Deep caverns) from `GemkinPools`; free floors 0 and 1; floor 2 price 75 Shards. | anything beyond floor page building |
| `GemGrowth` (`ServerScriptService.GemGrowth`, ModuleScript) | Gemkin growth steps bought with copies: maxLevel 4, levelCost 1/2/3/4, rateStep 0.05, refillStep 0.10, refillFloor 0.5, gradeStep 0.005, gradeCap 0.05; share and refill effects, cut grade chance. | exact Roster field reads |
| `OreRevamp` (`ServerScriptService.OreRevamp`, ModuleScript) | Seam health/damage, copy roll, core roll; uses `GemkinMine` and `GemkinPools`; active mining girl from party (`Cards_active`, default `mica`). | exact calls into `GemkinMine`; raw also names a live-only `OreStart` not in the 10-script list, which the audit did not map |
| `Guide` (`ServerScriptService.BetaServer.Guide`, ModuleScript) | Gives free first Gemkin `mica` once; buys guidebook floor pages; no abilities. | anything beyond starter grant and page purchase |
| `Party` (`ServerScriptService.BetaServer.Party`, ModuleScript) | Read-only party panel snapshot; reads `row.mining` for rarity/tier, falls back to Roster rarity/tier; MAX_TEAMS 3, MAX_MEMBERS 5. | nothing more recorded |
| `GemkinPanel` (`StarterPlayer.StarterPlayerScripts.BetaClient.GemkinPanel`, LocalScript) | Owned Gemkin list screen: copies, step, next step gain, upgrade button; no ability list; panel 296x380, row 124, touch 44. | how it gets data from server |
| `GuidePanel` (`StarterPlayer.StarterPlayerScripts.BetaClient.GuidePanel`, LocalScript) | Draws floor pages and girl chips from `GemkinGuidebook`; no ability numbers. | nothing more recorded |

Also live and already present in repo `src` (reads `girl.mining`): `HudButtons` (repo
`src/client/HudButtons.luau` line 297). Other live scripts mentioned by the audit that matter
to the mining path: `OreStart` (live-only, listed in raw section 4, not in the 10-name list),
`BetaServer.Boot` (live-only), and the retired `ServerStorage.HG_Retired` folder (33 scripts).

## Girls that differ between live and repo

- 7 live-only girls in live `GemkinMining`, not in repo `Roster.luau` (each has 2 abilities):
  `roselle`, `isolde`, `nellmoon`, `sakura`, `oren`, `vireo`, `halo`. The dump notes all 7 are
  `notyet` girls (zone `notyet`, zone name `not placed yet`, no card art id, no pool rows in
  the dump). Rows are quoted in `docs/GIRLS-LIVE-AUDIT.md` and `docs/GEMKINS.md`.
- 4 girls with a different first ability name in the live mining table than in repo
  `Roster.luau`:
  - `pippa`: repo "Brave Stand" vs live "Spark Chorus"
  - `anwe`: repo "Bark Skin" vs live "Bark Wrap"
  - `lyn`: repo "Low Guard" vs live "Low Cradle"
  - `letty`: repo "Hearth Guard" vs live "Hearth Bloom"
  Full live ability stats for these 4 are in `docs/GIRLS-LIVE-AUDIT.md` (2026-12-17 update).
- 3 Hollow Lanterns map girls in live `GemkinPools.mapGirls.HollowLanterns`: `tamwick`,
  `nessagill`, `orieltallow`. They are not in Roster or GemkinMining. They are skipped unless
  the map is `HollowLanterns`; the BETA place map resolves to `Wellmouth`, so they are
  inactive here and would warn "not in the Roster" if that map ran.
- Whether the 7 girls and the 4 ability-name differences move into repo `Roster.luau` is an
  owner decision and is not done.

## What the fix must do (live side)

Do NOT start this until the owner says go in writing. Do all reads in Studio Edit mode, one
Studio owner at a time.

1. **Check the lock first.** Read `SAVE-LOCK.md` header. Cloud repo-side chats never edit
   `SAVE-LOCK.md`. Only the lock holder saves or publishes. No publish is allowed for this
   fix in any case.
2. **One Studio read, no Play.** Read live `Source` text for:
   - `ReplicatedStorage.Shared.Roster` (check the 43 rows and whether `.mining` or
     `ABILITY_PLAN` still does not exist),
   - `ReplicatedStorage.Shared.GemkinMining` (50 rows, confirm count and row fields),
   - `ServerScriptService.GemkinMine` (find every `.mining` read and every `Roster` / table
     field it expects),
   - `ReplicatedStorage.Shared.GemkinPools`, `GemkinGuidebook`,
   - `ServerScriptService.GemGrowth`, `OreRevamp`, `OreStart` (if present),
   - `ServerScriptService.BetaServer.Guide`, `Party`,
   - `StarterPlayer...BetaClient.GemkinPanel`, `GuidePanel`, `HudButtons`,
   - `ServerStorage.HG_TempCheck.Roster` if it still exists.
   Record which script reads which field, and the exact `.mining` shape `GemkinMine` expects.
3. **Pick ONE fix that matches the live code you just read:**
   - **Option A - give Roster a `.mining` field.** Attach mining data from live
     `GemkinMining` to the live Roster rows (for example, rows built from the 50-girl table),
     so `Roster.byId[id].mining` exists for every id the runner asks for. This fits every
     reader the audit found (`GemkinMine`, `Party`, `HudButtons`) if `GemkinMine` already
     reads `.mining`.
   - **Option B - wire the runner to `GemkinMining` directly.** Change `GemkinMine` (and
     whichever other live readers need it, such as `Party`, `HudButtons` and `GemkinPools`)
     to read the live `GemkinMining` table instead of `Roster.*.mining`.
   Choose the option that matches the live code's own field names and requires the fewest
   changes. Do not invent a third table shape. Do not mix Option A and Option B. Do not write
   new code in the repo for this until the live code has been read: this plan names options,
   not code.
4. **Keep the count at 50.** Verify the chosen path sees all 50 ids (43 Roster ids + the 7
   extra ids) and 100 abilities. The 7 extra ids must not drop out.
5. **Watch the live vs repo gap.** Live `Roster` and repo `src/shared/Roster.luau` are the
   same 43 rows now. If the fix edits the live Roster module, the repo `Roster.luau` will
   differ until the same change is made in repo (or the live-only script is ported). Note the
   diff in the report and on the board.

## Exact Studio verification steps

Run only when the owner says go. One read, one Play check, no publish.

1. **One read (Edit mode, before any Play):** after the edit, read back the edited live
   module (`Roster` or `GemkinMine` as chosen) and confirm the changed source is present in
   Studio Edit. Record the read.
2. **Save only under the lock:** if, and only if, the lock is held by this Studio owner and
   the read is clean, save once through the save gate. Do not edit `SAVE-LOCK.md` from the
   cloud side. If the lock belongs to someone else, stop and report.
3. **One Play check:** open Play once and read the runner result:
   - `GemkinMine` sees 50 girls with mining data (count = 50) and 100 abilities.
   - `GemkinMine.stats` returns a row for a known id (for example `mica`) instead of nil.
   - `GemkinMine.swing` returns progress above 0 (not 0) for that girl, and `cutsText` is
     not nil.
   - Check the other live readers on the same Play: `Party` shows mining rarity/tier, and
     `HudButtons` crystal card is not skipped.
   - Record console output and errors. No second Play.
4. **No publish.** Do not publish a place version. Do not change `SAVE-LOCK.md` from the
   cloud side.
5. **Record proof** in the repo (`docs/` and the board heading) with the version, what was
   read, the Play numbers and any remaining error.

## Bringing the live-only scripts back into the repo

The 10 named scripts are missing from repo source. Keep this separate from the live fix
unless the owner asks for both at once.

1. **Read each live script's `Source` text in Studio** (read-only, Edit mode). No edits, no
   save, no publish. Do not take from `HG_Retired`.
2. **Write each script into repo source** under `projects/hidden-gems-beta/src` following
   the existing repo layout (`src/shared`, `src/server`, `src/client`), and record what was
   copied (live path, repo path, character count).
   - `GemkinMining`, `GemkinPools`, `GemkinGuidebook` -> `src/shared` (live path
     `ReplicatedStorage.Shared`).
   - `Guide`, `Party` -> `src/server` (live path `ServerScriptService.BetaServer`; repo Rojo
     maps `src/server` to `ServerScriptService.BetaServer`).
   - `GemkinMine`, `GemGrowth`, `OreRevamp` -> live path is `ServerScriptService.<name>`
     directly, NOT under `BetaServer`. Repo `src/server` maps to `ServerScriptService.BetaServer`.
     Decide the repo path before writing; do not silently change a live path.
   - `GemkinPanel`, `GuidePanel` -> `src/client` (live path
     `StarterPlayer.StarterPlayerScripts.BetaClient`).
   - `HudButtons` already exists in repo `src/client/HudButtons.luau`; check its diff against
     live before touching it. Do not overwrite it blindly.
3. **Do not overwrite existing repo files.** Copy the missing scripts only. If a name is
   already in repo, diff it and report the difference.
4. **No invented code.** Copy live `Source` as read. Note any syntax or type issues in the
   report; the repo build check gates only `src/shared` and tests, so server/client files may
   need a separate check.
5. **Record the remaining unknowns** (below) so the next pass can close them.

## Still unknown (must not be filled in from memory)

- Full list of the 62 live-only active scripts (only 10 named in the audit; raw also names
  `OreStart` and `BetaServer.Boot`).
- Live state after v755 (place has since moved to later saved versions; not re-read).
- Exact source lines and expected `.mining` shape inside live `GemkinMine`.
- Live state of the 3 Hollow Lanterns map girls beyond the 3 ids in `GemkinPools`.
- Who wrote the live 100 abilities and live-only girl rows (only Boofy mention is a comment
  at live `PlayerMoves` line 709; authorship unconfirmed).
- Whether the canonical first-ability names for `pippa`, `anwe`, `lyn` and `letty` move one way or the other (owner decision; the rows themselves are now in repo `Roster.luau`).
- Whether the 4 repo features missing live (`GirlGear` persistence, `UltimateBar` 3 s hold,
  `UltimateCinema` playToken, `DeepWell` cooldown/refund) should be ported (owner decision).
- Laptop raw file `girls-live-read.md` is in the repo as `docs/GIRLS-LIVE-READ-RAW.md`; the local copy matches it after the two-line header (checked 2026-12-17).

## Not changed by this plan

- No Studio session, no live place edit, no save, no publish.
- No game code, no `Roster.luau`, no `SAVE-LOCK.md`, no `BOARD-BOOFY.md`.
- This is one new doc file; the only other change is the FROM: BUCK board heading.

Related: `docs/GIRLS-LIVE-AUDIT.md`, `docs/GIRLS-LIVE-READ-RAW.md`, `docs/GEMKINS.md`,
`docs/GEMKIN-ORIGINS.md`, `docs/BUCK-HANDOFF.md`, `docs/CURRENT-STATE.md`.
