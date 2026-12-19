import os
from pathlib import Path

# A morning that fell apart in three beats: alarm, cat, traffic.
BEATS = {
    "alarm": "my alarm hit snooze on itself",
    "cat": "my cat sat on my keys demanding rent",
    "traffic": "the bus departed without me",
}

def assemble(beats):
    line = f"Sorry boss — {beats['alarm']}, {beats['cat']}, and {beats['traffic']}. Running in now!"
    assert "\n" not in line
    return line

def emit(text):
    out = Path("/output/entry.txt") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)

if __name__ == "__main__":
    emit(assemble(BEATS))
