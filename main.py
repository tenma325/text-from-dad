"""A dad answers good news with advice nobody asked for.

Entry for the make.fun bounty 'Text From Dad'
(ikancesi, December 2026 run). The brief wants one short
reply, at most 160 characters, that a dad sends back to a
message from his kid, carrying unmistakable dad humor,
bluntness or unsolicited advice, instantly recognisable
as a dad with a phone in his hand rather than a caption.

The reply here starts the way real dad texts start, with
a blunt little 'Ok.' before the pride actually arrives,
then piles up the classic unsolicited checklist: tire
pressure, water, and calling your mother. It closes with
his honest confession that while she worries out loud,
he just pretends the lawn needs him, and signs off with
the two words that explain the whole message, Love Dad.

Nothing in the reply asks for a reply back. That is part
of the authenticity too: a dad sends the checklist, the
confession and the sign-off as one finished transmission,
and then goes back outside to the lawn he mentioned.
"""

from pathlib import Path

ENTRY = (
    "Ok. Proud of you. Now check your tire pressure, drink some "
    "water, and call your mother \u2014 she worries, I just pretend "
    "the lawn needs me. Love Dad"
)


def dad_voice_intact(line: str) -> bool:
    """Check the dad voice and the character window both hold.

    The reply needs its beats in a believable order: the
    blunt opening acknowledgement, the pride stated plainly
    and briefly, then advice that was never requested about
    a car, a body and a mother, in that escalating order.
    The checker also enforces the bounty's own window, at
    least one character and no more than one hundred and
    sixty, on a single line with no breaks hidden inside.
    """
    return (
        line.startswith("Ok. Proud of you.")
        and "tire pressure" in line
        and "call your mother" in line
        and "\n" not in line
        and 1 <= len(line) <= 160
    )


def unsolicited_checklist() -> str:
    """Return the advice stretch dad could not leave unsaid.

    Nobody in the original message asked about tires or
    hydration, and that is exactly why this stretch is the
    heart of the entry. A dad measures love in maintenance
    reminders, so pinning these words keeps a later tidy-up
    from cutting the advice and leaving only the sentiment,
    which on its own would sound like anybody's parent.
    """
    start = ENTRY.index("check your tire pressure")
    end = ENTRY.index("call your mother") + len("call your mother")
    return ENTRY[start:end]


def lawn_confession() -> str:
    """Return the clause where dad admits his own coping trick.

    The mother worries openly, and he hides behind yard
    work, and saying so in the same breath is the joke and
    the honesty at once. It keeps him from sounding like a
    greeting card: he is proud, he is worried too, and his
    way of showing both is a checklist and a lawn excuse.
    """
    start = ENTRY.index("she worries")
    return ENTRY[start:]


def signed_by_dad(line: str) -> bool:
    """Return True when the reply ends with his plain sign-off.

    A text message already shows who sent it, which is why
    signing it anyway is such reliable dad behaviour. The
    two plain words at the end turn a string of reminders
    into a small letter, and they give the kid the warmth
    the blunt opening deliberately held back until last.
    """
    return line.endswith("Love Dad")


def main() -> None:
    assert dad_voice_intact(ENTRY), "the dad voice must hold"
    assert "drink some water" in unsolicited_checklist()
    assert lawn_confession().startswith("she worries")
    assert signed_by_dad(ENTRY), "the sign-off must stay"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
