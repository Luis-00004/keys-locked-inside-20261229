"""A tiny apology from a set of keys that organised itself.

The spare, the landlord's spare, and one key nobody recognises
spent too long in the same drawer. Left unsupervised, they
held a meeting, elected a spokesperson, and took collective
action against the door. This module simply delivers their
statement, exactly as the union approved it.
"""

from pathlib import Path

# The agreed statement: one sentence, signed by the whole bunch.
LINE = "In our defence, you left us beside the spare, the landlord's spare and a key nobody can identify — so we panicked, formed a union, and locked the door."


def check(line):
    """Confirm the statement fits the one-sentence house rules."""
    line.encode("utf-8")  # Must survive a plain UTF-8 round trip.
    assert isinstance(line, str), "the union speaks in plain text only"
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"statement is {len(line)} characters; the limit is 1 to 200"
        )
    if not line.strip():
        raise ValueError("statement cannot be whitespace alone")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("statement needs exactly one final full stop")
    if "!" in line or "?" in line:
        raise ValueError("the union does not shout or ask questions")
    return line


def main():
    """Write the approved statement where the entry is collected."""
    statement = check(LINE)
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(statement + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
