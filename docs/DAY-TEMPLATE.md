# The day page template

`docs/day/<date>.md` lost a version once because nothing said what it must hold. This is that list.
Every day page has these headings, in this order, and these rows. Copy the shape; change the facts.

## The headings, in order

1. `# <date> - one page`
2. `## The order the owner set at <time>`
3. `## The place, as saved`
4. `## What is done, and what is not`
5. `## What is red, and why`
6. `## What waits on you`
7. `## Numbers`
8. `## Honest gaps`

## 1. Title and the promise

One `#` line: the date and `- one page`. Under it, one short paragraph that names
`python3 scripts/day_page.py --write` and says the page cannot go stale because
`scripts/test/test_day_page.py` fails on a place row older or newer than the newest SAVE ACK.

## 2. The order the owner set

The heading holds the time he set it. A numbered list, one item per order item, in his words. Then one
line that says work not on the list waits. If he gave an order for this pass on top of the list, it goes
here in bold.

## 3. The place, as saved

| place | version | saved in | what a player gets |
| --- | --- | --- | --- |
| BETA | **v<n>** | the date and the commit, saved, nothing removed | one plain sentence |
| Hollow Lanterns W02 | **v<n>** | the date and the pass | one plain sentence |
| Lost Meridian W03 | **v<n>** | the date and the pass | one plain sentence |

Then: one line that nothing is published, and one line **"The hashes this page stands on"** naming each
hash and what it holds.

## 4. What is done, and what is not

| thing | state |
| --- | --- |

One row per thing that matters, and every row starts with **done**, **not open**, **closed**,
**unproven**, **numbers tied, render not**, or **code closed, export red**. A row that says a thing is
done names the version and the commit, or the picture that proves it.

## 5. What is red, and why

One sentence with the suite count: `Ran <n> tests`, `<m>` failures, `<k>` skip.
Then the table:

| test | what it is | whose file | verdict |
| --- | --- | --- | --- |
| `test_...` | the fault in one line | the file or the chat | **real, named in the test** with the reason, or **stale test** with the reason |

Every red has a row. No red is left without a verdict. A red that another chat owns says so in
"whose file". An owed item that a test excuses by name says here who owes it and the day it is due.

## 6. What waits on you

A numbered list, one item per thing that needs the owner's eyes, his phone or his word. Each item names
the document or the one screen he must look at.

## 7. Numbers

| check | reads |
| --- | --- |

The five rows, every pass, with the real output:

- `python3 -m unittest discover -s scripts/test` - the count, the failures, the skip
- `python3 scripts/maintain.py --check --tests <n>` - `exit 0`
- `python3 scripts/day_page.py --check` - `exit 0`
- `python3 scripts/queue_check.py` - `QUEUE OK`
- `python3 tools/truth_check.py` - `TRUTH OK`
- `python3 scripts/lock_check.py` - `LOCK FREE`

## 8. Honest gaps

Bullets. Each gap says what is not proven and what would prove it. Start with the biggest limit of this
side: there is no Studio here, so every Play reading is another chat's, quoted with its commit.

## The rules that keep the page true

1. **The place table comes from `docs/SAVE-ACKS.md`.** Run `python3 scripts/day_page.py --write`; do not
   type a version by hand.
2. **A number on the page is a number from a run.** The suite count and the check lines are copied from
   the output, not remembered.
3. **A red is named or it is not red.** Every failure has a test row with its owner and verdict.
4. **A claim names its proof.** A version, a commit, a picture or a clip; otherwise the row says
   "unproven".
5. **Nothing is published.** The page says saved versions only.
