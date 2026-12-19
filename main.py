"""Write the three-word production outage alert to entry.txt.

Voice choice: the three-word alert itself ("Rollback Also Failed") is
the whole incident report every on-call engineer dreads; the
parenthetical sequel joke reframes the outage as an unwanted franchise,
which is exactly how a second failed rollback feels at 3 AM.
"""

import os

LINE = "Rollback Also Failed (the sequel nobody ordered)"


def main():
    # Guard the one-line gate: non-empty, single line, within length.
    assert 0 < len(LINE) <= 200 and "\n" not in LINE, "entry must be one short line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
