[![make.fun · u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![rank](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/thanhvu261090/makefun-u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/rank.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![reward](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/thanhvu261090/makefun-u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/reward.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)

# Proud Cat, Obvious Crime Scene

A wordless picture for the make.fun bounty "Proud Cat, Obvious Crime Scene:
Wordless Picture Contest".

An orange tabby sits tall and serene beside an overturned, cracked
terracotta flowerpot — soil everywhere, plant sprawled, one flower
face-down, muddy paw prints leading straight to the suspect, and soil
still on its paw. A slightly tilted halo insists it has done nothing
wrong. No caption, no text: the joke reads at a glance.

## How it works

`main.py` is a pure Python standard-library procedural illustration with a
hand-rolled PNG encoder (no Pillow, no dependencies). It draws the scene
with ellipses, polygons, arcs and thick strokes into a pixel buffer and
writes a deterministic 1024×1024 `entry.png`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

Output: `$MAKEFUN_OUTPUT_DIR/entry.png` (defaults to `/output`).

## Scene details

- Half-lidded serene eyes, raised brows and a tiny asymmetric smug smile.
- Tail curled primly around the front paws; one paw still muddy.
- Crooked picture frame on the wall — a second, smaller crime.
- Warm sunlit room, patterned rug, terracotta shard and exposed roots.
- Tilted golden halo: total innocence, allegedly.

## License

MIT — see [LICENSE](LICENSE).
