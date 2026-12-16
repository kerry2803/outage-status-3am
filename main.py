import os
from pathlib import Path

ENTRY = "3:03 a.m. I'm the status page: a customer bought our rival at 3:02 and sent the receipt. Production's down, we're fixing it; I framed it."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    if target.read_text(encoding="utf-8") != ENTRY or not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry.txt read-back guard failed")


if __name__ == "__main__":
    main()
