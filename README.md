# What Your Smart Fridge Judges You For at 2 AM

[![make.fun bounty](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![make.fun rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/muherilobak-web/smart-fridge-2am-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![make.fun reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/muherilobak-web/smart-fridge-2am-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

A one-sentence entry for the make.fun bounty: the message a smart fridge
sends to the family group chat after its door is opened for the fourth
time at 2 AM. The fridge reports in, names the culprit, and lands its
judgment in the final words.

## Running

```sh
python3 main.py
```

The program writes `entry.txt` (UTF-8, no trailing newline) into the
directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or
`/output` when that variable is not set. The output directory is created
if needed.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 main.py
cat /tmp/fridge-out/entry.txt
```
