"""Your Alarm Clock Writes Your Excuse Note.

The clock tells its side: it rang on time, it was snoozed into
submission, and it will not carry the whole blame by itself.
Standard library only; writes entry.txt for the grader.
"""

import os

# The line is assembled beat by beat:
# - a formal excuse-note opening, because the clock is taking
#   this disciplinary hearing very seriously;
# - the plain fact that it rang at seven, exactly as hired;
# - the owner's counteroffer, delivered nine times by snooze;
# - the confession: somewhere in there, employee became accomplice.
HEAD = "To whom it may concern:"
RANG = "I rang at seven,"
SNOOZED = "he snoozed me nine times,"
CONFESSION = (
    "and by the seventh snooze we weren't clock and owner "
    "anymore — we were accomplices."
)

EXCUSE = " ".join([HEAD, RANG, SNOOZED, CONFESSION])


def validate(text):
    """Mirror the gate: UTF-8, 1..200 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1..200")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("the entry is a single line")
    text.encode("utf-8")
    return text


def main():
    text = validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    # Plain open() rather than mkstemp, then pin mode 0644 so the
    # grader can always read the file back.
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
