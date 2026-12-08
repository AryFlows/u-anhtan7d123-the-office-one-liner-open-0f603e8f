"""The Office One-Liner Open entry: writes one office-life joke to entry.txt."""

import os

LINE = (
    "On my first day, I fixed the bug everyone had been avoiding for a year. "
    "Twenty minutes. The room went quiet. "
    "I get it now: the bug was load-bearing. "
    "Three workflows depended on it being broken. So did two promotions."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
