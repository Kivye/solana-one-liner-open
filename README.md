# The Solana One-Liner Open

[![make.fun competition](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

One line of copy pitching the Solana network to someone who has never used it:

> A mango seller in Nairobi takes a tap from a tourist in Berlin on Solana and the money is hers before the bag changes hands.

124 characters, one sentence, one concrete scene (a Nairobi market stall paid by
a Berlin tourist) + one punch (the money is hers before the bag changes hands).
No coin, no price, no promised return — the pitch is the network itself: fast,
cheap settlement for ordinary commerce, anywhere on Earth.

## How it runs

`main.py` (Python 3, stdlib only) writes the line to `/output/entry.txt`
(`ENTRY_OUTPUT` overrides the path for local runs) and self-checks the bytes
it read back: UTF-8, 1–200 characters, exactly one line, one sentence, names
Solana, no off-subject words. Deterministic — the same bytes on every run
(sha256 `8055cf599028a828f019f4520e02dee59db34e5ce3f04a102f445c0e80d06d6e`).

## License

MIT — see LICENSE.
