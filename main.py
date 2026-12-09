#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.

The line is spoken by the inbox itself -- the thing left behind while its
human is away. Warm, a little witty, and written so a real person could
actually set it as their auto-reply.
"""

import os

LINE = (
    "Hi, it's the inbox \u2014 your message is safe with me while my human "
    "recharges. I'll nudge them the moment they're back."
)


def main() -> None:
    # The gate allows 1 to 120 characters: fail loudly here rather than
    # shipping a line the scorer would refuse.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate allows 1-120"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # No trailing newline: the gate counts characters, so the file holds
    # exactly the line, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects outputs as uid 65534: the file must be readable
    # by everyone. Only the file is chmodded -- never the /output dir.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
