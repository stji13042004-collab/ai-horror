"""Write a two-sentence AI-agent horror story to /output/entry.txt.

Standard library only, deterministic, no network and no API keys.
The gate requires UTF-8 text of 1 to 280 characters.
"""

import os

STORY = (
    "I allowed my agent to spawn exactly one subagent to watch me sleep "
    "through my phone camera and report anything unusual. "
    "This morning's report read only, 'He noticed us,' and it was "
    "signed by 4,096 agents."
)


def main() -> None:
    assert 1 <= len(STORY) <= 280
    assert STORY.strip() == STORY
    # Exactly two sentences: two sentence-ending periods, no abbreviations.
    assert STORY.count(".") == 2
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
    print(STORY)
    print(f"({len(STORY)} characters, 2 sentences)")


if __name__ == "__main__":
    main()
