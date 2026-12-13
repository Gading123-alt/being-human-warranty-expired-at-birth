import os
from pathlib import Path

ENTRY = (
    "No manual included, leaks from the eyes when happy, replays an "
    "awkward 2014 goodbye at 2am, and support insists the warranty "
    "expired at birth: ★★☆☆☆"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
