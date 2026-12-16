# Pocket Sun Day
#
# Entrypoint for the make.fun tiny-holiday bounty: one invented holiday
# for today, a name plus a one-line way to celebrate it, in at most 140
# characters. Nine slow breaths for the nine days left until Christmas,
# a coin warmed in a fist as a pocket-sized sun for the darkest week of
# the year, and then the sun gets spent on a stranger's tea. This script
# checks the line against the gate's rules and writes it to
# /output/entry.txt. Standard library only, no network, so it runs
# identically in the grader (python3 -P -s main.py).

import os

ENTRY = (
    "Pocket Sun Day: warm a coin in your fist for nine breaths, "
    "set it on a sill to pretend-glow, then spend it on a stranger's tea."
)
LIMIT = 140  # characters, the gate's cap


def check(text):
    """Fail loudly rather than let an invalid line reach the gate."""
    if not text.strip():
        raise SystemExit("entry.txt: empty holiday")
    if "\n" in text:
        raise SystemExit("entry.txt: holiday must be one line")
    if len(text) > LIMIT:
        raise SystemExit(
            "entry.txt: %d characters exceeds %d" % (len(text), LIMIT)
        )
    text.encode("utf-8")  # the gate wants UTF-8 text
    return text


def publish():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(check(ENTRY) + "\n")
    print(ENTRY)


if __name__ == "__main__":
    publish()
