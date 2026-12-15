# DAILY TASK - one seam task a day, 70 Shards plus a streak bonus

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.
Numbers source: `docs/ECONOMY-FINDING.md`.
**Verdict: numbers hold at 70.** A week pays 70+80+90+100+110+110+110 = 670 Shards: Stone Pickaxe (250, 420 left), covers Copper (650, 20 left), and 0 Glimmer; 70 steady seams at the 1/3 core chance pay 1,629 Shards average (Iron 1,600), so dailies stay behind mining as a bonus.
Spec for job 3 of `plans/NEXT-THREE.md`. No game code here; the build chat edits `src`.
## 1. What the player feels

- One task a day: break 10 seams. It fits one short sitting and pays 70 Shards.
- Streak is a bonus, not a punishment: day 1 pays 70; each earlier day adds +10, capped +40 (day 5+ pays 110).
- A missed day resets only the bonus to day 1. The base 70 stays. The task never expires.

## 2. What exists now

- `Guidance.DAILY` (`Guidance.luau:69-74`) is three short field timers, not one daily:
```luau
69  -- Field work, open after the chain. Each task resets on its own timer and never punishes a miss.
70  local DAILY = {
71      { key = "seams", title = "BREAK 20 SEAMS", goal = 20, reward = 40, period = 15 * 60 },
72      { key = "beasts", title = "DEFEAT 3 CREATURES", goal = 3, reward = 30, period = 20 * 60 },
73      { key = "sweep", title = "CLEAR A WHOLE TIER", goal = 1, reward = 60, period = 30 * 60 },
74  }
```
- It lives in memory only; reset is a 15, 20 or 30 min window; `payDaily` pays 40, 30 or 60 Shards:
```luau
80  local state = {}   -- player -> one record of counts and step
131 s.daily[index] = { win = math.floor(now() / task.period), have = 0, paid = false }
195 local win = math.floor(t / task.period)
403 local function payDaily(player: Player)
411 local total = well.addDust(player, task.reward)
```
- `Guidance.start` clears `state[player]` on leave (561-563); seams count only after the opening chain (339-341).
- The profile already stores these fields (`Save.luau:75-87`):
```luau
75  local function blank()
76      return {
77          cores = {},
78          wallet = { shards = 0, glimmer = 0, lumen = 0 },
79          shards = 0,
80          gems = {},
81          pick = 1,
82          tutorialDone = false,
83          firstRunDone = false,
84          inventory = {},
85          equipped = {},
86      }
87  end
```
- `hydrate` preserves extension fields (`Save.luau:100-101`); `Save.save` writes the whole profile with a revision guard (183-201, 215-242). Neither `lastDaily` nor `streak` exists yet.

## 3. Smallest ship that survives a rejoin

- `src/shared/Config.luau` (`Config.economy`, near lines 188-191): add `dailyGoal = 10`, `dailyPay = 70`, `dailyPeriod = 86400`, `dailyStreakBonus = 10`, `dailyStreakCap = 4`.
- `src/server/Save.luau` (`blank()`, 75-87): add `lastDaily = 0`, `streak = 0`. Old saves get them through `hydrate` (100-101); claim sets `p.lastDaily = now` and `p.streak = prior + 1`, then calls `Save.save(player)` (215).
- `src/server/Guidance.luau`: replace the three `DAILY` rows with `{ key = "seams", title = "BREAK 10 SEAMS TODAY", goal = 10, reward = 70, period = 86400 }`; remove `DAILY[2]`/`DAILY[3]` indexing in `creatureDown` (345-359) and `sweepCheck` (362-401). `publishDaily` (190-205) writes `Q_D1_*`, clears `Q_D2_*`/`Q_D3_*` to `""`, and changes line 226 to `One task, resets in 24 hours.` No HUD edit.
- Reset is fixed 24 h (`86400` s) after `lastDaily`, not midnight UTC: window opens at `lastDaily + 86400`. Before then `publishDaily` shows `wordsLeft(lastDaily + 86400 - now)` (88-103), and breaking seams does not add progress.
- Claim path: `seamBroke` (328-341) counts 10 seams while the window is open; `payDaily` (403-417) then calls `Guidance.claimDaily(player)`, which reads `Save.profile(player)`. If `lastDaily > 0 and now < lastDaily + 86400`: refuse, change no wallet or profile field, print `[Guide] <name> daily refused: resets in 23 h 59 min` (real `wordsLeft`).
- If allowed: `prior = (lastDaily > 0 and now < lastDaily + 172800) and (p.streak or 0) or 0`; `bonus = 10 * math.min(prior, 4)`; pay `70 + bonus` via `Wallet.add(player, "shards", total, "guide daily")` (not `DeepWell.addDust`, so the Miner bonus cannot change the number); set `lastDaily = now`, `streak = prior + 1`; call `Save.save(player)`; mark `slot.paid = true`; print `[Guide] <name> daily paid <total> Shards (base 70 + streak <bonus>), streak <streak>, lastDaily <now>, Shards now <wallet>`.
- Missed day: `now >= lastDaily + 172800` (48 h, one full window missed) sets `prior = 0`; the claim still pays 70 and sets `streak = 1`. No Shards are taken and the task stays open.
- `Claim.luau` offline trickle stays as is: `Claim.OFFLINE_CAP` 8 h at 12 Shards a minute, `Claim_Pending` (25, 567-612). No new popup or HUD.
## 4. What not to touch

- Locked movement (BETA v635): `MovePose`, `MovePoseRunner`, `Locomotion`, walk 18 / sprint 26, walk clip, `turnAlign`, `walkReverse`; leave `docs/BASELINE-MOVEMENT.md` and `scripts/test/test_backward_walk.py` as they are.
- Cards (`GirlCards`, `CardArt`, `CardArtIds`), chibis (`Chibi`, `Roster`), HUD (`GuidanceHud`, `WalletHud`, `HudButtons`, `HudLayout`, `HudClient`).
- Deep Well pulls (`Config.economy.wellPull = 50`, `DeepWell`), the mine (seam geometry, `SeamFloor`, `VillageCavern`, `MineLife`), and the look (colours, lights, meshes).

## 5. Proof

- Same-day second claim: call `Guidance.claimDaily(player)` again 60 s after the first claim. Print: `W_Shards <B> -> <B>`, `lastDaily <T> -> <T>`, `streak <S> -> <S>`, `[Guide] <name> daily refused: resets in 23 h 59 min`.
- Next-day claim: at `T + 86400` (set `lastDaily = T - 86400` for the test), break 10 seams and claim. Print: `W_Shards <N> -> <N + 80>`, `lastDaily <T> -> <T + 86400>`, `streak 1 -> 2`, `[Guide] <name> daily paid 80 Shards (base 70 + streak 10), streak 2, lastDaily <T + 86400>, Shards now <N + 80>`.
- One portrait frame on a returning test account: claim shelf collected (`Claim_Pending N -> 0`, wallet up by N), daily row `BREAK 10 SEAMS TODAY 10/10` paid with `resets in 24 h`, and console prints `lastDaily` and `streak` before and after.
