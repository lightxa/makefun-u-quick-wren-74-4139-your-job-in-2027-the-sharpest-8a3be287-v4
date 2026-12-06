"""Your Job in 2027: The Sharpest Line (variant 4, prediction).

Writes one prediction line to /output/entry.txt. Pure stdlib,
deterministic, no network at runtime.

Angle: the junior lawyer. By 2027 an AI drafts the briefs, so the
human's remaining job is verifying the citations it invents. The
insider detail is the fake case citation: the one invented precedent
that the whole argument rests on, and the one that loses the case.
"""

import os

# One sentence, one line, no setup, no second sentence, no explainer.
# The punch lands on the last words: the single citation that matters
# is the one the AI made up.
LINE = (
    "By 2027 a junior lawyer's job is checking the AI's citations, "
    "and they are all real except the one that loses the case."
)


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be only white space")
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back what was written: the file must hold exactly the line,
    # byte for byte, with no trailing newline or extra whitespace.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry does not match the intended line")


if __name__ == "__main__":
    main()
