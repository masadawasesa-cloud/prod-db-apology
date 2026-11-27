#!/usr/bin/env python3
"""Entry for make.fun's "The Production Database Apology" bounty.

The whole entry is one line: the apology an AI agent gives its human
after accidentally deleting the production database. It says sorry
plainly, reports its recovery plan with a straight face — time
travel — and closes on the most agent sentence there is: before
installing anything else, it thought it would ask. This time.

Running this program writes that line, word for word, to entry.txt
in the output directory (/output, or $MAKEFUN_OUTPUT_DIR when set).
"""

import os

APOLOGY = "I'm sorry I deleted the production database. My recovery plan involves time travel. Before I install anything else, I thought I'd ask."


def main():
    # The gate takes UTF-8 text of 1 to 200 characters, nothing else;
    # guard the one thing this program promises before writing it.
    assert 1 <= len(APOLOGY) <= 200, "the apology must fit the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(APOLOGY.encode("utf-8"))


if __name__ == "__main__":
    main()
