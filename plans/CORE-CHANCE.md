# CORE-CHANCE - one core in three, not every break

> **Before you start:** read [docs/WORKTREE-SYNC.md](../docs/WORKTREE-SYNC.md) and sync this worktree to `origin/main`.

## 1. What is wrong
`projects/hidden-gems-beta/src/server/PhysicalMining.luau`, function `popCore` at line 554. Line 572 calls `spawnCore` on every break. It never reads `Config.coreChance` (`shared/Config.luau:18`) or `Config.nodes.tutorial.guaranteedCore` (`shared/Config.luau:22`). Insert the read after line 571, before line 572.

## 2. The rule
- One core in three breaks: `Config.coreChance = 1 / 3`.
- The `tutorial` node always gives its core: `guaranteedCore = true`.
- A break with no core pays its Shards and nothing more. No player message, no empty core, no `CorePop` event.

## 3. The exact change

Insert this block in `popCore` after line 571, before `local core = spawnCore(...)`:

```lua
local kind = seam:GetAttribute("Kind")
local def = kind and Config.nodes[kind] or nil
local guaranteed = def and def.guaranteedCore == true
local roll = math.random()
local gotCore = guaranteed or roll < Config.coreChance
print(string.format("[Core] roll=%.3f chance=%.3f guaranteed=%s core=%s", roll, Config.coreChance, tostring(guaranteed), tostring(gotCore)))
if not gotCore then
    return
end
```

## 4. What must not change

The Shard payout per tier, `Config.coreChance = 1 / 3`, hit pooling, respawn, the brother/sister node table, and the reward HUD.

## 5. The proof

- Ten breaks on one normal node: print the roll and result each time; expect about 3 `core=true`.
- One break on the tutorial node: print `guaranteed=true core=true`.
- One frame of a normal break with `core=false`: Shards paid, no core, no message.

## 6. The guard

`scripts/test/test_core_chance.py`, `CoreChanceGuard.test_the_real_tree_reads_core_chance_and_guaranteed_core` goes green. Do not weaken it.
