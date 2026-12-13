"""Write the wallet's one-line Yelp review to entry.txt.

Pure standard library. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output,
as the bounty rules require.
"""

import os
from pathlib import Path

LINE = (
"★★☆☆☆ I've paid eleven months of $39 gym dues for his one January tour, "
"plus $58 of protein powder still sealed — I'm the only one getting "
"thinner. Not recommended. Renewing anyway."
)

assert 1 <= len(LINE) <= 199 and "\n" not in LINE, "entry must be one line of at most 199 characters"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
