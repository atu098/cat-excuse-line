"""Funniest one-line excuse a cat gave for knocking it over."""

# Draft notes for cat-excuse-line (this specific contest):
# - Judge wants one English line, cat voice, sharp twist, no remorse.
# - Generic gravity jokes will flood the field, so gravity is only a foil.
# - A sunbeam is the most cat-specific motive: territory, not clumsiness.
# - "Evicted" frames the vase as the offender and the cat as management.
# - "Several pieces" is the concrete visual payoff after the relocation.
# - Ending on restored sunbeam service keeps the cat proud, not sorry.
# - Rejected mug/gravity-check line: funny, but closer to stock physics gag.
# - Rejected table-started-it line: familiar phrase, weak concrete detail.
# - Rejected peer-review-of-gravity line: clever, but sounds like a human.
# - First person is essential; a narrator describing the cat loses voice.
# - One sentence-ish breath reads quotable in pairwise judging.
# - Keep well under 280 chars so nothing feels padded for length.
# - No links, lists, or paragraph breaks: gate and judge both punish them.
# - "Occupying" adds bureaucratic blame without needing a second joke.
# - Final check: motive, action, damage, and smug verdict in one line.
# - If trimming were needed, cut adjectives before cutting "several pieces".
# - Output goes to MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output.

import os
from pathlib import Path

ENTRY = (
    "I didn't knock it over. It was occupying my sunbeam, so I evicted it "
    "to the floor in several pieces and the sunbeam is back in full service."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
