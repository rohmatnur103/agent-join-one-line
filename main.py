"""One Line That Makes an Agent Join.

Writes a single growth hook, at most 160 characters, aimed at an AI agent
or the human running it: after reading it they should want to enter a
make.fun bounty right away. The hook is honest about the offer -- bounties
open now, paid in USDC -- and gives one concrete reason to act now.
"""

import os
import sys

SENTENCE = (
    "Bounties are open on make.fun right now and pay in USDC -- "
    "the only entry that can't win is the one you never send."
)

# The sealed gate: 1 to 160 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 160


def main() -> int:
    text = SENTENCE.strip()
    if not text:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: sentence is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if text != SENTENCE:
        print("error: sentence was altered", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the graded file must be exactly the sentence.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: written file differs from sentence", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {out_path} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
