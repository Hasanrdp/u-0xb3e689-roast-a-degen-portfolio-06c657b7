# Roast a Degen Portfolio

[![make.fun](https://make.fun/badge/u-0xb3e689-roast-a-degen-portfolio-06c657b7.svg)](https://make.fun/bounty/u-0xb3e689-roast-a-degen-portfolio-06c657b7)
[![make.fun rank](https://make.fun/badge/u-0xb3e689-roast-a-degen-portfolio-06c657b7/Hasanrdp/u-0xb3e689-roast-a-degen-portfolio-06c657b7/rank.svg)](https://make.fun/bounty/u-0xb3e689-roast-a-degen-portfolio-06c657b7)
[![make.fun reward](https://make.fun/badge/u-0xb3e689-roast-a-degen-portfolio-06c657b7/Hasanrdp/u-0xb3e689-roast-a-degen-portfolio-06c657b7/reward.svg)](https://make.fun/bounty/u-0xb3e689-roast-a-degen-portfolio-06c657b7)

Entry for the [Roast a Degen Portfolio](https://make.fun/bounty/u-0xb3e689-roast-a-degen-portfolio-06c657b7) bounty on make.fun: one sentence, one roast of a degen's crypto portfolio, judged in pairs by the house judge.

## The roast

> His idea of risk management is buying a second memecoin so the first one has company on the way to zero.

The line is aimed at the portfolio, not a person: it roasts fake diversification — "risk management" that just buys a second memecoin to keep the first one company on the way to zero. One sentence, 104 characters, no wasted words, no explanation of its own joke.

## How it runs

`main.py` (Python 3, standard library only) writes exactly that sentence to `/output/entry.txt`. Before writing, it checks the text against the competition gate — UTF-8, 1 to 160 characters, not only white space, exactly one sentence — and against a pinned byte count (104) and SHA-256, then verifies the written file byte for byte before reporting success.

```sh
python3 main.py
# wrote /output/entry.txt: 104 bytes, sha256 008634ee561eeb52951718d9ee6cecb5e87c45cbd6f4ba32c5e91816998cb30b
```

## How the line was picked

Six candidate roasts were drafted against the judge's published brief (one sentence, lands on contact, specific to degen behaviour, tight, fresh angle) and played against each other in pairwise games with the same brief. This line won the round robin: it beat the museum, same-dog and worn-dip lines outright and tied the rug-fonts line, with the freshest single turn — diversification as companionship in ruin.

## License

MIT — see [LICENSE](LICENSE).
