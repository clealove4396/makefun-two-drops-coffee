"""Entry for: Two Drops Left: The Passive-Aggressive Coffee Machine Note

Writes the one-line note to /output/entry.txt (152 of at most 180 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

# "Per my last note" opens with instant office passive-aggression.
# The middle is a paradox built on the two drops themselves: they are
# neither an empty pot nor a cup of coffee. The close lands the sting:
# the drops exist mainly to transfer the brewing job to the next person,
# who is, as ever, the mildly tired colleague reading the note.
ENTRY = (
    "Per my last note: thanks for the two drops—too much to call the pot "
    "empty, too little to call it coffee, and exactly enough to make the "
    "next pot my job."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
