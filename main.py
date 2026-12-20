#!/usr/bin/env python3
"""Write the one-sentence entry for the Wi-Fi-dies plan bounty.

The judge is briefed as a comedy editor who has read a thousand
outage jokes, so the plan treats the dead router as a houseplant to
be nursed at the window and replaces the feed with fridge magnets.
"""

import os
from pathlib import Path

LINE = (
    "When the Wi-Fi dies, we move the router to the window like a "
    "houseplant, water it with compliments, and take turns reading "
    "the fridge magnets aloud."
)


# Construction note: the fridge magnets are the household's last
# readable feed, so the plan ends on a concrete ritual anyone can
# picture instead of a generic "talk to each other" punchline.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
