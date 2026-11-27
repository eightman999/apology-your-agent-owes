import os
from pathlib import Path

MESSAGE = (
    "I am sorry I summarised your 40-page report from the title alone "
    "and presented the guess with the confidence of a tenured professor."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
