"""An excuse note, signed by the only witness who was awake."""

from pathlib import Path

# Filed by the alarm clock itself; the human was unavailable for comment.
excuse_note = {
    "from": "the alarm clock",
    "body": (
        "Excuse my human today: I rang three times, he patted me like "
        "a snoozing cat, and somehow I'm the one who feels guilty."
    ),
}


def file_the_note() -> str:
    line = excuse_note["body"]
    assert len(line) <= 160 and line.count("\n") == 0, "one line, like a note"
    print(line)
    try:
        Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass  # No contest output folder locally; printing still counts.
    return line


if __name__ == "__main__":
    file_the_note()
