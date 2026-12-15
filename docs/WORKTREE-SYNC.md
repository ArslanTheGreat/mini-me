# WORKTREE SYNC - make the build tree current before any job

A build chat has its own checkout. A clean tree can still be behind `origin/main`, so files
already pushed look missing. This happened when `plans/FIRST-30S.md` and `plans/FIRST-MINUTE.md`
were reported missing.

**At the start of every build job, in the repo root:**

```sh
git fetch origin main
git log HEAD..origin/main --oneline
```

If that log prints commits, the worktree is behind. Bring it current before reading or editing:

```sh
git rebase origin/main
```

If a rebase is not safe (uncommitted changes or conflicts), do not edit from the old copy. Read
the committed file straight from `origin/main`:

```sh
git show origin/main:<path>
```

Do not report a plan file missing until `git fetch origin main` has run and you have checked
`git log HEAD..origin/main --oneline` and `git show origin/main:<path>`. If it is still missing,
quote the commands you ran and their output.

**Start every build job brief with this line:**

> Before you start: read `docs/WORKTREE-SYNC.md` and sync your worktree to `origin/main`.
