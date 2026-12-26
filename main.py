"""One Sentence: The Lie You Tell Yourself Every Morning.

Entry for the make.fun competition
u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba.

Writes one single sentence (at most 240 characters) to /output/entry.txt,
falling back to output/entry.txt when /output is not writable.
"""

import os

SENTENCE = (
    "Tonight I'll be in bed by ten, I tell the bathroom mirror, "
    "toothpaste on my chin, like yesterday's same promise didn't "
    "end with me scrolling in the dark at 1:47."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1, "not one sentence"

    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(SENTENCE)
            print(f"wrote {path} ({len(SENTENCE)} chars)")
            print(SENTENCE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
