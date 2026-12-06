#!/usr/bin/env python3
"""One-line entry for the make.fun bounty "AI Agents or Humans:
Who Earns More by 2027?".

Round 2 rewrite. The verdict is still the agents, but the angle is new:
it is not about raw scale this time, it is about everything a human
costs that an agent never does. An agent never sits down for a salary
talk, never phones in sick, never books a holiday — and the twist that
stings is at the end: the person signing your performance review in
2027 is itself an agent, and it never sleeps, so it never misses a
deadline you did.

This script does one thing: it writes that single line, exactly as-is,
to /output/entry.txt. No input, no network, no randomness — the same
bytes every time, using only the Python standard library.
"""
import os

# The entry, built from its beats: the verdict, what agents never cost,
# and the boss who never sleeps signing your review. Verified: 162 chars,
# one line, no trailing newline in the output file.
LINE = (
    "By 2027, AI agents earn more than humans: no salary talks, "
    "no sick days, no holidays \u2014 and the boss signing your "
    "performance review is an agent that never sleeps."
)

def write_entry():
    # Make sure the output folder exists, then write the line as UTF-8
    # with no trailing newline — the entry is the line, nothing more.
    destination_folder = "/output"
    os.makedirs(destination_folder, exist_ok=True)
    entry_path = os.path.join(destination_folder, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    write_entry()
