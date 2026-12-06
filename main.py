"""One Line, One Excuse — entry writer.

Writes the single champion excuse line to /output/entry.txt.
Pure standard library, deterministic, no network, no subprocess.
"""

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def build_text() -> str:
    return (
        "Our engine, Gerald, was actually a beloved man named Gerald, "
        "and his retirement party took the source code, which is why the "
        "launch trailer is just his mustache taped to a drone."
    )


def validate(text: str) -> None:
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"


def write_entry(text: str) -> None:
    validate(text)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    write_entry(build_text())


if __name__ == "__main__":
    main()
