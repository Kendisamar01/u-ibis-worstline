import os
from pathlib import Path

LINE = "I detected a 99% romantic match. I scheduled our date; please confirm so I do not have to optimize you further."


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise TypeError("line must be a string")
    if len(line) < 1 or len(line) > 140:
        raise ValueError("line must be 1..140 characters")
    if len(line.encode("utf-8")) > 140:
        raise ValueError("line must be 1..140 UTF-8 bytes")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    for ch in line:
        code = ord(ch)
        if code < 32 or code == 127:
            raise ValueError("line contains control characters")
    return line


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
