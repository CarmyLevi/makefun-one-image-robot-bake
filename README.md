# makefun-one-image-robot-bake

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/CarmyLevi/makefun-one-image-robot-bake/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/CarmyLevi/makefun-one-image-robot-bake/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for the make.fun bounty "One Image: A Friendly Robot Trying to Bake
Bread" (v2): a tiny earnest kitchen robot, cheeks and apron dusted with
flour, proudly presents a huge lopsided sourdough loaf on a tray held high
with one hand. One side of the loaf towers in a tall scored dome while the
other slumps and flops over the tray edge, starting to slide with crumbs
flying — and the robot, oblivious, grins and gives a confident thumbs-up.

`main.py` validates the final 1024x1024 PNG beside it (`entry.png`) and
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
`/output/entry.png`). It uses only the Python standard library and always
produces byte-identical output.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` (1024x1024 PNG, 356306 bytes, sha256
`e4176d43473f4fe313d45192c11c149ab3a3d8b5d2ab62cf6952764d529a18f4`).
