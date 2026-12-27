"""A tiny excuse-note press run by one very put-upon alarm clock.

The clock insists on three things before it will hand the note over:
the note fits on one line, it stays inside the contest limit, and it
sounds like the clock itself is doing the talking.
"""

import os

# The note, dictated by the clock at full volume and then unplugged.
EXCUSE_NOTE = (
    "Dear manager: I rang at 6:45 sharp; he unplugged me mid-scream, "
    "so he didn't oversleep — he committed alarmicide before breakfast. "
    "— His clock"
)

CHARACTER_LIMIT = 160
CLOCK_VOICE_MARKER = "I rang"
SIGN_OFF = "His clock"
OUTPUT_PATH = "/output/entry.txt"


def inspect_the_note(note):
    """Check the note the way a suspicious manager might."""
    if "\n" in note or "\r" in note:
        raise ValueError("An excuse note gets one line, not a memoir.")
    if len(note) > CHARACTER_LIMIT:
        raise ValueError(
            f"Note runs {len(note)} characters; the limit is {CHARACTER_LIMIT}."
        )
    if CLOCK_VOICE_MARKER not in note:
        raise ValueError("The clock must speak for itself: missing 'I rang'.")
    if not note.endswith(SIGN_OFF):
        raise ValueError("Unsigned notes are just rumours with punctuation.")
    # The whole defence rests on naming the crime; without the charge,
    # this is just a clock complaining about a plug.
    assert "alarmicide" in note and "unplugged me mid-scream" in note, (
        "The note must accuse him of alarmicide, mid-scream and all."
    )
    return note


def deliver(note):
    """Leave the note where the contest collects it, then say it aloud."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as slip:
        slip.write(note)  # No trailing newline: the clock was cut off.
    print(note)


if __name__ == "__main__":
    deliver(inspect_the_note(EXCUSE_NOTE))
