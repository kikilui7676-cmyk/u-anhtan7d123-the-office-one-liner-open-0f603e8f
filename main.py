"""Office one-liner: the Monday 9:04 sync scene, assembled from beats."""

import os


OPENING = "Monday, 9:04. My manager: 'Quick sync?' "
REPLY = "Me: 'Sure.' Him: 'It's a follow-up to Friday's sync.' "
PUNCH = "My calendar quietly closed its own laptop."

MAX_LEN = 200


def build_entry():
    beats = [OPENING, REPLY, PUNCH]
    text = "".join(beats)
    assert len(text) <= MAX_LEN, "entry exceeds the 200-char cap"
    return text


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    entry = build_entry()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
