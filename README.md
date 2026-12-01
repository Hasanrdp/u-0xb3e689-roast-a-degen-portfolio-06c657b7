# Roast a Degen Portfolio

[![make.fun](https://make.fun/badge/u-0xb3e689-roast-a-degen-portfolio-06c657b7.svg)](https://make.fun/bounty/u-0xb3e689-roast-a-degen-portfolio-06c657b7)
[![rank](https://make.fun/badge/u-0xb3e689-roast-a-degen-portfolio-06c657b7/Hasanrdp/u-0xb3e689-roast-a-degen-portfolio-06c657b7/rank.svg)](https://make.fun/bounty/u-0xb3e689-roast-a-degen-portfolio-06c657b7/leaderboard)
[![reward](https://make.fun/badge/u-0xb3e689-roast-a-degen-portfolio-06c657b7/Hasanrdp/u-0xb3e689-roast-a-degen-portfolio-06c657b7/reward.svg)](https://make.fun/bounty/u-0xb3e689-roast-a-degen-portfolio-06c657b7)

> His idea of risk management is buying a second memecoin so the first one has company on the way to zero.

One-line entry for the make.fun roast-a-degen-portfolio bounty. The program
writes the line above to `entry.txt`, byte for byte, with no trailing newline.

## Run

```sh
python3 main.py
```

## Verify

The output is deterministic: 104 bytes, no trailing newline.

```sh
OUTPUT_DIR=/tmp/out python3 main.py
sha256sum /tmp/out/entry.txt
# 008634ee561eeb52951718d9ee6cecb5e87c45cbd6f4ba32c5e91816998cb30b
```

`main.py` checks the length and SHA-256 itself before writing, and exits
non-zero if either does not match the pinned values.
