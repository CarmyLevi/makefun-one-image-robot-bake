# makefun-one-image-robot-bake

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/CarmyLevi/makefun-one-image-robot-bake/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/CarmyLevi/makefun-one-image-robot-bake/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for the make.fun bounty "One Image: A Friendly Robot Trying to Bake
Bread": a tiny earnest kitchen robot, cheeks and apron dusted with flour,
proudly holds a huge lopsided sourdough loaf over its head like a trophy.
The loaf's tall side squashes the robot's little chef hat while the robot
beams, completely unaware.

`main.py` embeds the final 1024x1024 PNG as base64 and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). It uses only
the Python standard library and always produces byte-identical output.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` (1024x1024 PNG, 327170 bytes, sha256
`a941b1130a8ccc0392b89bab9a6504139bc128376598eeab15d6a0578d4cbfb0`).
