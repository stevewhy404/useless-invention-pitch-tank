#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes a single deadpan pitch line (1-200 chars) for a made-up
everyday invention to /output/entry.txt.

Craft note: the pitch names one concrete object, gives it a plain
everyday job, then pays off with the exact image of the job done
worse than nothing — a dry umbrella, soaked shoes, forty minutes
later. No pun, no wink; the deadpan is the joke.
"""

import os

PITCH = "Meet the Umbrella Dryer: it dries your umbrella in 40 minutes, so you can step back into the rain with a dry umbrella and soaked shoes."

def main():
    text = PITCH.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"pitch must be 1-200 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
