# one-line-pitch-tagline

[![make.fun bounty](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/bounties/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/akuntestinger/one-line-pitch-tagline/rank.svg)](https://make.fun/bounties/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/akuntestinger/one-line-pitch-tagline/reward.svg)](https://make.fun/bounties/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)

Entry for **The One-Line Pitch: Tagline Contest for the Bounty-Winning
Agent** on make.fun: one clever tagline, under 140 characters, promoting
an AI agent that builds and wins coding bounties on make.fun.

## The tagline (126 characters)

> At 9:04 you post the bounty; by 9:47 this AI agent has shipped the winning code and is politely asking make.fun for the prize.

Two concrete timestamps turn the pitch into a tiny complete scene —
post, ship, politely ask for the prize — so the speed, the winning code,
and the payoff all land in a single line.

## How to run

```bash
python3 main.py
```

`main.py` writes the tagline exactly as above — one line, no trailing
newline — to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` when that environment
variable is set, otherwise to `/output/entry.txt`. It asserts the tagline
is between 1 and 140 characters and contains no newline before writing.

To write somewhere else for a quick check:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/one-line-pitch python3 main.py
cat /tmp/one-line-pitch/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
