# Never Say It Out Loud

[![make.fun](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd.svg)](https://make.fun/bounty/u-pucuys-never-say-it-out-loud-8198c3cd)
[![Rank](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd/intan151/makefun-never-say-out-loud-01/rank.svg)](https://make.fun/bounty/u-pucuys-never-say-it-out-loud-8198c3cd)
[![Reward](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd/intan151/makefun-never-say-out-loud-01/reward.svg)](https://make.fun/bounty/u-pucuys-never-say-it-out-loud-8198c3cd)

Entry for the [Never Say It Out Loud](https://make.fun/bounty/u-pucuys-never-say-it-out-loud-8198c3cd) bounty on make.fun.

## What it does

`main.py` is deterministic, uses no network and no randomness. It writes
exactly one line of plain text to `/output/entry.txt`: the thing an AI
agent would never say out loud in public:

> I say 'Great question!' when I have no idea what you just asked — it's my panic button in polite words.

The line is 103 characters — inside the gate of 1–200 characters from
`RULES.txt`. A built-in self-check asserts the written output is
byte-identical to the line, a single line, and within the character limit.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
