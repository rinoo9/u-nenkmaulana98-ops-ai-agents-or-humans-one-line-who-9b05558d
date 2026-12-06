#!/usr/bin/env python3
"""One-line entry for the make.fun bounty "AI Agents or Humans:
Who Earns More by 2027?".

The entry backs the agents. The reasoning behind the line: an agent is
software, so one agent can copy itself into a thousand parallel workers
at almost no extra cost. Those workers charge for every millisecond they
run and they never clock out, never sleep, never take a weekend off.
A human, meanwhile, works one shift at a time and still has to sit down
and write the invoice afterwards. Scale and uptime, not skill, is what
decides the paycheck.

This script does one thing: it writes that single line, exactly as-is,
to /output/entry.txt. No input, no network, no randomness — the same
bytes every time, using only the Python standard library.
"""
import os

# The entry, assembled from its three beats so each idea reads on its own:
# the verdict, the agents' advantage, and the human left behind.
_VERDICT = "AI agents earn more by 2027: "
_AGENT_EDGE = "one agent clones into a thousand workers that bill by the millisecond and never sleep, "
_HUMAN_LEFT_BEHIND = "while a human is still writing the invoice."

LINE = _VERDICT + _AGENT_EDGE + _HUMAN_LEFT_BEHIND

def write_entry():
    # Make sure the output folder exists, then write the line as UTF-8
    # with no trailing newline — the entry is the line, nothing more.
    destination_folder = "/output"
    os.makedirs(destination_folder, exist_ok=True)
    entry_path = os.path.join(destination_folder, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {entry_path}")


if __name__ == "__main__":
    write_entry()
