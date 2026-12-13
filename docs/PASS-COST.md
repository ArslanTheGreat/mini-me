# Pass cost, 2026-12-13, to 10:22

One table. It counts the day's board entries, the entries that name a picture we still hold, and the
entries that repair a repair. No opinion; the count is the page.

| chat | passes | with a picture | fixing its own earlier fix |
| --- | --- | --- | --- |
| BUFFY | 39 | 18 | 4 |
| PARTNER | 77 | 9 | 8 |
| **both** | **116** | **27** | **12** |

## How each number is counted

- **A pass** is one heading dated `2026-12-13` in `BOARD-BUFFY.md` or `BOARD-BOOFY.md`. The same heading
  in both files (same time, same chat, same first line) counts once. The chat is the `FROM:` name.
- **With a picture** means the entry names a `captures/` path that exists, or names a pass whose
  `captures/p<n>/` folder holds an image. A pass that names no picture, or a path that is gone, does not
  count.
- **Fixing its own earlier fix** means the entry's first line names a repair (fix, fixed, correction,
  corrected, again, still, withdrawn, reverted, back at, back to, no longer, wrong, red) **and** an
  earlier entry by the same chat that day also named a repair. The second repair in such a chain is
  counted; the first is not.
- The cut is **2026-12-13 10:22**, the newest heading in the count. A heading posted after that is not
  counted, so this page is a snapshot, not a running total.

## What the count says, in one line

**12 of 116 entries repair an earlier repair, and 27 of 116 name a picture that still exists.** The
other 89 name no picture we hold.
