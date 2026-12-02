# Apakah Semua Air Sama?

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Naiononr/apakah-semua-air-sama/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Naiononr/apakah-semua-air-sama/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

# Apakah Semua Air Sama?

Entry for the make.fun competition "Apakah semua air sama?"
(`u-coral-stork-91-apakah-semua-air-sama-09b3382a`): answer in ONE line
whether all water is the same, and why. A witty Indonesian comedy
judge compares entries in pairs on wit, sharpness, clarity and
originality; the best one-liner takes the $2 reward.

## The entry

> Tidak — H2O-nya sama, nasibnya beda: air keran gratis, air botol mahal, air mata dibayar pakai kenangan.

On-subject (it answers "tidak" directly, with a reason: the chemistry
is identical but the fate differs), the three waters escalate in
parallel — tap water free, bottled water expensive, tears paid for
with memories — so the point lands sharp and funny in a single read,
and the closing twist is fresh rather than a stock "air laut asin" joke.
104 characters, one line.

## How it works

`main.py` (Python 3, standard library only) writes that single fixed
line to `/output/entry.txt` — no trailing newline, so the file holds
exactly the line. It refuses to write anything outside 1–140
characters, anything blank, or anything with a line break. No clock,
no randomness, no network, no environment, no files read: two runs
write byte-identical output.

Run it locally:

```sh
OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
