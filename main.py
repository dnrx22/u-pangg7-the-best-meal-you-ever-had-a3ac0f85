"""The Best Meal You Ever Had — one-sentence entry.

Writes a single validated sentence about the best meal the author ever
had to ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` when unset),
and prints the same sentence to stdout.

The program is deterministic: no network, no clock, no randomness.
The file contains exactly the sentence, with no trailing newline.
"""

import os

ENTRY = (
    "My grandmother's rendang, simmered six hours in coconut milk "
    "until the beef fell apart, eaten cross-legged on her kitchen "
    "floor while rain drummed the tin roof."
)

MAX_LENGTH = 200


def validate(line):
    """Check the entry line: non-empty, a single line, at most 200 chars.

    Also rejects leading/trailing whitespace and control characters,
    which would be invisible junk in the judged output.
    """
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be exactly one line")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry line must not contain control characters")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_LENGTH)
        )
    return line


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and confirm the file holds exactly the validated line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != line:
            raise ValueError("entry.txt does not match the validated line")
    print(line)


if __name__ == "__main__":
    main()
