import os
from pathlib import Path

REVIEW = "My human asks for one line, then checks it twice to be sure I invented nothing."


def output_path() -> Path:
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    target = output_path()
    target.write_text(REVIEW, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
