"""One-Line Office Joke Laugh-Off entry.

Writes a single deadpan one-line office joke to ``entry.txt`` inside the
output directory given by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

The joke: a two-hour commute to the office, just to join a video call
with the colleague whose desk is three steps away. No setup, no
explained punchline -- the punchline closes the line.
"""

import os

JOKE = (
    "I commuted two hours to the office today just to join a video call "
    "with the guy whose desk is three steps from mine."
)


def main() -> None:
    # Validate the entry contract before writing: one line, 1-200 chars,
    # and not blank. The gate counts UTF-8 characters, not bytes.
    assert JOKE.strip(), "joke must not be blank"
    assert "\n" not in JOKE, "joke must be a single line"
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)  # no trailing newline


if __name__ == "__main__":
    main()
