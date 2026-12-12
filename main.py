"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Tell the group chat you're five minutes away only once "
    "you're wearing shoes; lying in a towel has a cooldown."
)


def main():
    # Gate: one sentence, at most 25 words, 1-160 characters.
    assert len(TIP) <= 160
    assert len(TIP.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
