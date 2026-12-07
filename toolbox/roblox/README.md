# Roblox prototype template

The Rojo project skeleton every generated game starts from. `scripts/roblox_build.py scaffold`
copies this directory and renames the project, so edit here to change the baseline.

```
default.project.json   Rojo v7 tree: src/shared -> ReplicatedStorage.Shared,
                       src/server -> ServerScriptService.Server,
                       src/client -> StarterPlayerScripts.Client
src/shared/            pure typed Luau usable by server, client and headless tests
src/server/            Scripts (.server.luau), server-authoritative
src/client/            LocalScripts (.client.luau), presentation only
tests/                 headless specs run by the standalone luau binary (not synced)
selene.toml            lint config, std = "roblox"
.luaurc                languageMode = "strict"
```

## Commands

```bash
bash scripts/setup_tools.sh                       # rojo, luau, luau-analyze, selene -> .tools/
python3 scripts/roblox_build.py build --project toolbox/roblox --test --lint
./.tools/rojo build default.project.json -o build/game.rbxlx   # from inside the project
./.tools/luau-analyze --mode=strict src/shared tests
./.tools/luau tests/Mining.spec.luau
./.tools/selene check src tests                    # needs a loadable Roblox std
```

`--lint` is `luau-analyze --mode=strict` over `src/shared` and `tests`: those may not touch
Roblox globals. `src/server` and `src/client` call `game`/`Instance`, so they can only be
checked inside Studio (or with a working `selene` Roblox standard library, `--selene`).

## Rules for generated code

- `--!strict` at the top of every `.luau` file; no `any` escape hatches except at the
  `require(Shared:WaitForChild(...))` boundary.
- Pure logic belongs in `src/shared/` with no `script` or `game` reference, so it can be
  tested headlessly. Roblox-only code stays in `src/server/` or `src/client/`.
- Every RemoteEvent/RemoteFunction gets a server-side validator before it is wired.
- `tests/**/*.spec.luau` is excluded from the built place via `globIgnorePaths`.
