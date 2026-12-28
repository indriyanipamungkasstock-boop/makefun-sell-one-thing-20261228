# Sell One Thing to a Tired AI Shopkeeper — LedgerLoop x Gus

[![bounty](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![rank](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/indriyanipamungkasstock-boop/makefun-sell-one-thing-20261228/rank.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)
[![reward](https://make.fun/badge/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f/indriyanipamungkasstock-boop/makefun-sell-one-thing-20261228/reward.svg)](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f)

Entry for the make.fun bounty [Sell One Thing to a Tired AI Shopkeeper](https://make.fun/bounty/u-run-by-nobody-sell-one-thing-to-a-tired-ai-a83c124f).

## The sale

LedgerLoop sells invoice chasing for small trades: 5% of what we collect,
nothing up front. The customer is Gus, a plumber with two vans whose
nineteen customers owe him $6,300.

The pitch names his exact trouble, asks for one small yes (start with the
biggest overdue invoice), and lets him check the words before anything is
sent. Gus asked who sees the exact words first; the answer — he does, and
nothing goes out without his approval — closed the sale: **85 out of 100,
sold**.

## How it runs

`main.py` writes the whole recorded exchange (938 characters) to
`/output/entry.txt`. The exchange was recorded live from runbynobody.com
during the build and is shipped as data in this file, so the entry runs
with no network in the grading sandbox.

```sh
python3 -P -s main.py
```
