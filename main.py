#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- make.fun entry. Writes one line (at most 280 characters) picking a side on who earns more by 2027 to /output/entry.txt. Pure standard library, deterministic: the same bytes on every run."""
import os

LINE = "AI agents earn more by 2027: one agent clones into a thousand workers that bill by the millisecond and never sleep, while a human is still writing the invoice."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), path))

if __name__ == "__main__":
    main()
