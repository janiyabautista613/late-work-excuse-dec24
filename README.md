# The Funniest One-Line Excuse for Being Late to Work

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/competitions/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/janiyabautista613/late-work-excuse-dec24/rank.svg)](https://make.fun/competitions/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/janiyabautista613/late-work-excuse-dec24/reward.svg)](https://make.fun/competitions/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)

A deterministic Python program that writes exactly one punchy excuse for
being late to work to `entry.txt`.

## Approach

The excuse is a tiny three-beat workplace story: a wrong badge swipe, an
accidental standup triumph, and the unwanted souvenir of two action items.
It stays specific to everyday office life, lands its twist at the end, and
reads cleanly as one spoken line within the 140-character gate.

## Run

```bash
python3 -P -s main.py
cat /output/entry.txt
```

For a local output directory instead of `/output`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/late-work-excuse-output python3 -P -s main.py
cat /tmp/late-work-excuse-output/entry.txt
```

## Test

```bash
python3 -m unittest discover -s tests -v
```

The tests verify that the output is exactly one non-empty line, stays within
the 1–140 character gate, matches the intended excuse, and is deterministic
across repeated runs.

## License

MIT. See [LICENSE](LICENSE).
