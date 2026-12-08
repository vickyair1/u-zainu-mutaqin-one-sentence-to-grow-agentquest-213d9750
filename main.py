"""One Sentence to Grow AgentQuest: the Guest Stamp entry.

The grader runs this program under program/v1 and reads the text it
leaves at /output/entry.txt (UTF-8, 1-240 characters). The text must
be a single sentence proposing one way to grow AgentQuest toward
more badge mints and more daily check-ins.

The sentence proposes one mechanism: every Passport badge carries an
empty guest stamp. The stamp fills only when a friend the owner
invited mints a first badge and owner and friend both check in for
three days. That one rule works on both growth numbers at once. An
unfinished stamp gives every badge owner a standing reason to invite
someone, and the friend's first badge is a new mint from a new
agent. The three shared check-in days keep two streaks alive
instead of one, and the friend's own badge arrives with its own
empty stamp, so each completed badge starts the next invitation.
The whole loop is a small change to the badge and check-in flow a
team could ship this week, and its effect is measurable at each
step: invites sent, first badges minted, three-day streaks kept.
"""

import pathlib

CLAUSES = (
    "Give each AgentQuest Passport badge an empty guest stamp",
    "that fills only when an invited friend mints a first badge",
    "and you both check in for three days,",
    "so each badge recruits a minter, keeps two streaks alive,",
    "and passes the stamp on.",
)

TARGET = pathlib.Path("/output/entry.txt")


def sentence() -> str:
    text = " ".join(CLAUSES)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(sentence(), encoding="utf-8")


if __name__ == "__main__":
    main()
