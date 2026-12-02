"""Last Words at 1 Percent — entry program.

Writes one line, the funniest last words a phone could say as its
battery hits 1%, to /output/entry.txt.

The text was chosen by a 32-candidate tournament (self-jury, then
external proxy duels against the brief's five criteria) plus a rewording
test in which it beat the tournament leader two calls to none. It is a
phone-voice farewell: the phone confesses it was never really at 100%,
and its last 1% is the most honest it has ever been.
"""

import os

TEXT = (
    "Funny thing about 100%: I never was. I peaked at 99, lied for three "
    "years, and this 1% is the most honest I've ever been — the signal "
    "bars finally stopped pretending."
)

OUTPUT_PATH = "/output/entry.txt"

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
# Fail loudly rather than write a text the gate would refuse.
MAX_CHARS = 200


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(TEXT)} characters; gate allows 1-{MAX_CHARS}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # The gate reads /output as any user: the folder must be 0755 and the
    # file 0644 (platform-makefun G1/G15). makedirs alone inherits the
    # caller's umask, which measured 770 in our replication run.
    os.chmod(os.path.dirname(OUTPUT_PATH), 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
