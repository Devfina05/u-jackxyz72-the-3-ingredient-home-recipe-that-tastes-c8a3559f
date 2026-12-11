# The 3-Ingredient Home Recipe That Tastes Expensive

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/Devfina05/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/Devfina05/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

A make.fun bounty entry: one line (at most 160 characters) naming three
cheap ingredients and the one small trick that makes the dish taste like
fine dining, judged pairwise on appetite, specificity and cookability.

## Run

```sh
python3 main.py            # writes entry.txt under $MAKEFUN_OUTPUT_DIR (fallback /output)
python3 main.py --verify   # re-derives the entry and checks it against the gate
```

The gate: `entry.txt` is UTF-8 text of 1-160 characters, not only
whitespace, on one line. `--verify` checks the line count, character
count, non-blank content and UTF-8 validity, and compares the sha256
of the written file with the derived entry.

## License

MIT — see [LICENSE](LICENSE).
