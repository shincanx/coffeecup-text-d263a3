"""A 3pm text from an empty coffee cup that feels replaced.

Concept for this third entry: betrayal by bottled water.

Earlier attempts in this series leaned on envy toward another
mug and on sink-side blackmail, so this version picks a fresher
wound. The owner keeps postponing the refill with the classic
office promise, "after this meeting", yet the meetings keep
stacking up -- three of them -- while the cup sits empty. Then
comes the real sting: the owner is spotted drinking water.
Not coffee from a rival cup, just plain, virtuous water, which
somehow feels worse. The mug has not been traded for something
better; it has been traded for hydration.

That gives the text its little narrative arc in four beats.
First, the timestamp, because 3pm is when caffeine stops being
a preference and becomes a negotiation. Second, the quoted
promise, so the reader hears the owner's own words used as
evidence. Third, the elapsed time measured in meetings and one
water bottle, which turns a schedule into a betrayal timeline.
Fourth, the accusation and the plea squeezed together:
"refill me, traitor?" is both an insult and a request, and the
cup clearly wants the refill more than it wants an apology.

Everything is lowercase to mimic a hasty phone text, and the
short sentences land like separate accusatory messages sent
one after another. It stays comfortably under the one hundred
and sixty character cap while still landing a beginning, a
middle, and a petty little end.

Implementation notes: standard library only, no imports beyond
os. The script resolves the output folder from the
MAKEFUN_OUTPUT_DIR environment variable, creates it if needed,
and writes the message into entry.txt exactly as written here,
with no trailing newline added. A local run without the
variable falls back to the current directory, and the script
prints the text plus its character count for quick checking.
"""

import os

# Four beats: 3pm timestamp, quoted promise, three meetings and
# one water bottle of elapsed betrayal, then plea plus insult.
MESSAGE = (
    "it's 3pm. 'after this meeting,' you promised. that was "
    "three meetings and one water bottle ago. i can see you "
    "hydrating. refill me, you traitor?"
)


def write_entry() -> str:
    """Persist MESSAGE as entry.txt and return the file path."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(MESSAGE)
    return path


if __name__ == "__main__":
    write_entry()
    print(MESSAGE)
    print(len(MESSAGE))
