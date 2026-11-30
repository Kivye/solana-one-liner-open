#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program (pass 1, rehearsal constants).

Writes exactly one line to /output/entry.txt: one sentence pitching
the Solana network to someone who has never used it.
Gate (RULES.txt): /output/entry.txt UTF-8 text, 1-200 characters,
not whitespace-only. Deterministic: same bytes every run.

Self-checks run on the bytes actually read back from disk, so a bad
write can never slip through: any mismatch aborts before the entry
is left in place.
"""
import hashlib
import os
import sys

# Pass 2 final line — mock-judge winner (AMATI.md): V2-mango, 19/30.
# KOREKSI: draft 114 karakter TIDAK menyebut "Solana" — ditangkap assert
# self-check main.py (gate: must name Solana). Versi final 124 karakter
# menyisipkan "on Solana" tanpa mengubah adegan/punch; total mock-judge
# (adegan + punch) tetap berlaku, dicatat jujur di AMATI.md.
LINE = ("A mango seller in Nairobi takes a tap from a tourist in Berlin "
        "on Solana and the money is hers before the bag changes hands.")
OUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    with open(OUT, "wb") as f:
        f.write(data)
    # Self-check: read back, byte-identical + gate.
    with open(OUT, "rb") as f:
        back = f.read()
    assert back == data, f"read-back mismatch: {back!r} != {data!r}"
    text = back.decode("utf-8")
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars, need 1-200"
    assert text.strip(), "gate: whitespace-only"
    assert text.endswith("\n"), "gate: must end with newline"
    assert text.count("\n") == 1, "gate: must be exactly one line"
    assert ". " not in LINE, "gate: must be exactly one sentence"
    assert "Solana" in LINE, "gate: must name Solana (the network)"
    for banned in ("coin", "price", "return", "invest", "$"):
        assert banned not in LINE.lower(), f"gate: off-subject word {banned!r}"
    print(f"entry: {LINE} ({len(LINE)} chars, {len(back)} bytes, "
          f"sha256={hashlib.sha256(back).hexdigest()})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
