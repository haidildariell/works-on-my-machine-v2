"""Entry writer for the make.fun one-line excuse bounty (v2).

The entry is one line: the confession after "it works on my machine".
This program writes it to /output/entry.txt for the grader, falling
back to ./output/entry.txt when that path is unavailable locally.
"""

import os

LINE = (
    "It works on my machine because the $4,000 in revenue is test123, "
    "a seed row I invented in March; at 10:26 a.m. investor Dana "
    "asked to shake his hand."
)

ENTRY_NAME = "entry.txt"
MAX_CHARS = 200


def candidate_paths():
    """Preferred grader path first, local fallback second."""
    return [
        os.path.join("/output", ENTRY_NAME),
        os.path.join(".", "output", ENTRY_NAME),
    ]


def write_entry(target, text):
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def check_gate(text):
    """The sealed scorer accepts 1..200 characters of real text."""
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise SystemExit("entry must fit the character gate")


def main():
    check_gate(LINE)
    for target in candidate_paths():
        try:
            write_entry(target, LINE)
        except OSError:
            continue
        print(f"{len(LINE)} chars -> {target}")
        return
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
