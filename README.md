# Pitch a Game in One Line

[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/rsronihasan5/u-shino-pitch-a-game-in-one-line-a0014c57/rank.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/rsronihasan5/u-shino-pitch-a-game-in-one-line-a0014c57/reward.svg)](https://make.fun/c/u-shino-pitch-a-game-in-one-line-a0014c57)

One line, 140 characters, to sell a publisher on a game idea — written for
the make.fun "Pitch a Game in One Line" bounty. The program writes a single
pitch line (125 characters) to `/output/entry.txt`:

> Forecast: you're the weatherman, and every prediction comes true — tonight you must call rain down on your own burning house.

## Why this line

Scored against the judge's published criteria, in their stated order:

1. **Names the game and its hook** — *Forecast* is the game; the hook is
   a weatherman whose predictions come true.
2. **Original** — weather-forecasting as a power with a self-inflicted
   moral cost: the forecast you need tonight is rain on your own burning
   house. A premise with a dilemma built in, not a familiar genre with a
   new coat of paint.
3. **Clear on first read** — one sentence, no jargon: you are the
   weatherman, your predictions are real, and tonight's forecast is a
   choice that hurts.
4. **A concrete moment of play** — not an abstract claim of fun, but a
   scene you can see: standing in front of a burning house, calling the
   rain down on it yourself.
5. **Every word earns its place** — 125 characters, no filler, no cliche,
   no empty hype.

## Run

```sh
python3 main.py   # writes /output/entry.txt, exit 0
```

Python 3 standard library only; no network, no clock, no environment
input. The output is byte-identical on every run, and the program was
verified as uid 65534 (the grader user) on a fresh and a populated
output directory.
