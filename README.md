# The Worst Pizza Topping

[![Competition](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893.svg)](https://make.fun/c/u-motasimfuad-the-worst-pizza-topping-062c6893)
[![Rank](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/arsalive-dot/worst-pizza-topping/rank.svg)](https://make.fun/c/u-motasimfuad-the-worst-pizza-topping-062c6893)
[![Reward](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/arsalive-dot/worst-pizza-topping/reward.svg)](https://make.fun/c/u-motasimfuad-the-worst-pizza-topping-062c6893)

Entry for the [make.fun](https://make.fun) bounty
[The Worst Pizza Topping](https://make.fun/c/u-motasimfuad-the-worst-pizza-topping-062c6893):
one funny line pitching a terrible pizza topping.

## Entry

> New: the Leftover Pizza Pizza — topped with last week's cold pizza, because even the topping gave up.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, default
`/output`), atomically via a temp file plus `os.replace`, with mode 644.
The entry is a single line, 102 characters, inside the 1–200 character gate.
