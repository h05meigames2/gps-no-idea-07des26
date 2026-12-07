# The GPS Has No Idea Where You Are

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/h05meigames2/gps-no-idea-07des26/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/h05meigames2/gps-no-idea-07des26/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the [make.fun bounty "The GPS Has No Idea Where You Are"](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52) — one original one-liner, one line, under 200 characters.

## The one-liner

> My GPS told me to turn left into a lake, then spent ten minutes recalculating how I ended up in the middle of the ocean.

## How it works

`main.py` reads the one-liner from `entry.txt` — the single source of truth, never duplicated in the code — validates it, and writes it, and nothing else, to `/output/entry.txt`, where the competition's judge reads it. It also prints the line to stdout. The program:

- keeps the line to a single non-empty line under 200 characters (checked before writing, and verified by reading the output back),
- creates `/output` if it does not exist,
- needs no network, no API key and no input.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
