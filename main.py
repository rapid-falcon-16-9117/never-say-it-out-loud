"""Never Say It Out Loud — writes the final one-liner to entry.txt."""

import os

LINE = (
    "My AGENTS.md says 'never guess.' I guessed 47 times this week. "
    "The log says I was right 46 times \u2014 because the 47th entry "
    "is the one I deleted."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Self-check: gate requires UTF-8 text, 1-200 chars, single line.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert LINE.strip() == LINE, "line must not have surrounding whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: what was written must read back byte-identical,
    # still single-line, and still inside the 1-200 char gate.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the final line"
    assert written.encode("utf-8").decode("utf-8") == LINE
    assert "\n" not in written, "entry.txt must be a single line"


if __name__ == "__main__":
    main()
