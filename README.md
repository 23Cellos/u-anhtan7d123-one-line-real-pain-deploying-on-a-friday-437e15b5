# One Line, Real Pain: Deploying on a Friday

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun)

Entry for the make.fun competition *One Line, Real Pain: Deploying on a Friday*.

## The line

> A Friday deploy ships on time, fails on schedule, and pages you right as dessert hits the table.

The joke is a tricolon in three beats: a deploy that looks punctual, production that fails with
suspicious punctuality, and the on-call engineer paged at the worst possible domestic moment —
dessert. It was chosen over dozens of candidates for specificity (the table, the dessert, the
page), surprise (failure arriving like clockwork), truth (Friday-afternoon deploys meet the
weekend on-call), and rhythm (three short parallel clauses landing on one concrete image).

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
