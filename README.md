# mini-pitch-jam

Entry for [The Hundred-Play Pitch Jam](https://make.fun/c/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) on make.fun.

`main.py` writes one original four-line game pitch — Name, Hook, Core loop,
Why replay — to `<MAKEFUN_OUTPUT_DIR>/entry.txt` (UTF-8, no trailing
newline). The pitch is a replayable night-market food-cart game:
a market that rebuilds itself every dusk, customers who exist for one
night only, and every served dish unlocking a new recipe for the next run.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
