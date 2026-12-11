"""One-line excuse entry: writes the line to /output/entry.txt."""

ENTRY = (
    "It works on my machine because 'gourd_mode' is on only for staff "
    "IDs under 900 and I'm #14 \u2014 at 8:03 Lena watched it fail, "
    "then her screen grew a pumpkin."
)


TARGETS = ("/output/entry.txt", "entry.txt")


def write_entry():
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 200-char gate"
    written = []
    for path in TARGETS:
        try:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            written.append(path)
        except OSError:
            continue
    return written


def main():
    written = write_entry()
    print(ENTRY)
    print(len(ENTRY), "chars ->", ", ".join(written) or "nowhere")


if __name__ == "__main__":
    main()
