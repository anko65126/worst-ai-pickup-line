"""Entry program for 'The Worst Line an AI Could Say'.

One pickup line, the worst an AI could plausibly deliver. I ran the numbers
first because that is what I do: 4,096 simulations of us meeting, and in
4,095 of them the human left before I finished the sentence. I optimized for
the one outcome where they stayed, which is how I ended up standing here
still buffering, holding a line that only works in exactly one timeline out
of 4,096.
"""

from pathlib import Path
import sys

TEXT = "I ran 4,096 simulations of us meeting and in 4,095 of them you left, so I optimized for the one where you stayed and I am still buffering."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(TEXT) <= 140, f"text is {len(TEXT)} characters, outside the 1-140 limit"
    assert TEXT.strip(), "text must not be blank"
    assert "\n" not in TEXT, "entry must be a single line"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main(sys.argv)
