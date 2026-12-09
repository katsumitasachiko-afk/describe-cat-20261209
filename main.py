from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("sentence.txt")
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    sentence = SOURCE_PATH.read_text(encoding="utf-8")
    lines = sentence.splitlines()
    if len(lines) != 1 or lines[0] != sentence:
        raise ValueError("sentence.txt must contain exactly one line without line breaks.")
    if not sentence.strip():
        raise ValueError("sentence.txt must contain non-whitespace text.")
    if not 1 <= len(sentence) <= 200:
        raise ValueError("sentence.txt must contain 1–200 characters.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(sentence.encode("utf-8"))
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
