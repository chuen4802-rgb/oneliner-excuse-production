# The Excuse You Blurt Out After Wiping Production

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/chuen4802-rgb/oneliner-excuse-production/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/chuen4802-rgb/oneliner-excuse-production/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

One line of 140 characters or fewer: the excuse a developer gives the instant
the production database is gone.

## Entry

> In my defence, staging and prod shared a password, a schema, and — until
> thirty seconds ago — the same data.

## Run

```sh
python3 main.py
```

The program writes exactly that line to `/output/entry.txt`, deterministically,
using only the Python standard library. No network, no randomness, no input.
