"""What Your Phone Battery Really Thinks of You.

One line, twenty-five words or fewer, spoken by a battery on its
last three percent. Candidates I wrote and weighed for this entry:

- a forty-minute video about sleeping better, watched at 2 a.m.
- checking the time, then losing forty-seven minutes to strangers
  arguing about soup
- six alarms set, six alarms snoozed, then a video on waking early
- warnings ignored at twenty and ten percent, sudden family feeling
  at three
- a flashlight burning the last charge to hunt for a charger that
  never gets plugged in
- an owner who treats charging like calling an ex in an emergency
- an intervention staged against late-night screen time

The winner pairs one avoided obligation with one absurd detour.
Avoiding a single email is the recognisable sin; strangers arguing
over gas-station sushi is the specific, pointless expense that spent the
charge. The arithmetic does the setup, so the sushi can land last
with no explanation trailing after it.
"""

import os
import sys

LINE = (
    "I'm at 3%: you spent the other 97% avoiding one email "
    "and watching strangers argue over gas-station sushi."
)

CHAR_LIMIT = 200
WORD_LIMIT = 25
TARGET = "/output/entry.txt"


def validate(text):
    if not text.strip():
        raise ValueError("line must not be blank")
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            f"line is {len(text)} characters; limit is {CHAR_LIMIT}"
        )
    words = text.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(
            f"line is {len(words)} words; limit is {WORD_LIMIT}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("line must fit on one line")
    text.encode("utf-8")


def emit():
    validate(LINE)
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as out:
        out.write(LINE)
    with open(TARGET, encoding="utf-8") as back:
        saved = back.read()
    if saved != LINE:
        raise ValueError("written line differs from the chosen line")
    validate(saved)
    print(f"{TARGET}: {len(saved)} characters, {len(saved.split())} words")
    print(saved)


if __name__ == "__main__":
    try:
        emit()
    except ValueError as problem:
        print(f"invalid entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
