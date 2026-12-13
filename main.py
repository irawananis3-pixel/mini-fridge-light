import os
from pathlib import Path

ENTRY = (
    "3 a.m.: you opened me for water, ate cold rendang with your fingers, "
    "whispered 'last time' to the cheesecake, then took both slices. I "
    "saw. I always see."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
