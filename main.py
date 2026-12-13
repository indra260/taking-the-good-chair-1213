"""One line to the boss, delivered exactly as written.

The entry is a single fixed sentence for the boss-line bounty:
the narrator found their own job posted at a higher salary,
applied for it, and now needs PTO approved for the interview.
This program stores that sentence, checks it against the gate
(one clean line, at most 200 characters), and writes it to the
output file the grader reads. Set ENTRY_OUTPUT to redirect the
destination during local tests; the text itself never changes,
so every run emits byte-identical output.
"""

import os

ENTRY = (
    "I saw my own job posted for $18,000 more than you pay me, "
    "so I applied — please approve my PTO for the interview."
)

LIMIT = 200


def validate(text):
    """Refuse anything that is not one clean line inside the gate."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("length outside the 1-200 gate: %d" % len(text))
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single trimmed line")
    if "$18,000" not in text:
        raise ValueError("the exact salary gap went missing")
    if not text.endswith("approve my PTO for the interview."):
        raise ValueError("the closing request went missing")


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
