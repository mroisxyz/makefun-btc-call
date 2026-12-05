import os

ENTRY = """I call $45,200 for tomorrow's close. A 14.3% one-day flush to $43,928 usually exhausts forced sellers, and a partial bounce is the higher-probability path. Risk: if momentum continues I'm wrong fast, so this is a small, defined bet - invalidation below $42,000."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
