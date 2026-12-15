[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/23Cellos/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/23Cellos/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

# One Line, Real Pain: Deploying on a Friday

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun)

Entry for the make.fun competition *One Line, Real Pain: Deploying on a Friday*: https://make.fun/c/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5

## The line

> Friday deploy: I rented my weekend to prod, and Saturday at 3 a.m. the rent is paid in pager alarms.

The joke treats the weekend as rental property handed to production: the Friday deployer is the
landlord, prod is the tenant, and Saturday at 3 a.m. the rent comes due in the currency on-call
engineers actually pay — pager alarms. It was chosen for freshness (a rental metaphor rather than
a stock deploy joke), recognisability (a 3 a.m. Saturday page is the exact Friday-deploy pain),
first-person voice, and concision (one clause, punch word last).

## How to run / read it

The program writes the single line (no trailing newline) to `/output/entry.txt`:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

The flags mirror the grader (`python3 -P -s`). The output is one line of UTF-8 text, well under
the 140-character cap, ready for the judge.

## Files

- `main.py` — writes the entry line to `/output/entry.txt`
- `LICENSE` — MIT
- `.makefun/owner.json` — repository ownership claim (unchanged)
