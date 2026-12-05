#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — writes the entry line to /output/entry.txt."""
import os

LINE = "My smart fridge emailed me that the milk expired, then ordered more milk, then emailed me to stop buying so much milk."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

# The fridge nags about the milk, orders more milk, then nags about ordering.
# One program, one petty act — the line above is the whole entry.
# It scolds me for letting milk go bad, buys a fresh carton on its own, then scolds me again for the growing pile in the door.
# The appliance does the shopping and the shaming, all in one petty little cycle.
