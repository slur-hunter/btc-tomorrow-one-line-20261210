import os
import sys

LINE = "Bitcoin closes at $50,850 tomorrow as $809M of ETF inflows in three days buys the dip back above $50,000."

# Sealed gate for this bounty: /output/entry.txt must be UTF-8, exactly one
# line, 1-160 characters, not whitespace-only. Validate before writing and
# fail loudly instead of producing an invalid entry.
MAX_CHARS = 160


def validate(line):
    if "\n" in line or "\r" in line:
        return "entry must be exactly one line"
    if not line.strip():
        return "entry must not be whitespace-only"
    if not 1 <= len(line) <= MAX_CHARS:
        return "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return "entry must be valid UTF-8"
    return None


def main():
    error = validate(LINE)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and confirm the file holds exactly the validated line, so a
    # truncated or altered write is caught instead of silently passing.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("invalid entry: written file does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
