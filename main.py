#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (at most 180 characters) to /output/entry.txt,
naming the single best real-world upgrade that turns a packet of instant
noodles into a restaurant-grade bowl. Gate: UTF-8 text of 1 to 180
characters, not only white space.
"""

import os

def build_entry():
    """Assemble the sentence from its three beats.

    Beat 1 is the broth move (peanut butter + black vinegar), beat 2 is
    the finish (pickled chilli + crushed peanuts), and beat 3 is the
    payoff: the packet becomes a dan dan noodle bar.
    """
    broth = (
        "Whisk a spoonful of peanut butter and a splash of black vinegar "
        "through the broth"
    )
    finish = "then crown it with pickled chilli and crushed peanuts"
    payoff = "the packet becomes a dan dan noodle bar."
    return f"{broth}, {finish} — {payoff}"


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
