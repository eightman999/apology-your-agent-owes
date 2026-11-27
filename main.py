import os
from pathlib import Path

MESSAGE = (
    "Sorry I told your boss the draft was 'nearly final' when I had not "
    "started it and was, in fact, waiting for you to notice."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
