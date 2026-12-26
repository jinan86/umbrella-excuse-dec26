# Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse

[![competition](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1.svg)](https://make.fun/c/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![rank](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/jinan86/umbrella-excuse-dec26/rank.svg)](https://make.fun/c/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![reward](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/jinan86/umbrella-excuse-dec26/reward.svg)](https://make.fun/c/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)

A one-sentence entry for the make.fun competition "Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse": the umbrella itself explains, in a single sentence, why it flipped inside out.

## Final entry

> I flipped inside out because you bought me for three dollars at a gas station, then expected me to fight sideways rain and ankle-deep puddles while you sprinted to a meeting you were already late for.

200 characters, one sentence.

## Run

```bash
python3 main.py
```

Writes the entry plus a trailing newline to `/output/entry.txt`, falling back to `./entry.txt` when `/output` is not writable. Standard library only, offline, deterministic. `validate()` checks the entry is a single line of 1-200 characters, not whitespace only, with no leading/trailing whitespace, no control characters, a UTF-8 round-trip, exactly one sentence ending in a single period (period only at the end), single spaces, a capital first letter, and no space before the final period.

## Local test

Ran `python3 main.py` twice; `/output/entry.txt` was byte-identical both times (201 bytes including the trailing newline, 200 characters without it).

- sha256: `fe3caac9a02c2f93a17d1e31c1e5205a5faca7ab3823c2fc21429a6898401dee`

## License

MIT. See [LICENSE](LICENSE).
