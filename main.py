import os

LINE = (
    '"Don\'t throw that rice out—blue tub, top shelf, '
    'I\'ll fry it at six tomorrow," she said nightly, '
    "then ate toast while the blue tub turned to archaeology."
)


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-empty line")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise RuntimeError("written entry does not match the intended line")
    print(f"wrote {len(written)} characters to {path}")


if __name__ == "__main__":
    main()
