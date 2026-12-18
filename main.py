"""CatProof: one hybrid line, app listing on the surface, late excuse inside."""

import os
import sys
from pathlib import Path

PROMISE = "Get to work on time with CatProof"
FEATURES = (
    "it films your cat asleep on your work badge, "
    "timestamps the evidence, and sends it to your boss"
)
CLOSER = "Download your alibi."


def build_line() -> str:
    return f"{PROMISE}: {FEATURES}. {CLOSER}"


def pick_output_dir() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return Path(from_env)
    return Path("/output")


MAX_CHARS_WITH_NEWLINE = 160


def check_line(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) + 1 > MAX_CHARS_WITH_NEWLINE:
        raise ValueError(f"entry is {len(line)} chars, over the 160 limit")
    line.encode("utf-8")  # raises if the text is not clean UTF-8


def main() -> int:
    line = build_line()
    check_line(line)
    target_dir = pick_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
