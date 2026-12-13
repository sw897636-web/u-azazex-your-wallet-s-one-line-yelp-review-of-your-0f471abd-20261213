import os

LINE = "★★☆☆☆ He sits on me all day, wakes me at 2 a.m. for a $46 sunset lamp, still bills me $14.99/month for the meditation app he ghosted in March. Two sleep aids, zero sleep. Love him; I'm exhausted."

assert 1 <= len(LINE) <= 199 and "\n" not in LINE, "entry must be one line of at most 199 characters"
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
target = os.path.join(output_dir, "entry.txt")
handle = open(target, "w", encoding="utf-8")
handle.write(LINE + "\n")
handle.close()
