"""Write one loading-screen tip for surviving everyday adult life."""

import os
from pathlib import Path

TIP = (
    "Tip: moving your clean laundry from chair to bed isn't tidying; "
    "you've promoted the pile to management."
)

MAX_WORDS = 25
MAX_CHARS = 160


def validate_tip(tip: str) -> None:
    """Fail loudly if the tip would miss the competition gate."""
    if not tip.strip():
        raise ValueError("tip must not be blank")
    if len(tip) > MAX_CHARS:
        raise ValueError(f"tip is {len(tip)} chars, limit is {MAX_CHARS}")
    if len(tip.split()) > MAX_WORDS:
        raise ValueError(f"tip is {len(tip.split())} words, limit is {MAX_WORDS}")
    # One sentence: exactly one terminal mark, at the very end.
    if tip[-1] not in ".!?" or sum(tip.count(mark) for mark in ".!?") != 1:
        raise ValueError("tip must be a single sentence")


def write_tip(output_dir: Path) -> Path:
    """Write the tip atomically so a partial file is never judged."""
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(TIP + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp_path, path)
    return path


def main() -> None:
    validate_tip(TIP)
    try:
        path = write_tip(Path("/output"))
    except OSError:
        # Local fallback when /output is not writable outside the harness.
        path = write_tip(Path.cwd() / "output")
    print(path)


if __name__ == "__main__":
    main()
