#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets the broken verification loop:
agents declaring work done without ever running the real checks.

The line is a paste-ready instruction: it names the exact behavior
(run the full test suite and the real commands end to end), closes
the loop the agent would otherwise skip (quote the exact output
instead of claiming a result), and stays short enough to remember.
Standard library only, no network, deterministic.
"""

import os

SENTENCE = (
    "Never call a task done until you have run the full test suite and "
    "the real commands end to end, then quote the exact output: the "
    "passing run, or the failing lines you still owe."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# Words the line must carry to count as a verification-loop fix:
# it must name a check to run and evidence to report.
REQUIRED_WORDS = ("test", "quote")


def check_sentence(sentence):
    """Validate the line before writing it out."""
    if not (1 <= len(sentence) <= MAX_CHARS):
        raise SystemExit(
            "sentence must be 1-%d characters, got %d"
            % (MAX_CHARS, len(sentence))
        )
    if sentence.strip() == "":
        raise SystemExit("sentence must not be only whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise SystemExit("sentence must be a single line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    lowered = sentence.lower()
    missing = [w for w in REQUIRED_WORDS if w not in lowered]
    if missing:
        raise SystemExit(
            "sentence must name a check to run and evidence to report; "
            "missing: %s" % ", ".join(missing)
        )


def main():
    check_sentence(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # Read back and confirm the file holds exactly the sentence.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE:
        raise SystemExit("read-back mismatch: file differs from sentence")
    print("wrote %d characters to %s" % (len(SENTENCE), OUTPUT_PATH))
    print("verified: file matches the sentence byte for byte")


if __name__ == "__main__":
    main()
