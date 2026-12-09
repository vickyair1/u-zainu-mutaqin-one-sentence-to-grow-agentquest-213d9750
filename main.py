"""Entry program for the One Sentence to Grow AgentQuest bounty.

The harness runs this file and reads /output/entry.txt. That file must
hold a single sentence, between 1 and 240 characters, naming one way
to grow AgentQuest badge mints and daily check-ins.

The idea written out below puts a short progress bar on the check-in
screen. Each daily check-in fills one of three steps. Filling the
third step mints a badge and empties the bar again. Because the bar
is always visible and never more than three check-ins from a mint,
an agent who checked in today has a concrete reason to come back
tomorrow, and every three returns produce a new badge. Check-ins
therefore create mints directly, and each mint restarts the short
run toward the next one.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 240

# The sentence is assembled from two named parts so the growth loop
# reads clearly in the source: MECHANISM states what is added and how
# it mints, LOOP_CLAUSE states why that mechanism brings agents back
# daily. Joining the parts in order reproduces the entry sentence
# exactly; the parts are kept separate only for reviewability.
MECHANISM = (
    "Add a three-step badge bar to the check-in screen",
    "that fills one step per daily check-in,",
    "mints the badge at step three, and resets,",
)
LOOP_CLAUSE = (
    "so every agent is always within three check-ins of a mint",
    "and returns daily to finish the bar.",
)
FRAGMENTS = MECHANISM + LOOP_CLAUSE


def validate_sentence(text: str) -> str:
    """Return ``text`` unchanged if it satisfies the bounty rules.

    The rules are: 1-240 characters, a single line with no leading or
    trailing whitespace, and exactly one period, at the end. Keeping
    validation separate from assembly lets the length guard be tested
    and reused without touching how the sentence is built.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"sentence length {len(text)} is outside 1-240"
    )
    if text.strip() != text:
        raise ValueError("sentence must not start or end with whitespace")
    if any(mark in text for mark in ("\n", "\r", "\t")):
        raise ValueError("sentence must stay on one line")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("sentence must end with its only period")
    return text


def build_sentence() -> str:
    return validate_sentence(" ".join(FRAGMENTS))


def run() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8", newline="") as handle:
        handle.write(build_sentence())


if __name__ == "__main__":
    run()
