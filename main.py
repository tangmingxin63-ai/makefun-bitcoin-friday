"""Bitcoin next Friday: one number, one reason. Based on ~$48,456 on 2026-12-13, after a sharp weekly rebound amid extreme fear.

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR if set,
otherwise /output (with a local output/ fallback outside the grader).
"""

import os

LINE = '$51,240 next Friday: extreme fear plus a sharp weekly rebound leaves crowded shorts as fuel for a squeeze through overhead supply.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
