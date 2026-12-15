# AUTO-PULL - let our code appear in Studio by itself

The watcher runs on your PC beside the open BETA Studio and the local bridge at
`http://127.0.0.1:8787`. It reads `main` from GitHub with plain Python and no git, then pushes
changed scripts straight into Studio. You do not pull, copy or paste anything.

## Run it

In your `mini-me` folder, in PowerShell:

```powershell
py -3 tools\auto_pull.py
```

For one pass only:

```powershell
py -3 tools\auto_pull.py --once
```

Press **Ctrl+C** to stop the watcher. Keep the Studio window and the local bridge open while it
runs. It takes the bridge token from `captures\bridge-secrets.txt` and never prints the token.

## Update the watcher without git

Your folder is a download, not a git clone. Replace only `tools\auto_pull.py` with the raw file:

```powershell
Invoke-WebRequest -Uri https://raw.githubusercontent.com/ArslanTheGreat/mini-me/main/tools/auto_pull.py -OutFile tools\auto_pull.py
```

Then run `py -3 tools\auto_pull.py` again.

## What it does

- Every 20 seconds it asks GitHub for the commit id of `main` (with an ETag, so an unchanged
  revision does not count against the rate limit).
- Only when the commit id changes, it downloads the `main` zip from
  `https://codeload.github.com/ArslanTheGreat/mini-me/zip/refs/heads/main` into a temp file (not
  memory) and unzips it. The repo zip is about 545 MB, so this download can take a while. The
  downloaded revision is cached, so it only re-downloads and re-unzips when the commit id
  changes.
- It reads every `projects/hidden-gems-beta/src/**/*.luau` file from that zip.
- It compares each file's hash with the matching Studio script, using the same folder map and
  hash as `tools/deploy.py`.
- If a script has a new leaf, it creates it first as a `LocalScript` or `ModuleScript`, names it,
  and parents it under the right folder.
- It writes only the files whose hash differs from the place, one at a time, and prints one short
  line for each file.
- If the bridge is silent or GitHub cannot be reached, it prints one short quiet line when the
  state changes and retries quietly on the next pass. It does not print it every 20 seconds.

## What it never does

- It never saves the place, never publishes, and never deletes anything.
- It does not use git at all. It never runs `git pull`, `git checkout` or `git reset`.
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
