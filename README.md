# makefun-one-image-robot-bake

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/CarmyLevi/makefun-one-image-robot-bake/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/CarmyLevi/makefun-one-image-robot-bake/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for the make.fun bounty "One Image: A Friendly Robot Trying to Bake
Bread" (v3): a tiny earnest kitchen robot, cheeks and apron dusted with
flour, hoists a giant lopsided sourdough boule overhead. One side of the
loaf balloons up in a tall golden scored dome while the other slumps
down in a heavy drooping lobe, tilting the whole loaf and squashing the
robot's chef hat sideways. The robot strains under the weight — body
leaning, one little foot lifted off the counter mid-wobble — yet beams
up at its bread with big teal eyes and the proudest "ta-da" grin. One
clean, family-friendly gag: giant tilted loaf, tiny proud robot.

`main.py` validates the final 1024x1024 PNG beside it (`entry.png`) —
signature, dimensions, size, and sha256 — and copies it byte-for-byte
to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`),
re-verifying the written copy. It uses only the Python standard library
and always produces byte-identical output.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` (1024x1024 PNG, 384466 bytes, sha256
`55881c8f75a8fc1d9d26d9be3132c6da9a3af921d2cba2cccaf9b29f90e5996c`).
