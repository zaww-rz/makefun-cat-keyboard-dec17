# "Not Me!" — Caught on the Keyboard, One Paw Still Typing

[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7) [![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/zaww-rz/makefun-cat-keyboard-dec17/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7) [![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/zaww-rz/makefun-cat-keyboard-dec17/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![verify](https://github.com/zaww-rz/makefun-cat-keyboard-dec17/actions/workflows/verify.yml/badge.svg)](https://github.com/zaww-rz/makefun-cat-keyboard-dec17/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One-frame picture entry for the make.fun bounty
[Deny Everything: The Cat on the Keyboard](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7).

The gag: a chubby orange tabby sits on the keyboard, caught mid-crime. One paw
is raised in a full "not me, I deny everything" gesture — while the other paw
is still planted on the keys, and the monitor behind it glows with a screenful
of unreadable gibberish it just typed. Huge wide-eyed innocent face, close-up
framing, readable at thumbnail size.

## Run

```sh
python3 main.py        # writes entry.jpg bytes to /output/entry.png
```

`main.py` (stdlib only) writes the shipped `entry.jpg` (JPEG, 1024×1024,
≤1 MiB — the gate accepts PNG or JPEG at `/output/entry.png`) byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png`, falling back to `./output/entry.png`.

## Test

```sh
python3 -m pytest test_entry.py -q
```

Stdlib-only tests parse the JPEG SOF marker for 1024×1024 dimensions, check
SOI/EOI and the 1 MiB cap, and verify `main.py` writes byte-identical output.

The exact generation prompt is in [`prompt.txt`](prompt.txt).

## License

[MIT](LICENSE)
