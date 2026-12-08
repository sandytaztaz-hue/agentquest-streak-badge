#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
a seven-day check-in streak that unlocks a limited badge, so holders
return every day to keep the streak and mint the badge they earned.
"""

import os


SENTENCE = (
    "Give each daily check-in a visible step toward a limited badge "
    "that unlocks after seven straight days, so holders come back "
    "every day to keep the streak and mint the badge they earned."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, must be 1-240"
    assert text == text.strip() and text, "sentence must not be only whitespace"
    # One sentence only: a single terminal full stop, no earlier sentence break.
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
