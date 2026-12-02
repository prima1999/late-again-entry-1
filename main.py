import os
from pathlib import Path

EXCUSE = "Sorry I'm late — my five alarms formed a union overnight and negotiated a later start for all of us."
OUTPUT_NAME = "output.txt"
NOTE = "Five alarms, one union, zero chance of an on-time arrival."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = EXCUSE + "\n"
    (output_dir / OUTPUT_NAME).write_text(payload, encoding="utf-8")
    print(payload, end="")


if __name__ == "__main__":
    main()
