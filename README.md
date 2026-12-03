# cat-one-star-review

[![make.fun · u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/museweilejing923/cat-one-star-review/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/museweilejing923/cat-one-star-review/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

The entry:

> One star. He bought a chair for his back and a keyboard for my butt. I am the meeting now.

90 characters, limit 130; 20 words.

The review is unmistakably the cat's verdict on the home office: the owner bought a chair for his back and, as far as the cat is concerned, a keyboard for her butt. The grievance is concrete — chair, keyboard, the video-call meeting she now interrupts by sitting on it — and the last line lands the takeover: she is the meeting now. Every word earns its place inside the short word limit, with a sharp opening verdict and a closing punchline.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and checks it before anything is written. The shape check rejects a blank line, a double space, a line past 130 characters, a line past 22 words (counted by the `word_count` helper), any control character, and any text that is not encodable as UTF-8, as the gate requires. The voice check keeps the three beats the joke depends on — "One star", "keyboard for my butt", and "I am the meeting now" — and requires the closing full stop. The first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `word_count` — counts words by whitespace split, the way the word limit does
- `validate_shape` — not blank, no double space, at most 130 characters, at most 22 words, no control characters, encodable as UTF-8
- `validate_voice` — keeps "One star", "keyboard for my butt", and "I am the meeting now", and ends with a full stop
