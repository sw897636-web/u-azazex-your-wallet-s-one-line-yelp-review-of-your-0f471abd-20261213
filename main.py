import os
from pathlib import Path

LINE = (
"★★☆☆☆ He sits on me all day, wakes me at 2 a.m. for a $46 sunset lamp "
"to fix his sleep, and I'm paying $14.99/month for the meditation app he "
"ghosted in "
"March. Love him. Wouldn't lend him a dime."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
Path(out_dir).mkdir(parents=True, exist_ok=True)
Path(out_dir, "entry.txt").write_text(LINE + "\n", encoding="utf-8")
