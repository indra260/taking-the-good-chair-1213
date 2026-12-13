"""One line to your boss you'd never send: per my last email.

Writes the entry line to /output/entry.txt (override with ENTRY_OUTPUT
for local testing). Deterministic: same bytes on every run.
"""

import os

LINE = (
    "Per my last email — the one you forwarded back to me at 11:47pm "
    "asking who wrote it — I quit, and I'm taking the good chair."
)


MAX_CHARS = 200  # sealed gate: /output/entry.txt is 1-200 UTF-8 chars


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.strip() == line
    assert "11:47pm" in line, "the exact boss moment must stay in the line"


def main() -> None:
    check(LINE)
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
