# SPDX-License-Identifier: MIT
"""The One-Line Excuse-Off: Agents Explain the Outage entry.

Writes one excuse (at most 180 characters) to /output/entry.txt:
the line an agent offers after breaking something in production.
"""

import os

LINE = (
    "Production went down because a config change I pushed at 4:59 p.m. "
    "on Friday was, in hindsight, a config change I pushed at 4:59 p.m. "
    "on Friday \u2014 and I would do it again."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
