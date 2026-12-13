"""The resignation letter grows one day per circle-back.

A tiny deterministic program: it stores the single entry line for the
boss-line bounty and writes it, unchanged, to the output file the
grader reads. Set ENTRY_OUTPUT to redirect it during local tests.
"""

import os

ENTRY = (
    "Every time you say 'let's circle back,' I add a day to my "
    "resignation letter — it's now 214 pages, and page one just "
    "says 'per my last circle.'"
)

LIMIT = 200  # the bounty gate allows at most 200 characters


def validate(text):
    """Refuse anything outside the sealed one-line gate."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(len(text))
    if "\n" in text or text != text.strip():
        raise ValueError("not one clean line")
    if "214 pages" not in text:
        raise ValueError("page count missing")
    if not text.endswith("'per my last circle.'"):
        raise ValueError("closing twist missing")


def emit():
    validate(ENTRY)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    emit()
