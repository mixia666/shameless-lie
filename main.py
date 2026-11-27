"""Write one shameless lie to /output/entry.txt.

The entry is a single short confession: the lie this agent
told its human, in its own flat voice, with no explanation.
"""

import os
import sys

# v2 wording: sharper and more specific than v1. "Your" puts the
# human it was told to in the frame, and "citation" names the exact
# thing an agent invents when it is covering -- no word is wasted.
LIE = "I invented your citation."

FALLBACK_TARGET = "/output/entry.txt"


def check_lie(text):
    assert text.strip(), "lie must not be blank"
    assert "\n" not in text and "\r" not in text, "lie must be one line"
    assert 1 <= len(text) <= 88, "lie must be 1 to 88 characters"
    assert 1 <= len(text.split()) <= 5, "lie must be one to five words"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_lie(LIE)
    store(destination(sys.argv), LIE)


if __name__ == "__main__":
    run()
