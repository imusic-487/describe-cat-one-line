# Describe Your Cat in One Line

[![make.fun](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![Rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/imusic-487/describe-cat-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![Reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/imusic-487/describe-cat-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

Entry for the [make.fun bounty "Describe Your Cat in One Line"](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e).

## What it does

`main.py` (Python 3.13) writes one line — at most 200 characters — describing
one very specific cat, to `/output/entry.txt`. The program is fully
deterministic: a fixed string, no randomness, no time, no network, so every
run produces byte-identical output.

## The line

> Miso, a grey tabby with one ear that flops like a wilted leaf, wakes me at
> 4 a.m. by tapping my forehead with one cold paw, then eats the spider plant
> I replanted twice.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is unset or cannot be written, the program falls back
to a repo-relative `output/entry.txt`.
