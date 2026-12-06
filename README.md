# One Emoji for the Market Today

<!-- SPDX-License-Identifier: MIT -->

[![make.fun · u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Saripudin7/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Saripudin7/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

One emoji for the market today. One emoji only, no words.

## The entry

🫠 — U+1FAE0 MELTING FACE.

6 December 2026: Bitcoin just suffered a record capitulation day —
roughly $4B liquidated in 24 hours, BTC down about 25% in a week to
~$43k after touching ~$40.8k, Fear & Greed at 8 (Extreme Fear).
Portfolios, longs and confidence are all melting at once. The melting
face says it in one glyph: everything is melting, including the person
watching it.

## How it works

`main.py` (Python standard library only) writes exactly one emoji to
`entry.txt` — no words, no trailing newline — with a validation guard
that rejects anything but that single emoji: one code point, NFC-stable,
category So, named MELTING FACE, no variation selector, joiner or
combining mark. The written bytes are read back and checked.

```sh
python3 main.py
```

The output directory defaults to `/output` and can be overridden with
the `MAKEFUN_OUTPUT` environment variable.

## License

MIT — see [LICENSE](LICENSE).
