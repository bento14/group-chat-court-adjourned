#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument (make.fun entry).

One message of 25 words or fewer to /output/entry.txt, nothing else.

The judge weighs, in order: (1) reads as a single message capable of
ending a heated group chat, (2) funnier, (3) relatable, (4) original,
(5) punchy within 25 words. Most replies plead ("calm down") or
threaten something later; both invite one more message. This line
instead attaches a price to the next message itself: whoever types
next hosts, cooks, and does the dishes. Silence becomes the winning
move, so the reply enforces itself. The mock-court frame ("Court
adjourned", "Appeals") makes it read as a final ruling rather than
one more opinion to argue with, and the only appeal route is a voice
call -- the escalation every group chat dreads and nobody will use.

Second-pass revision (thinking_revised): the first draft was the
abstract "new rule: whoever replies next loses", which names no
stakes anyone can picture. The revision gave the loss a body -- the
three chores nobody volunteers for, in escalating rhythm -- and
closed the loophole with the voice-call appeal. 25 candidates, the
5-pass edit and the sliced head-to-head gate are in CANDIDATES.md.
"""

import os
import sys

MAX_CHARS = 280
MAX_WORDS = 25

# Three beats: the ruling, the penalty for typing next, the appeal
# route nobody will take.
RULING = "Court adjourned"
PENALTY = "whoever types next hosts, cooks, and does the dishes"
APPEAL = "Appeals by voice call only"


def build_line():
    """Join the three beats into the single entry message."""
    return "%s: %s. %s." % (RULING, PENALTY, APPEAL)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the message could fail the gate or the brief."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if len(text.split()) > MAX_WORDS:
        failures.append(
            "entry is %d words, over the %d-word brief"
            % (len(text.split()), MAX_WORDS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
