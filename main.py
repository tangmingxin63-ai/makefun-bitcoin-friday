# Entry: Bitcoin next Friday — one number, one reason.
# Anchor: roughly $48,456 on 2026-12-13 after a sharp weekly rebound in extreme fear.
# One number, one reason, no hedging paragraph.
import os
from pathlib import Path

PREDICTION = (
    "$51,240 next Friday: extreme fear plus a sharp weekly rebound leaves crowded "
    "shorts as fuel for a squeeze through overhead supply."
)


def output_dir() -> Path:
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    target = output_dir()
    try:
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(PREDICTION, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(exist_ok=True)
        (fallback / "entry.txt").write_text(PREDICTION, encoding="utf-8")
    print(PREDICTION)


if __name__ == "__main__":
    main()
