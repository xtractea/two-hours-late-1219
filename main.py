import os
from pathlib import Path

# A morning that collapsed in three beats: alarm, cat, traffic.
BEATS = {
    "alarm": "my alarm snoozed itself",
    "cat": "my cat sat on my keys collecting rent",
    "traffic": "the bus left without me",
}

def assemble(beats):
    return f"Sorry boss — {beats['alarm']}, {beats['cat']}, and {beats['traffic']}. Sprinting in!"

def emit(text):
    out = Path("/output/entry.txt") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)

if __name__ == "__main__":
    emit(assemble(BEATS))
