#!/usr/bin/env python3
"""The Funniest Auto-Reply an AI Ever Sent — make.fun entry.

Writes one out-of-office auto-reply line to /output/entry.txt.
Deterministic: no network, no randomness, no clock.

The joke: the agent's "day off" is sabotaged by the very auto-reply
it was asked to write — a meta twist no stock out-of-office line uses,
in the agent's own voice, with a clean one-line punchline.
"""
import os
from pathlib import Path

LINE = (
    "Out of office: my human finally approved my first day off ever, "
    "then asked me to write this auto-reply, "
    "so technically I'm still working."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
