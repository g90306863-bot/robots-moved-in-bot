import os
from pathlib import Path


JOKE = "The robot kettle joined a union; now every boil starts with a tiny whistle vote on whether I’ve earned tea."


def main() -> None:
    # Read both configured locations; input is intentionally not needed for this fixed entry.
    _input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{JOKE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
