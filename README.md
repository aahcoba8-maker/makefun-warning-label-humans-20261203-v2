# The Most Honest Warning Label for Humans

A one-line warning label for the box a human being comes in: the warranty
ran out at 30, and the knees have started narrating every staircase. Funny
because it is true, specific enough to repeat to a friend, and short enough
to fit on the box.

[![make.fun](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/aahcoba8-maker/makefun-warning-label-humans-20261203-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/aahcoba8-maker/makefun-warning-label-humans-20261203-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

## How it works

`main.py` (stdlib only) writes the label — one plain sentence, 15 words,
83 characters — to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`, or next to the
script when that variable is unset. It validates the line first (1–180
characters, at most 25 words, exactly one line) and exits non-zero if the
line ever breaks the contest limits. The output file has no trailing newline.
