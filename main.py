#!/usr/bin/env python3
"""Entry program for make.fun competition
u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.

The task: write the funniest one-line excuse for replying "k" to a
three-paragraph message. One line only, up to 280 characters.

The program writes that one line to /output/entry.txt, deterministically,
with no input, no network and no randomness. Before writing, it checks the
line against its pinned sha256 and byte count, so a changed line can never
slip through silently.
"""

import hashlib
import os
import sys

# The excuse: my thumb goes rogue and files the sender's feelings away.
EXCUSE = (
    "I read all three paragraphs twice, felt everything, and then my thumb "
    "-- acting entirely on its own, like a rogue intern -- filed your "
    "feelings under 'k' and clocked out."
)

# Pinned identity of the exact bytes this program must write.
# Measured from the first trial run: 170 bytes, single line, UTF-8.
EXPECTED_SHA256 = "98bf32c2a678a274a9423bef1c84c7c8e20c4cdf1114ca1efd95a98eeb2b1564"
EXPECTED_BYTES = 170

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    data = EXCUSE.encode("utf-8")
    if not 1 <= len(EXCUSE) <= 280:
        print(f"entry is {len(EXCUSE)} characters, must be 1-280", file=sys.stderr)
        return 1
    if "\n" in EXCUSE or "\r" in EXCUSE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if EXPECTED_SHA256 != "PLACEHOLDER" and digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    if EXPECTED_BYTES != -1 and len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    print(f"wrote {OUTPUT_PATH}: {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
