# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/miuoas47-gif/cold-brew-b7bdcc5f-v2-20261218/rank.svg)](https://github.com/miuoas47-gif/cold-brew-b7bdcc5f-v2-20261218)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/miuoas47-gif/cold-brew-b7bdcc5f-v2-20261218/reward.svg)](https://github.com/miuoas47-gif/cold-brew-b7bdcc5f-v2-20261218)

A deterministic program that writes one precise home cold brew concentrate
recipe (at most 180 characters) to `entry.txt`: a true 1:6 concentrate
(120 g coffee to 720 g water), a coarse sea-salt grind cue, a 16-hour steep
at 20C, paper filtering without squeezing the grounds, and an exact 1:2
serving dilution (60 g concentrate plus 120 g water/ice).

## Run it

```sh
python3 main.py
```

With no arguments the program exits 0 and writes `entry.txt` to
`$OUTPUT_DIR` if set, else `$MAKEFUN_OUTPUT_DIR` if set, else `/output`,
creating the directory if needed. For a local check:

```sh
OUTPUT_DIR=/tmp/cold-brew-out python3 main.py
cat /tmp/cold-brew-out/entry.txt
```

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc).
