# AUTO-PULL - let our code appear in Studio by itself

The watcher runs on your PC beside the open BETA Studio and the local bridge at
`http://127.0.0.1:8787`. It reads `origin/main` from git and pushes changed scripts straight
into Studio. You do not pull, copy or paste anything.

## Run it

From the repo root, in PowerShell:

```powershell
py -3 tools\auto_pull.py
```

For one pass only:

```powershell
py -3 tools\auto_pull.py --once
```

Press **Ctrl+C** to stop the watcher. Keep the Studio window and the local bridge open while it
runs. It takes the bridge token from `captures\bridge-secrets.txt` and never prints the token.

## What it does

- Every 20 seconds it runs `git fetch -q origin` in silence.
- When `origin/main` moves, it reads every `projects/hidden-gems-beta/src/**/*.luau` file from
  `origin/main` itself. It does not need a pull or a checkout.
- It compares each file's hash with the matching Studio script, using the same folder map and
  hash as `tools/deploy.py`.
- If a script has a new leaf, it creates it first as a `LocalScript` or `ModuleScript`, names it,
  and parents it under the right folder.
- It writes only the files whose hash differs from the place, one at a time, and prints one short
  line for each file.
- If the bridge is silent it waits and retries quietly on the next pass.

## What it never does

- It never saves the place, never publishes, and never deletes anything.
- It never runs `git pull`, `git checkout` or `git reset`.
- It skips these read-only scripts and prints the list:
  `HudLayout`, `HudButtons`, `HudClient`, `VillageSnipeHud`, `Shop`, `Outfitters`, `FieldBag`,
  `HudNotices`, `BagClient`, `Config`, `Guidance`.
- If the open place version is older than the newest known version, it prints one loud warning
  and stops pushing until you open the latest BETA place.

## What you should see in Studio

In Edit, the changed scripts appear or update in Explorer and their Source matches the repo
change. Nothing is saved until you press **Ctrl+S** yourself. Then press **Play** to see the
landed work: wind from the sides, hard step on stone, the white stamina bar, one core in three
breaks, the three-angle pickaxe, and the vault over a waist-high wall.
